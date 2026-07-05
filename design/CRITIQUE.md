# XOR2AES — a critique of my own design

*Written against myself. The seed `DESIGN.md` ends by celebrating "the places
where honest engineering forced the narrative to change." Here are mine —
including the ones still unresolved. If this document is shorter or gentler
than it should be, that itself is a finding.*

---

## Category A — claims the code already overturned (fixed, but instructive)

These are failures the build caught. I list them because a design that *only*
reports its polished conclusions is hiding its most useful data.

**A1. "MyCipher has good avalanche and still dies" — was false as first built.**
I wrote the metric-betrayal lesson (Module 5 celebrates avalanche → Module 7
kills it anyway) straight from the seed spec, then measured it. My first
MyCipher (a nibble rotation) had **13%** avalanche — *bad*. So avalanche and
the differential *agreed* it was weak; the lesson didn't exist. I had asserted,
in a document literally about not trusting metrics, a metric I hadn't run. I
rebuilt the diffusion as a bit-permutation (49% avalanche, 2⁻¹⁰·⁵ differential)
and the lesson became true. **Cost:** the whole Module 5/7/8 cipher had to
change. **Residual risk:** at 16 bits / 4 rounds the *field* cipher's
differential (2⁻¹²·²) is only ~2 bits below the bit-permutation's (2⁻¹⁰·⁵), so
the "field wins" gap is carried mostly by the *branch-number guarantee* (2 vs
5), not the raw number. That's honest and correct, but it's a subtler
punchline than "the number cratered," and it may need more rounds (or a
by-round active-S-box plot) to land viscerally. Flagged for playtest.

**A2. My hand-picked MDS matrix wasn't MDS.** `circ(1,1,2,4)` over GF(2⁴) has
branch number 4, not 5. The test caught it; a search found `circ(1,1,2,3)`.
Lucky rhyme (its coefficients are AES's), but I should not have hardcoded a
matrix I hadn't verified. **Lesson taken:** the branch-number check is now a
test, not a comment.

---

## Category B — the central design bet, and why it might not survive a learner

**B1. "XOR is addition; the course forges multiplication" may be a designer's
delight, not a learner's felt need.** This reframe is the spine of my whole
pitch and I love it — which is exactly why I distrust it. The risk: a beginner
in Module 7 does not experience *"I am missing the multiplication operation."*
They experience *"my cipher broke."* The elegant arithmetic story
(add → forge multiply → field → AES) is legible *to me, looking back*. Whether
it is discoverable *forward*, by someone who has never heard "finite field," is
unproven. The seed spec's more modest "XOR is a goal" framing may actually be
safer pedagogy even though it's weaker theory. **This is the single biggest
untested assumption in the design**, and no amount of me re-reading it settles
it — only a playtest where learners are asked, at Module 7, "what do you think
your cipher is missing?" and we see whether anyone reaches toward "a way to
combine, not just move." If nobody does, the multiplication framing is
retrofitted narration and should be demoted.

**B2. The framing hides a real cheat: SubBytes is not *only* multiplication.**
The honest table says SubBytes = multiplicative *inverse* + an *affine* map.
The affine map is not field multiplication; it's there to kill fixed points and
algebraic simplicity. My "AES = add + multiply + shuffle" slogan quietly files
the affine step under "multiply." A sharp learner will notice, and the honest
answer ("the inverse gives nonlinearity; the affine step patches the inverse's
weaknesses") is a fourth idea the slogan elides. I'd rather surface it than get
caught.

---

## Category C — the gap between "demonstrated" and "claimed"

**C1. I built a differential *distinguisher*, not a differential *key
recovery*.** Module 7's promise is "Eve recovers key bits and MyCipher dies."
What runs today (`best_differential`) proves a high-probability differential
*exists* and that the field collapses it. It does **not** perform the
last-round key-guess that turns a distinguisher into recovered key material.
That step is real, teachable, and cheap at 16 bits — but it is not built, so
"Eve destroys it" is currently one honest step short of literal. A finished
Module 7 must ship the key-recovery, or the module's claim outruns its code.

**C2. Module 10's "silence" is partly stage-managed.** Eve's `attack(ctx)`
only tries what the `ctx` dict offers her. In the M10 demo I hand her a
`pair` that is `(ct, reversed(ct))` — a contrived "two-time-pad" input so
crib-drag has something to chew and visibly fail on. A skeptic is right to say
I chose Eve's inputs. The defense (each attack has a *shape* of input it needs,
and AES denies all of them) is true but under-built; the arsenal wiring
(`arsenal.py`) is the least principled code in the repo and reads like
scaffolding because it is.

**C3. Only 4 of 12 modules exist.** Built and tested: M0, M3, M8, M10, plus the
AES summit and the Eve engine. **Designed but unbuilt:** M1, M2, M4 (the linear
trap — I wrote `solve_linear_xor` but never demonstrated a live Gaussian
elimination breaking a real keystream), M5, M6, M7's key-recovery, M9's full
guided build, M11's epilogue (ECB penguin, bit-flip tampering). The connective
tissue — READMEs per module, the `learnings/NN.md` debrief workflow, `run.sh`,
exercises with TODO scaffolds — is specified, not written. **This repo is a
validated vertical slice and a design, not a course a student could take
today.** Saying otherwise would be the exact overclaim the design condemns.

---

## Category D — emotional-engine risks (unfalsifiable without playtest)

**D1. The M0→M10 reveal may feel rigged.** The key ships with the course, so a
learner could reasonably think "of course it decrypts — you gave me the key."
My framing ("the secret was the *machine*, not the key") is a genuine idea, but
it's a reframe delivered at the emotional climax, and reframes-at-the-climax
sometimes read as excuses. Mitigation worth testing: have the learner's *own*
Module 10 run produce the plaintext live, with the key visibly inert until
their AES touches it — which the current `secret.py` does, but the narrative
around it isn't written yet.

**D2. "Joy" is asserted by its author.** I ran every demo and they move *me*.
I am the worst possible judge — I know every punchline. The crib-drag and the
blob-speaks moments are engineered to be shareable, but "shareable" is a
hypothesis (Evaluation, Layer 5), not a result. Zero learners have seen this.

**D3. Twelve modules of build-and-break may exhaust before it awes.** The seed
spec worried Module 8 is where people quit. My structure adds a *second*
attention tax: every module is a small emotional whiplash (build something,
watch it die). Reward2Reason's walls are mostly environmental; mine are
personal defeats, twelve times. That's the design's strength (Eve is
continuous) and possibly its fatigue risk. The pre-planned 8a/8b split addresses
the hardest module; it does not address cumulative build-break fatigue.

---

## Category E — scope honesty (what I deliberately did not do)

- **No key-recovery, no linear-cryptanalysis, no real S-box design theory.**
  Defensible (the design locks the attack set at 3), but it means "you
  understand why AES looks like this" really means "…at the resolution of three
  attacks." A learner could leave believing differential + the field is the
  *whole* story; it's the load-bearing 80%.
- **The toy is GF(2⁴)/16-bit; AES is GF(2⁸)/128-bit.** The "one field apart"
  framing is honest but asks the learner to trust that everything scales. I
  never demonstrate the scaling; I assert it and then hand them the real AES.
  There is a real seam there.
- **No constant-time / side-channel anything.** Correctly out of scope, and the
  epilogue says so — but worth stating that the AES built here is a *pedagogical*
  AES, and the gap to a *deployable* one is another whole mountain the course
  only points at.

---

## The one thing I'd cut, and the one thing I'd defend to the end

**Cut:** the arsenal-wiring abstraction (`ctx` dicts, `Eve.grade`) is elegant
on paper and contrived in code (C2). If a playtest showed learners confused by
Eve's plumbing, I'd collapse her back to "a list of attack functions you run by
hand" and lose the Elo-ladder framing before I'd lose an hour of a learner's
trust.

**Defend:** *run every demo before you write its lesson.* It cost me two
rewrites in a single afternoon (A1, A2) and both times the demo was right and I
was wrong. Every remaining unbuilt module (Category C) is a place that discipline
has **not yet been applied** — which is precisely where I'd predict the next
false claim is hiding.
