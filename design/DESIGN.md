# The Design of XOR2AES

*A builder's manifesto. What this course optimizes for, the one idea that
holds it together, and the decisions behind it — including the claims I
refused to write down until I had run them.*

This document is downstream of two seeds in this repo: `DESIGN.md` (the
Reward2Reason design) and `xor2aes-requirements.md` (an XOR2AES spec). I treat
both as inheritance, not scripture. Where I keep their moves I say so; where I
break with them I say why; and the central design decision below is a
correction to a flaw the seed spec names about itself.

---

## The thesis, and the flaw I had to fix first

Nand2Tetris is great not because of its content but because of its *shape*: an
engineered sequence of revelations in which the student keeps discovering that
something impossible is buildable by them, today, from parts they already
hold. Knowledge is the exhaust; the feeling — *"I shouldn't be able to do
this, but I can"* — is the product. Reward2Reason showed the shape transfers
to machine intelligence. This course bets it transfers to cryptography.

But cryptography has a trap the seed spec walked into and then honestly flagged:

> *"XOR is not a generative primitive (AES is not made of XORs)."*

The spec patches this apologetically — XOR is demoted to a *goal* ("make it
look random") rather than a *primitive things are built from*. That patch
works, but it leaves the course's base weaker than Nand2Tetris's NAND, where
the primitive literally composes into the summit. A learner can feel that
seam.

**The fix — and the spine of this entire course — is one sentence:**

> **AES is arithmetic in a finite field. XOR is exactly *half* of that
> arithmetic — it is the field's *addition*. The whole course is the learner
> discovering, wall by wall, that security demands the *other* half —
> *multiplication* — and then forging it with their own hands.**

This is not a metaphor. It is literally true, and I verified it in code before
building the narrative on it (`xor2aes/ciphers/aes.py`, validated against the
FIPS-197 vector):

| AES layer      | what it is                                             |
|----------------|--------------------------------------------------------|
| AddRoundKey    | XOR — **field addition**                               |
| SubBytes       | multiplicative **inverse** in GF(2⁸), then an affine map |
| MixColumns     | matrix **multiply** over GF(2⁸)                        |
| ShiftRows      | a permutation (the one non-arithmetic step, a shuffle) |

AES is: *add* (XOR), *multiply* (field), and *shuffle*. The learner is handed
addition in Module 1. Everything from Module 4 onward is the growing, painful
discovery that addition alone is breakable — and Module 8 is where they finally
build multiplication and name the structure that has both: a **finite field**.

This reframe pays three dividends the seed design leaves on the table:

1. **The primitive becomes generative again.** XOR isn't a mood ("looks
   random"); it's one of the two operations the summit is made of. The base is
   as load-bearing as NAND.
2. **Module 8 stops being a scary detour and becomes the destination.** The
   finite field is not "the module where students quit" (the seed's stated top
   risk) — it is *the other half of the arithmetic the course has been
   circling since Module 1*. The learner arrives there owing multiplication a
   visit. (More on the mechanics below; I built and measured this module.)
3. **The course rhymes with itself.** Confusion = "you need to multiply, not
   just add." Diffusion done right = "multiplication lets one byte reach many,
   reversibly." Two walls, one missing operation.

The felt story is still **Eve2Silence** (below). The *structural* story is
**addition, in search of its missing half.**

---

## The confrontable engine: Eve as examiner (kept from the seed, credited)

The seed spec's best idea, which I keep wholesale: crypto's design decisions
are *only* explicable through the attacker, so the attacker must be present at
every wall. Eve is personified, continuous, and thin:

- **Loss first (Module 0):** you encrypt a note; Eve reads it and hands it
  back, mocking, then slides you a blob you cannot open. (Runs today:
  `python -m xor2aes.modules.m00_the_lock`.)
- **Build-and-break spine:** every cipher you build, you or Eve then attack.
- **Eve is a *thin* engine.** She orchestrates — hold the toolbox, throw it,
  taunt, rank — and *nothing cryptographically meaningful happens inside her*.
  Every attack is student-authored (`xor2aes/eve/attacks.py`); Eve just runs
  them (`xor2aes/eve/engine.py`, ~50 lines). This buys the ending: by the
  summit the student has authored **both** the lock and every lockpick.
- **The toolbox is the Elo ladder.** A cipher's grade is *the weakest rung of
  Eve's arsenal that still breaks it*. Progress is that rung climbing. At the
  summit, nothing reaches — `grade()` returns `UNBROKEN`.
- **Victory = Eve's silence (Module 10).** The whole arsenal hits your AES and
  slides off. Her output flips from your-secret to nothing.

Eve's structural edge over Reward2Reason's adversary is that she is
**continuous, not intermittent** — present in every module, reading a little
less each time. That is the seed spec's insight and I preserve it exactly.

---

## The module map

Twelve floors (0–11). The primitive is at the base; the summit is in the
title; every floor breaks exactly one wall. The right-hand column tracks the
**arithmetic spine** — watch "you only have addition" curdle into "you need
multiplication."

```
 11  The Frontier        epilogue, ~no code: ECB penguin, no integrity, key exchange
 10  Eve's Silence       BOSS: whole arsenal vs your AES; all fail; the M0 blob speaks
  9  Building AES        SubBytes/ShiftRows/MixColumns/AddRoundKey; validate vs NIST
  8  The Finite Field    ** the crown ** — you FORGE multiplication; GF(2^8) discovered
  7  Eve Destroys It     differential cryptanalysis kills MyCipher (attack #3)
  6  MyCipher            you assemble an SP-network, you NAME it, Eve's toolbox bounces
  5  Confusion+Diffusion S-box + permutation + rounds; avalanche appears (a trap — see M8)
  4  The Linear Trap     XOR-only keystream looks random; Eve solves it as a linear system
  3  The Two-Time Pad    reuse the pad -> Eve crib-drags English out of both (attack #2)
  2  The One-Time Pad    perfect secrecy — Eve's FIRST silence — but the key is unusably long
  1  The Unbreakable Idea XOR = the OTP goal; the reveal: XOR is *addition* in AES's world
  0  The Lock            you lose; Eve reads your Caesar; you're handed a blob (it's AES)
                                                              arithmetic spine ->
  0-3  you have ADDITION (XOR). it is perfect (M2) and fragile (M3).
  4    addition alone is LINEAR -> Eve solves it. you need something nonlinear.
  5-7  you fake nonlinearity with lookup tables; it holds, then differential breaks it.
  8    the missing thing was MULTIPLICATION. build it -> that's a finite field -> AES.
  9-10 assemble the field into AES; throw everything at it; silence.
```

Three hand-built attacks, locked (the seed's count, which I agree with —
*minimum failures to force each abstraction*, not historical completeness):

1. **Frequency analysis** (M0 seed → M1 re-derived): repays the Module 0 debt.
2. **Two-time-pad crib-drag** (M3): `C1 ⊕ C2 = P1 ⊕ P2`; drag a word, watch
   English fall out of *both* messages. Runs today (below).
3. **Differential cryptanalysis** (M7): the "calculus is the examiner" hard
   attack. Runs today (below).

Linear cryptanalysis is deliberately excluded — *another attack, not another
revelation.* Its job (show XOR-only ciphers are solvable) is done cheaper and
more viscerally by Module 4's live Gaussian elimination.

---

## The crown: Module 8, built and measured

The seed spec says this module "deserves more design effort than every other
module combined" and is "where students quit." I agree, so I did the one thing
a design document usually only promises: **I built it and ran it.** Everything
below is measured, not asserted (`xor2aes/modules/m08_finite_field.py`,
`tests/test_course.py::test_field_defeats_differential`).

The module is a 16-bit substitution-permutation network — small enough to
enumerate its *entire* input space (2¹⁶), so every claim is exact, with zero
Monte-Carlo hand-waving. Four runnable beats:

**Beat 0 — the metric you trusted lied.** MyCipher (the SP-network you built
in Module 5, whose diffusion is a *bit*-permutation) has near-ideal avalanche —
flip one input bit, ~half the output bits flip:

```
  avalanche = 49%  (you celebrated this in Module 5!)
  yet Eve's differential still grips it at p=2^-10.5
```

49% avalanche, and Eve breaks it anyway. **Avalanche measures how *many* bits
move; a differential asks whether Eve can *follow* the difference.** They are
different questions, and the one you trusted was the wrong one. (This beat is
the reason I rebuilt the toy — see the verification note below; my first
version's cipher had *bad* avalanche, so it never earned this lesson.)

**Beat 1 — a permutation only *moves* a difference.** Push the input
difference `0x0020` through the permutation cipher and watch where it lands:

```
  the output difference lands in ONE nibble:  .. .. ## ..   (00b0)
  only a handful of outcomes -- best at p=2^-1.4
```

The difference is **trapped in a single nibble** — only five possible outcomes
across all 65,536 inputs, the top one at probability 2⁻¹·⁴ (≈ 38%). This is
*sharper than the seed spec's "walkable trail" language*: the wall isn't "the
difference travels," it's "**the difference never leaves one S-box's worth of
the state**, so Eve sees essentially five futures and picks the likely one."
Felt wall, in the learner's words: *the bit travels but never mixes.*

**Beat 2 — combining by XOR mixes, but cannot be undone.** The learner's
natural fix — `y[i] = x[i] ^ x[i+1]` — finally spreads the difference. Then
they try to decrypt and can't:

```
  0111 and 1000 BOTH map to 1001.  no inverse exists.
  and plain x2 mod 256 collapses too:  2*0 = 2*128 = 0
```

The mixer is rank-deficient over GF(2); the cipher is now unbreakable *and*
unusable. Felt wall: *mixing that combines must also be undoable, and most
ways of combining destroy information.*

**Beat 3 — field multiplication mixes AND undoes.** The learner states three
demands they arrived at themselves: (1) one byte should influence many; (2)
addition stays XOR, to compose with everything already built; (3) every
nonzero multiplier must be invertible. **That triple is the definition of a
finite field**, and only now is the term introduced. They build `gf_mul`
(shift-and-XOR mod an irreducible polynomial) and re-run Eve:

```
  the field mixer is a bijection: 65536/65536 distinct outputs
  its branch number = 5  (MDS optimum -- 1 byte in -> ALL 4 out)
```

The real punchline is not the raw differential number (at 16 bits and 4 rounds
everything is near the floor) — it is the **branch number**, and here the demo
sharpened the lesson again. *Any* permutation, bit or nibble, has branch number
2: one active byte in, one active byte out. The MDS field mixer has branch
number **5**: one active byte in forces *all four* out. That is a *guarantee* —
a lower bound on active S-boxes per round that makes the differential
probability provably decay with depth. **A permutation can fake good avalanche;
only the field can promise Eve nothing survives.** This is the exact weapon
that killed MyCipher in Module 7, and it foreshadows the Module 10 silence.

Two details I'm proud of, both discovered by building rather than planning:

- **The S-box is *derived*, not tabled.** `sbox_byte()` computes the AES S-box
  from `gf_inverse` + the affine map; the test asserts it reproduces `63 7c 77
  7b`. SubBytes stops being a magic 256-entry table and becomes "take the
  multiplicative inverse (maximally nonlinear), then scramble the leftover
  structure." The field *generates* the S-box.
- **The toy's MDS matrix is AES's, one field down.** Searching for a
  branch-number-5 (MDS-optimal) circulant over GF(2⁴) turned up `circ(1,1,2,3)`
  — coefficient multiset `{1,1,2,3}`, which is *exactly* AES MixColumns'
  `{2,3,1,1}`. The toy and the summit mix by the same recipe, one field apart.
  The course gets to point at that rhyme.

**Honesty note (kept from the seed's standard).** *Irreducibility* of the
modulus is **forced** — it is what makes every nonzero element invertible. The
*specific* polynomial (`0x11B`) and the *specific* coefficients are
standardization choices; any irreducible polynomial and any MDS matrix serve.
"AES could not have looked *very* different" — not "AES could only have looked
exactly like this."

---

## The two silences (kept from the seed — it's a beautiful structure)

Module 2 is Eve's **first** silence: the one-time pad gives *provable* perfect
secrecy. But it's hollow — the key is as long as the message, so you had to
already share a secret as big as the thing you want to send. Module 10 is her
**final** silence: real *and* practical. The whole course is the distance
between those two silences, and Module 11 reveals that the M2 ghost — "you
still had to share a key" — is the one wall AES itself never breaks (key
exchange), pointing straight at the sequel.

---

## The self-referential loop (built, runs today)

The blob Eve hands you in Module 0 is a real AES-CBC ciphertext
(`xor2aes/secret.py`). It sits unreadable for eleven modules. In Module 10 your
*own* AES decrypts it and it speaks to you by name:

```
Everything below this line is plaintext.
Eve is silent now -- you took her voice one module at a time.
You built the lock and you built the lockpick, and the lock won.
...
```

The secret was never the key (the key ships with the course). The secret was
*a machine able to use it* — which is precisely what the learner spent eleven
modules building. Module 11 turns even that into a lesson: "ship the key" is
the last unsolved wall.

---

## The mechanisms I inherited, and how they change here

| Reward2Reason mechanism        | XOR2AES form                                            |
|--------------------------------|--------------------------------------------------------|
| One primitive, total compression | XOR = field addition; the course forges the other half |
| Boss-fight inversion (M0)      | You lose to Eve in ten minutes; rematch is the summit   |
| Walls before doors             | You *measure* each break before the fix is named        |
| Invent first, name after       | Build the S-box → hear "confusion"; build gf_mul → hear "field" |
| Built-In Chip Rule             | Each hand-built attack graduates into Eve's toolbox     |
| Tests as examiner              | NIST vectors + Eve's own attacks are the pass/fail gate |
| Every module ends running      | Four theaters run today; full suite in 5s               |
| The opponent ladder            | Eve's `grade()`: the weakest rung that breaks a cipher  |
| Identity at the end            | *"You built both sides of the war, and the lock won."*  |

The one genuinely new house rule, taken from the seed and endorsed:
**metric-betrayal.** In Module 5 the learner builds a cipher whose diffusion is
a *bit*-permutation and celebrates *avalanche* — measured **49%**, essentially
ideal. Module 7 then kills that exact cipher with a **2⁻¹⁰·⁵** differential.
Good avalanche did not save it. Module 8's lesson is not "avalanche was fake,
branch number is real" — it is one level up: **every metric is a proxy; the
only ground truth is whether Eve still succeeds.** Branch number is introduced
as the best *predictor* we have (and the one the field can *guarantee*), never
as the examiner. The examiner is always Eve running her attack. My tests encode
this literally: the security gate is *"Eve's differential still grips the
49%-avalanche cipher"* and *"the field collapses it,"* never *"branch number ==
5"* (that one is a supporting diagnostic).

This house rule nearly betrayed *me*, which is the whole point — see below.

---

## What I verified before writing the lessons

The seed's first law is *"run every demo before you write its lesson; when the
demo disagrees with the story, the demo is the lesson."* I held myself to it.
Everything in this design is backed by code that runs in this repo:

- **The summit is real.** AES-128 built from the field passes the FIPS-197
  known-answer vector (`69c4e0d8…b4c55a`) and round-trips. `gf_mul(0x57,0x83)
  == 0xc1`. The S-box is derived, not tabled.
- **The first wow is real.** Crib-drag pulls `eetin` (from "meeting") and
  `ell n` (from "tell no one") out of two XOR'd English messages.
- **The crown claim is real.** The field mixer has branch number 5 vs a
  permutation's 2, and collapses Eve's differential — and the demo *sharpened*
  the lesson (a permutation traps the difference in one nibble: five futures,
  not a vague "trail").
- **The metric-betrayal is real — and it caught me.** I *asserted* "MyCipher
  had good avalanche and still died." Then I measured it: my first cipher (a
  nibble rotation) had only **13%** avalanche, so it never demonstrated the
  lesson — the story was false. I rebuilt MyCipher's diffusion as a
  bit-permutation, re-measured **49%** avalanche with a **2⁻¹⁰·⁵** differential
  still exploitable, and *only then* was the lesson true. The house rule about
  trusting metrics nearly shipped as a metric I hadn't checked.
- **The loop closes.** The Module 0 blob decrypts, under the learner's AES, to
  a message addressed to them.

Two demos overruled me before a learner could inherit the error: the branch-4
matrix I first hand-picked (caught by the test demanding branch 5), and the
13%-avalanche cipher I first called "high-avalanche." That is exactly the
seed's first law working as designed — *the demo is the lesson.*

---

## The reusable template (what I'd tell the next builder)

1. **Find the primitive that genuinely composes to the summit — don't settle
   for a mood.** The seed made XOR a *goal*; the honest move was to notice XOR
   is *half the summit's arithmetic* and let the missing half organize the
   whole climb. If your primitive doesn't compose, you haven't finished
   looking.
2. **Give the field a villain.** Crypto handed us Eve; if your field has a
   natural adversary, make it continuous and let it grade every module.
3. **Build the scariest module first, at a scale you can enumerate.** Module 8
   is 16 bits wide *specifically* so every differential is exact. Awe requires
   witnessing; witnessing requires the loop to close while the learner watches.
4. **Run every demo. When it disagrees with your plan, the demo wins.** It
   caught my matrix; it will catch yours.
5. **End with identity, not assessment.** Reward2Reason ends *"I built the
   mind."* XOR2AES ends **"I built both sides of the war — the lock and the
   lockpick — and the lock won."**

The formula in one line:

> **Hand the learner half of the arithmetic. Make an adversary out of the
> other half. The course is the distance between them — and the learner
> forges the bridge.**
