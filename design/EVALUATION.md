# Evaluating XOR2AES

*How we know the course works — for the learner (did they get it?) and for the
course itself (is it teaching, or just impressing?).*

Most course "assessment" measures whether the learner can reproduce the
artifact. That is necessary and cheap here — the artifact is AES and NIST
grades it for free. The interesting evaluation is the other one: did the
learner internalize *why AES looks the way it does*, or did they copy their way
to a green checkmark? This document specifies both, plus how we grade the
course's own pedagogy.

The guiding principle mirrors the course's own thesis: **a metric is a proxy;
the ground truth is behavior under an adversary.** So the deepest assessment is
not a quiz — it is handing the learner a cipher they have never seen and
watching what they do.

---

## Layer 1 — The machine gate (per module, binary, free)

Every module ships `pytest` gates the learner's own code must pass. These are
non-negotiable and objective — the "chip tester." Examples that exist and run
in this repo (`tests/test_course.py`, 9 tests, ~5s):

| Wall              | The gate                                                        |
|-------------------|----------------------------------------------------------------|
| Summit (M9)       | AES matches FIPS-197 vector `69c4e0d8…b4c55a` and round-trips  |
| Field (M8)        | `gf_mul(0x57,0x83)==0xc1`; `inv_mix(mix(x))==x`; mixer bijective |
| S-box is earned   | `build_sbox()[:4] == [0x63,0x7c,0x77,0x7b]` — derived, not tabled |
| Pad reuse (M3)    | crib-drag recovers real English from two XOR'd messages        |
| The field wins    | Eve's differential fails on the field cipher, succeeds on the permutation one |
| The loop (M10)    | the Module 0 blob decrypts, under the learner's AES, to the message |

**Design rule:** the *security* gates assert Eve's verdict, never a proxy. The
Module 8 pass/fail is "Eve's differential fails against MixColumns," not
"branch number == 5." Branch number is a *supporting diagnostic* test, printed
and checked, but it is never the thing that decides whether the learner passed
— exactly to avoid teaching "optimize the number," the mistake Module 8 exists
to dismantle.

**External grader = zero trust.** NIST vectors are the point of maximum
integrity: a learner cannot argue with FIPS-197, cannot partially-credit their
way past it, and cannot fake it without actually building AES. This is the
"calculus is the examiner" move — the grader is outside the course and does not
care about anyone's feelings.

---

## Layer 2 — The transfer exam (the real test of understanding)

Passing every module proves you can *build*. It does not prove you understand
*why*. The transfer exam does, by presenting a situation the modules never did.

**Format.** The learner is handed a **novel weak cipher** (`SecretCipher`,
withheld until now) and Eve's full toolbox, and asked three questions — no
new code required, ~30 minutes:

1. **Grade it.** Run Eve and report the weakest rung that breaks it. *(Tests:
   can they operate the ladder.)*
2. **Predict, then verify.** *Before* running the winning attack, predict which
   one breaks it and, in one sentence, why — pointing at the structural flaw
   (e.g. "its mix layer is a permutation, so a differential will trap in one
   position"). Then run it and check. *(Tests: did they connect structure →
   vulnerability, the course's core claim.)*
3. **Fix it, minimally.** Change the smallest thing that raises its grade by
   at least one rung, and show Eve's grade moving. *(Tests: can they wield the
   defense, not just recite it.)*

**Scoring rubric (0–3 per question):**

| Score | Grade it | Predict & verify | Fix it |
|-------|----------|------------------|--------|
| 3 | correct rung + explains the ranking | correct attack **and** correct structural reason | minimal, correct fix; grade provably rises |
| 2 | correct rung | correct attack, hand-wavy reason | fix works but is heavier than needed |
| 1 | runs Eve but misreads output | correct attack by guessing | fix changes grade but they can't say why |
| 0 | cannot operate the toolbox | wrong attack | no improvement |

**Pass = ≥7/9, with question 2 scored ≥2.** Question 2 is load-bearing: a
learner who can build AES but cannot say *"this cipher dies to differential
because its diffusion is only a permutation"* has memorized the block diagram,
which is the exact failure mode the course is designed to prevent. This is the
literal restatement of the course's success criterion: *explain why each layer
exists by naming the attack it defeats.*

The infrastructure for this exam already exists: `Eve.grade(ctx)` returns the
weakest breaking rung, and swapping `mix=` on `MiniSPN` is a one-line "fix."

---

## Layer 3 — The pre/post free-response (did the awe convert to a model?)

**Before Module 0** and **after Module 11**, one prompt, five minutes,
free-text:

> *"Here is the AES round function as a block diagram [SubBytes, ShiftRows,
> MixColumns, AddRoundKey]. Why does it look like this? What would break if
> you removed each box?"*

Scored blind (grader doesn't know pre vs post) on a 0–4 rubric per box —
does the learner name the **attacker** each box defeats?

- **AddRoundKey** — without it, no secret enters; the cipher is a fixed public
  function.
- **SubBytes** — without nonlinearity, the whole cipher is affine; Eve solves
  it as a linear system (Module 4).
- **MixColumns** — without field mixing, a difference stays local; Eve follows
  it (differential, Module 7–8).
- **ShiftRows** — without it, columns never interact; MixColumns' diffusion is
  wasted across the block.

**The target signal:** pre-course answers cluster at "it's the standard / it's
secure because it's complicated." Post-course answers name attackers. The
delta on this single question is the truest measure of whether the course
taught understanding or just delivered a spectacle. A course that raises NIST
pass rates but *not* this score has failed its own thesis and must be
rewritten — the same self-honesty the seed design applied to its Module 4.

---

## Layer 4 — Course telemetry (grading the course, not the learner)

Instrument the modules. Awe is engineered, so it can be measured and debugged.

- **Wall-hit-before-fix rate.** Every module must make the learner *personally
  hit and measure* the limitation before the fix is named (walls before
  doors). Telemetry: did the learner run the failing demo (Eve winning /
  the collision / the trapped difference) before the module introduced the
  resolution? Target ≥95%. If a learner reads the fix before feeling the wall,
  the module's ordering is broken.
- **Quit points.** Where do learners stop and not return? The seed predicts
  Module 8. Instrument time-on-module and drop-off. If Module 8's drop-off
  exceeds the course median by >2×, execute the pre-planned 8a/8b split.
- **Time-to-green per module.** Seconds-to-minutes is a hard design constraint
  (awe requires witnessing the loop close). The full suite runs in ~5s today;
  any module whose demo exceeds ~60s of compute is a redesign trigger, not an
  optimization ticket.
- **Peek rate.** Solutions ship in-repo (a course this test-driven cannot
  pretend otherwise). Track how often learners open the solution before their
  own gate passes. High peek rate on a specific module = that module's wall is
  mis-calibrated (too abstract to attempt, or too easy to bother).

---

## Layer 5 — The joy metric (the actual output)

The stated output of this course is *joy*, and joy is measurable without
pretending it's rigorous:

- **"Show a friend" rate.** After Module 3 (crib-drag) and Module 10 (the blob
  speaks), did the learner send it to someone? The Module 0→10 reveal is
  engineered to be shareable; if nobody shares it, the reveal underperformed.
- **The one-line exit survey**, after Module 11: *"Finish this sentence: I
  didn't think I could ___."* Answers that name a capability ("build AES",
  "break a cipher by hand") indicate the identity shift landed. Answers about
  the course ("follow the videos") indicate it didn't.

---

## Layer 6 — The A/B honesty check (is the *shape* doing the work?)

The strong claim of this course family is that the *sequence* — walls before
doors, invent-then-name, adversary-as-examiner — teaches better than the same
content lectured. That claim is falsifiable and should be tested at least once:

- **Arm A:** XOR2AES as designed.
- **Arm B:** the same code and the same AES, taught content-first — "here is
  GF(2⁸), here is why, now implement AES" — no Eve, no walls, same total time.

Both arms take the **Layer 2 transfer exam** and the **Layer 3 free-response**.
The hypothesis is that Arm A wins decisively on Layer 2 question 2 (structure →
vulnerability) and on the free-response delta, while the arms tie on Layer 1
(both can copy their way to NIST). If Arm B ties Arm A on understanding, the
course's whole thesis is wrong and we should know it. Running this honestly is
the design's own metric-betrayal rule applied to *itself*: don't trust that the
shape works because it feels good — make the adversary (a fair control group)
try to prove it doesn't.

---

## What "the course succeeded" means, precisely

1. **≥90%** of finishers pass the NIST vector with their own AES (Layer 1).
2. **≥75%** of finishers pass the transfer exam with question 2 ≥ 2 (Layer 2)
   — they can point at a novel cipher's structure and name its killer.
3. The Layer 3 free-response shows a **large, blind-scored pre→post delta** on
   "name the attacker each box defeats."
4. Module 8 is **not** the top quit point (Layer 4) — the finite field arrived
   as a felt need, the course's stated highest-priority risk, retired.
5. The Module 3 and Module 10 reveals clear a meaningful **"show a friend"**
   bar (Layer 5).

Criterion 2 is the one that matters most and the one most courses would skip.
It is the difference between a learner who *has AES in a folder* and a learner
who *has become someone who can look at a cipher and see where it will break.*
