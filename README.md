<h1 align="center">Manywhen</h1>
<p align="center"><strong>One world. Many clocks.</strong></p>
<p align="center"><a href="./README.ru.md"><img alt="Русский" src="https://img.shields.io/badge/RU-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-2563eb?style=for-the-badge"></a></p>

**Manywhen** is a Rust server implementation for **Minecraft Java Edition 26.4.1** (protocol **779**) based on [Pumpkin](https://github.com/Pumpkin-MC/Pumpkin). This repository contains the server source code, libraries, build tools, and tests.

> [!IMPORTANT]
> Manywhen is experimental. Players using the **1.21.11** client need a separate, compatible protocol translator to connect.

## Prebuilt binaries

On GitHub, open **Actions → Manywhen**, select a successful run, and download the archive for your platform under **Artifacts**. Extract it and continue to [First run](#first-run).

GitHub Actions builds binaries for Linux x86-64 and Windows x64 on pushes to `main`, on tags matching `v*`, and when you run the workflow manually.

## Build from source

Both platforms require Git, Python 3.11 or later, stable Rust 1.97 or later installed via [rustup](https://rustup.rs/), CMake, and a C/C++ compiler.

### Linux x86-64

On Debian or Ubuntu, install the system dependencies.

```sh
sudo apt update
sudo apt install build-essential cmake pkg-config libssl-dev
```

Run the build from the repository root.

```sh
python3 build.py
```

The build produces `dist/manywhen`.

### Windows x64

Install Visual Studio Build Tools with the **Desktop development with C++** workload, the Windows SDK, and CMake. Choose a short repository path without spaces, such as `C:\src\manywhen`.

Open PowerShell in the repository root and run the build.

```powershell
py -3 build.py
```

The build produces `dist\Manywhen.exe`.

## First run

Manywhen creates the world and configuration files in the **current working directory**. Create an empty server directory, copy the executable from the extracted archive or `dist` into it, and open a terminal there.

**Linux**

```sh
chmod +x ./manywhen
./manywhen
```

**Windows PowerShell**

```powershell
.\Manywhen.exe
```

Review the network and authentication settings before allowing other players to connect. Back up your world and configuration before each update.

## Build options

The commands below use Linux syntax. On Windows, replace `python3` with `py -3`.

| Task | Command |
| --- | --- |
| Reduce memory use during compilation | `python3 build.py -j 1` |
| Prepare data and verify checksums without compiling | `python3 build.py --prepare-only` |
| Use a local Pumpkin archive | `python3 build.py --archive /path/to/Pumpkin.tar.gz` |

During preparation, `build.py` downloads unmodified data and generated files from the pinned Pumpkin revision and verifies their SHA-256 checksums against [upstream.json](upstream.json).

Cargo fetches dependencies and Minecraft data separately. To use a local Minecraft server JAR, set the `PUMPKIN_MINECRAFT_SERVER_JAR` environment variable to its path.

The build uses Cargo’s `dev` profile with `opt-level = 1`, overflow checks enabled, and debug assertions (`debug_assert!`) disabled.

## Upstream and changes

Manywhen is based on [Pumpkin commit `eae1b0f`](https://github.com/Pumpkin-MC/Pumpkin/tree/eae1b0fc1645fda61bf5e9395cc0019670e8b7f5). It retains Pumpkin’s Rust package names and APIs for compatibility.

Changes as of December 31, 2026 include the following.

- **Server** — Changed the server name to Manywhen.
- **Networking** — Reordered packet event handling and separated packet observation from packet translation.
- **Items and potions** — Preserved item names and potion variants.
- **Build tools** — Updated data preparation and build scripts.

## License

The server code is licensed under [GPL-3.0-only](LICENSE). See [UPSTREAM.md](UPSTREAM.md) and [assets/NOTICE.md](assets/NOTICE.md) for attribution and third-party notices. Individual libraries retain their own licenses.

Manywhen is an independent project with no affiliation with Mojang or Microsoft.
