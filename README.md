# XOR2AES

**Build AES from a single XOR. Break every cipher you build, until the last one
won't break. The blob you couldn't read on day one turns out to be the thing
you built — and it speaks back.**

A Nand2Tetris-style course for cryptography. You start with `^`. You climb, wall
by wall, to AES — validated against the published NIST vectors with your own
hands. At every step an adversary named **Eve** reads your ciphers and mocks
you, until, at the summit, for the first time, she has nothing to say.

This repo is a **design + a validated vertical slice**, not a finished course.
It exists to prove the hard parts *run* before anyone writes twelve modules of
prose around them. What's proven here — the summit, the first wow, the crown
wall, and the closing loop — is proven by code you can execute right now.

---

## The one idea

> **AES is arithmetic in a finite field. XOR is exactly *half* of that
> arithmetic — the field's *addition*. The whole course is you discovering,
> wall by wall, that security needs the *other* half — multiplication — and
> then forging it.**

You are handed addition in Module 1. Everything after is the growing discovery
that addition alone is breakable, ending in Module 8 where you build
multiplication and learn the name of the structure that has both: a **finite
field**. See [`design/DESIGN.md`](design/DESIGN.md) for why this reframing fixes
a flaw the seed spec named about itself.

## Run it

```bash
pip install pytest            # numpy NOT required; the crypto is pure stdlib
pytest tests/ -q              # 10 gates, ~7s: NIST vector, crib-drag, the field, the loop

# The theater (each module ends running):
python -m xor2aes.modules.m00_the_lock          # you lose to Eve; get the blob
python -m xor2aes.modules.m03_two_time_pad       # crib-drag pulls English from XOR
python -m xor2aes.modules.m08_finite_field       # the crown: forge multiplication
python -m xor2aes.modules.m10_eves_silence       # Eve goes silent; the blob speaks
python -m xor2aes.secret                         # the Module 0 <-> 10 loop, bare
```

## What's actually proven (measured, not asserted)

Everything below runs in this repo. The course's first law is *run every demo
before you write its lesson* — so I did, and twice the demo overruled me
(see [`design/CRITIQUE.md`](design/CRITIQUE.md)).

| Claim | Evidence |
|-------|----------|
| AES built from the field passes NIST | FIPS-197 vector `69c4e0d8…b4c55a`, round-trips |
| The S-box is *derived*, not a lookup table | `sbox_byte()` = `gf_inverse` + affine → `63 7c 77 7b` |
| Pad reuse is fatal | crib-drag pulls `eetin` / `ell n` out of two XOR'd messages |
| Avalanche is a *trap* | a 49%-avalanche cipher still dies to a 2⁻¹⁰·⁵ differential |
| The finite field defeats differential | branch number 2 (any permutation) → 5 (MDS field) |
| The loop closes | the Module 0 blob decrypts, under your AES, to a message for you |

## Layout

```
README.md                  <- you are here
design/
  DESIGN.md                <- the manifesto: the thesis, the module map, the crown
  EVALUATION.md            <- how we grade the learner AND the course
  CRITIQUE.md              <- the design arguing against itself
xor2aes/
  ciphers/  field.py aes.py toy.py     <- GF(2^8), AES-128, the toy ciphers/SPN
  eve/      engine.py attacks.py arsenal.py  <- the thin adversary + student attacks
  modules/  m00 m03 m08 m10            <- runnable theater for the pivotal walls
  secret.py                            <- the Module 0 <-> 10 message loop
tests/test_course.py                   <- the examiner
DESIGN.md, xor2aes-requirements.md     <- the two seed documents this is built on
```

## Two things live here

- **[`course/`](course/README.md)** — the actual self-study course. **Seven
  modules are built to full learner-facing form: 0, 1, 2, 3, 8, 9, 10** — the
  whole opening act *and* the whole climax. Clone one, run `theater.py`, fill the
  TODOs, and `pytest` grades your own code: you lose to Eve and build your first
  two attacks (0 → 3), prove perfect secrecy and crib-drag a reused pad, then
  forge the finite field (8), assemble AES against the NIST vectors (9), and
  watch your whole arsenal go silent as the Module 0 blob speaks (10). Module 8
  is the gold-standard template the rest are built against. Start at
  [`course/README.md`](course/README.md).
- **[`xor2aes/`](xor2aes/)** — the proof-of-concept slice: the validated AES
  summit, the Eve engine, and author-facing theaters for Modules 0/3/8/10 that
  prove the arc runs end to end.

## Status, honestly

Built to full self-study form: **Modules 0, 1, 2, 3, 8, 9, and 10** — the whole
opening act and the whole climax (40 passing gates). Validated as a
proof-of-concept: the AES summit, the Eve engine, the author-facing theaters, the
Module 0↔10 loop. Designed but not yet built to learner form: Modules 4, 5, 6, 7
(incl. differential key-recovery), 11 — the mid-game. The [`CRITIQUE.md`](design/CRITIQUE.md) is blunt about every gap — read it
before you believe the [`DESIGN.md`](design/DESIGN.md).
