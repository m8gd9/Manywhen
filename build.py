#!/usr/bin/env python3
"""Prepare pinned upstream inputs and build the standalone Manywhen server."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import urllib.request

ROOT = Path(__file__).resolve().parent

def verify(data, expected, path):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {path}")

def prepare(local):
    manifest = json.loads((ROOT / "upstream.json").read_text())
    missing = {}
    for path, digest in manifest["files"].items():
        target = ROOT / path
        if not path.startswith(("assets/", "crates/pumpkin-data/src/generated/")) or target.resolve() != target:
            raise ValueError(path)
        if target.exists():
            verify(target.read_bytes(), digest, path)
        else:
            missing[path] = digest
    if not missing:
        return
    url = "https://codeload.github.com/Pumpkin-MC/Pumpkin/tar.gz/" + manifest["revision"]
    source = local.open("rb") if local else urllib.request.urlopen(url, timeout=180)
    with source, tarfile.open(fileobj=source, mode="r|gz") as archive:
        for member in archive:
            path = member.name.partition("/")[2]
            if not member.isfile() or path not in missing:
                continue
            data = archive.extractfile(member).read()
            verify(data, missing.pop(path), path)
            dest = ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as file:
                file.write(data)
    if missing:
        raise ValueError(f"Missing files: {list(missing)[:5]}")
    print("Verified", len(manifest["files"]), "upstream files")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, help="Local copy of the pinned Pumpkin tar.gz")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("-j", type=int, default=2)
    args = parser.parse_args()
    prepare(args.archive)
    if args.prepare_only:
        return
    env = dict(os.environ, RUST_MIN_STACK="33554432", CARGO_INCREMENTAL="0", CARGO_PROFILE_DEV_DEBUG="0")
    subprocess.run(["cargo", "build", "--locked", "-p", "pumpkin", "-j", str(args.j),
                    "--config", "profile.dev.opt-level=1",
                    "--config", "profile.dev.debug-assertions=false",
                    "--config", "profile.dev.overflow-checks=true"], cwd=ROOT, env=env, check=True)
    suffix = ".exe" if os.name == "nt" else ""
    target = Path(env.get("CARGO_TARGET_DIR", "target"))
    directory = ROOT / target / env.get("CARGO_BUILD_TARGET", "") / "debug"
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    result = dist / ("Manywhen.exe" if suffix else "manywhen")
    shutil.copy2(directory / ("pumpkin" + suffix), result)
    print("Built:", result)

if __name__ == "__main__":
    main()
