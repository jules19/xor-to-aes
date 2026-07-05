# XOR2AES — the course

This is the self-study course: you clone it, fill in the blanks, and run the
tests until each wall breaks. No videos, no lectures. You build every cipher and
every attack; a personified adversary named **Eve** grades your work at every
step by trying to break it.

> **The one idea:** AES is arithmetic in a finite field. XOR is exactly *half*
> of that arithmetic — the field's *addition*. This course is you discovering,
> wall by wall, that security needs the *other* half — multiplication — and
> forging it yourself. By the end you implement AES, pass the NIST vectors, and
> read a message that has been waiting, unreadable, since Module 0.

## How to take a module

Every module is a self-contained folder. Work them in order.

```bash
cd course/modules/08-finite-field
python theater.py                     # 1. feel the wall (runs, then stops at your first TODO)
$EDITOR the_mixer.py                   # 2. build: fill the TODOs, one at a time
python -m pytest test_module08.py -v   # 3. green = you broke the wall. Eve is the examiner.
$EDITOR learnings.md                   # 4. debrief: one honest paragraph before moving on
```

Then, and only then, read the module README's **Reveal** section — it gives the
thing you just built its real name and its lineage. Invent first; name after.

## The anatomy of a module (the locked template)

This is the format **every** module follows. Module 8 (`08-finite-field/`) is
the reference implementation — the gold standard the rest are built against.

| file | role | who edits it |
|------|------|--------------|
| `README.md` | the wall stated as an impossibility → guided build → the reveal → the cliffhanger | — (you read it) |
| `provided.py` | the "Built-In Chips" you earned in earlier modules, importable | — (never edit) |
| `the_mixer.py`* | **your file**: real TODOs, guided by comments, not spoon-fed | **you** |
| `solution.py` | reference solution; ships on purpose, framed honestly | — (last resort) |
| `test_moduleNN.py` | the examiner: gates *your* file. Security gates assert Eve's verdict, never a dashboard number | — (you read it) |
| `theater.py` | the spectacle: runs *your* code and narrates the walls falling | — (you run it) |
| `learnings.md` | your debrief template | **you** |

\* the student filename is themed per module (`the_mixer.py`, `the_pad.py`, …).

Two rules the template enforces everywhere:

- **Eve is the examiner, not a metric.** The load-bearing test in every module
  runs an actual attack and demands it fail. Diagnostic numbers (avalanche,
  branch number) may be *printed and checked*, but they never decide pass/fail —
  because "optimize the number" is a trap the course actively dismantles.
- **Solutions ship, honestly framed.** The repo's CI proves every module is
  solvable (`XOR2AES_SOLUTION=1 pytest`). Pretending you can't find solutions is
  naive; the thing the course gives you — *the experience of the wall breaking* —
  is the one thing copy-paste can't hand you.

## Map

```
  0  The Lock              ** built ** — you lose to Eve; she hands you the blob
  1  The Unbreakable Idea  ** built ** — XOR/OTP goal; your first attack; XOR is addition
  2  The One-Time Pad      ** built ** — prove perfect secrecy; Eve's first (hollow) silence
  3  The Two-Time Pad      ** built ** — reuse the pad → you crib-drag English out of both
  4  The Linear Trap       ** built ** — XOR keystreams are linear → Eve just solves them
  5  Confusion & Diffusion an S-box + a bit-permutation; avalanche appears (a trap)
  6  MyCipher              you assemble an SP-network and NAME it; Eve's toolbox bounces
  7  Eve Destroys It       differential cryptanalysis kills MyCipher despite its avalanche
  8  The Finite Field      ** built ** — you forge multiplication; GF(2^8) discovered
  9  Building AES          ** built ** — assemble AES; grow the S-box; pass the NIST vectors
 10  Eve's Silence         ** built ** — the whole arsenal vs your AES; all fail; the blob speaks
 11  The Frontier          what AES still can't do: ECB, integrity, key exchange
```

## Status

**Eight modules are built to full self-study form: 0, 1, 2, 3, 4, 8, 9, 10.**
That's the whole opening act (0 → 4: you lose to Eve, meet XOR-as-the-one-time-pad,
build your first attacks, prove perfect secrecy, crib-drag a reused pad, then hit
the linear wall that proves addition alone can never be secure) and the entire
climax (8 → 9 → 10: forge the finite field, assemble AES, watch your whole arsenal
go silent and the blob speak). Only three mid-game modules — the S-box and
diffusion that build MyCipher, and its differential death — remain. Module 8
(`08-finite-field/`) is the reference template; Module 9 proves it scales to a
big guided build (the `gf_mul` you write in 8 is imported into 9); Module 10
closes the Module 0↔10 loop. The remaining modules (5, 6, 7, 11) are designed
(`../design/`) and are being built against this template. The proof-of-concept
theaters and the validated AES summit also live in the top-level `../xor2aes/`
package. See `../design/CRITIQUE.md` for an honest accounting of what is built
versus designed.
