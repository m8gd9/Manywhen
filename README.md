<h1 align="center">Manywhen</h1>
<p align="center"><strong>One world. Many clocks.</strong></p>
<p align="center">A Minecraft Java Edition server rewritten from the ground up in Rust.</p>

---

A player flips a lever and sets a thousand pistons in motion. Ten thousand blocks away, another player opens a chest.

**Why should the chest have to wait for the pistons?**

## Why Manywhen?

The name joins *many* and *when*. Every event in Minecraft has a *where*. The server also has to decide *when* to process it.

A server aiming for 20 ticks per second has 50 milliseconds per tick. When the whole world advances in lockstep, a busy farm can use up that budget and delay the next tick for everyone.

Manywhen takes its cue from [Folia](https://github.com/PaperMC/Folia). The idea is to let independent regions schedule their own ticks so that different CPU cores can work on them in parallel. The “clocks” in the name refer to those tick schedules. Players still share the same sunrise.

## Where the clocks meet

Imagine a minecart carrying diamonds across a region boundary. One region is finishing a tick while its neighbor has already started the next one.

Which region gets to move the cart?

Move it twice and it jumps ahead. Skip it and it stalls. The challenge is to hand over the cart, its momentum, and its cargo exactly once.

That handoff captures the design goal behind Manywhen. Let unrelated events run independently. When they interact, make it clear who owns the next update.

## Why Rust?

[Pumpkin](https://github.com/Pumpkin-MC/Pumpkin) helped shape the decision to build Manywhen in Rust. Rust’s ownership rules give us a way to express which part of the server can change a piece of world state. The compiler can catch conflicting access in safe Rust. Getting the timing of the handoff right is still up to us.

That leaves a practical test for any optimization. Start the pistons, open the chest, then follow the minecart across the boundary.

**How quickly does the chest open, and do all the diamonds arrive?**
