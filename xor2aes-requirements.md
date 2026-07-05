---
date: 2026-06-21
topic: xor2aes-course
---

# XOR2AES — A Nand2Tetris-Style Cryptography Course

## Problem Frame

Most cryptography education starts in the middle — AES, TLS, PKI, HSMs — presented as
finished block diagrams to be memorized. The student never experiences *emergence*: they
learn the facts of crypto without ever feeling **why crypto looks the way it does**.
reward2reason proved the Nand2Tetris template works for intelligence (one reward signal →
a self-play engine). XOR2AES applies the same template to cryptography: start from a single
operation (XOR) and climb, wall by wall, to AES — a cipher the student validates against
NIST vectors with their own hands. The learner leaves thinking *"AES isn't magic; it's a
chain of forced engineering decisions, each one answering an attacker I watched succeed."*

The audience is the same builder reward2reason targets: comfortable writing Python, willing
to build from scratch, **not** assumed to have a crypto or abstract-algebra background. The
math (finite fields) must be *discovered as a solution*, never lectured.

---

## The Confrontable Engine: Eve as Examiner

The course's central design decision. reward2reason's emotional engine is an opponent you
lose to, build for ten modules, then beat. Crypto's natural adversary is the cryptanalyst —
and crucially, the adversary is the *only* thing that explains AES's structure (confusion
defeats linear cryptanalysis; diffusion defeats differential; GF(2⁸) guarantees an avalanche
bound). The attacker is therefore not theater bolted onto a construction course — **the
attacker is the examiner**, playing the exact role calculus plays in reward2reason's backprop
module: the thing that grades whether your work actually holds.

So the adversary is personified as **Eve**, provided infrastructure (the analog of `r2r`'s
arena/boss engine):

- **Loss first (Module 0):** Eve reads everything you send and prints your secret back at
  you, mocking. Your Caesar attempt is read instantly.
- **Build-and-break spine:** every cipher you construct, you (or Eve) then attack. The
  student **hand-builds ~3–4 canonical attacks**, each absorbed into Eve's permanent toolbox
  via the **Built-In Chip Rule** — build it once to understand it, then it becomes provided
  infra. This bounds attack-writing to the few attacks that teach the most, instead of one
  per module (which would be a second course).
- **Eve's toolbox is the opponent ladder:** any cipher can be ranked by which rung of Eve's
  arsenal breaks it (the Elo-ladder analog). "Survives levels 1–4, dies to differential."
- **Victory = Eve's silence (Module 10):** the student throws Eve's *entire earned arsenal*
  at their own AES. Every attack fails. For the first time, Eve's output flips from
  your-secret to garbage. The Module 0 ciphertext is revealed to have been AES all along.

**The emotional spine is "Eve2Silence," not "XOR2AES."** The title optimizes for elegance;
the felt story is the progressive *de-powering of an adversary*: Eve reads everything → reads
less → struggles → fails → silence. The student does not experience themselves as building a
cipher; they experience themselves as *taking power away from Eve*, one module at a time. This
is the course's structural edge over reward2reason: that course's adversary is **intermittent**
(present at the start and end; the middle walls — bandit, maze, generalization — are
environmental), whereas Eve is **continuous** — present in every single module. Cryptography
has a natural villain that reinforcement learning and computer architecture lack, and the whole
design exploits it.

---

## Module Map (proposed)

A tower in the reward2reason house style — primitive at the base, summit at the top, each
floor breaking one wall. ~12 modules (0–11) to match reward2reason's count and ramp.

```
  11  The Frontier        epilogue, no/little code — ECB penguin, no integrity, key exchange
  10  Eve's Silence       BOSS — whole arsenal vs your AES; all attacks fail; M0 reveal
   9  Building AES         SubBytes+ShiftRows+MixColumns+AddRoundKey; validate vs NIST vectors
   8  Finite Fields        ** the entire course ** — GF(2^8) DISCOVERED, never lectured
   7  Eve Destroys It      hand-build attack #3: differential cryptanalysis kills MyCipher
   6  Your Masterpiece     SPN: sub+perm+rounds+key schedule; you NAME it; Eve's toolbox bounces
   5  Diffusion            permutation layer; one-bit change spreads; avalanche appears
   4  Confusion            tiny S-box; XOR alone is linear, so nonlinearity becomes necessary
   3  Two-Time-Pad Disaster  reuse the pad to make it usable → Eve crib-drags both open; attack #2
   2  One-Time Pad         perfect secrecy — Eve's FIRST silence — but the key is as long as the message
   1  XOR                  the OTP goal: combine message with secret until output looks random
   0  The Lock             you lose: Eve reads your Caesar; you're handed a ciphertext (it's AES)
```

**What the primitive actually establishes (re: "is XOR the real primitive?").** AES is *not*
composed of XORs the way Tetris is composed of NANDs — SubBytes and MixColumns are field
operations, not XOR — so XOR is not a generative primitive in the strict Nand2Tetris sense.
Its job instead is to deliver the **one-time-pad goal** in Module 1: *secrecy means combining
your message with secret randomness until the result is indistinguishable from noise.* That
goal is the target every later layer approximates. Confusion, diffusion, rounds, and GF(2⁸)
are then not "more cipher properties" but **the engineering of faking the pad with a short key
instead of an infinite one.** Keep the title (elegance over purity); keep XOR; but state this
payload explicitly so the middle modules read as approximations of a single goal.

Hand-built attacks — **locked at exactly 3**: (1) frequency analysis (Caesar, M0–1), (2)
**two-time-pad crib-dragging** (M3 — `C1 ⊕ C2 = P1 ⊕ P2`; drag a guessed word and watch readable
English fall out of *both* messages at once), (3) differential cryptanalysis on the mini-SPN (M7,
the "calculus-is-the-examiner" hard attack). Linear cryptanalysis is *deliberately excluded*: it
would be another attack, not another revelation, and the design law here is *"the minimum number
of failures required to force the next abstraction,"* not historical completeness. Differential
alone delivers the only payload M7 needs: "I built a serious cipher" → "No, you didn't."

**Why OTP comes *before* the reuse disaster (M2 → M3), and why crib-dragging beats Kasiski.**
The causal chain must feel like *"of course this happened."* XOR with a key that repeats is the
immediate flaw in M1; the extreme fix is *never repeat* — a key as long as the message — which is
the **one-time pad (M2)**, and it earns Eve's first silence (provable perfect secrecy). But that
silence is hollow: the key is unusable. The tempting shortcut is to **reuse the pad**, and that is
the catastrophe (M3) — Eve crib-drags both messages open. This is a *direct consequence* of the
prior module, not a historical detour into Vigenère/Kasiski; and crib-dragging is the more
visceral, more runnable attack (you literally watch plaintext emerge). It also sets up the rest of
the tower precisely: you can't reuse a pad and can't ship an infinite fresh one, so you must
**stretch a short seed into a long unpredictable stream** — which is exactly what confusion,
diffusion, and rounds are *for*. Note the structural rhyme this buys: **M2 is Eve's first silence
(real but impractical); M10 is her final silence (real *and* practical)** — the whole course is the
distance between those two silences. **(Locked.)** This reorders the original draft and re-specifies
attack #2 from "period statistics" to crib-dragging — chosen because it builds a far cleaner
*necessity chain*: each module's wall is the unavoidable consequence of the previous module's fix,
with no historical detour.

**The cherish-then-destroy beat (M6 → M7).** Module 6 must end on a genuine high: the student
*names* their SP-network ("MyCipher"), runs it, and watches Eve's existing toolbox — frequency
analysis, repeating-key statistics — bounce off. The README says *"you may have just built
something real."* Module 7 then opens with differential cryptanalysis and MyCipher dies
publicly and violently. Students remember losing things they own and named; the ownership in
M6 is what makes the M7 death land. (This is the reward2reason Module-5 "The Wall" move — a
dedicated module whose only job is to make a failure *felt* — so it earns its own module rather
than a separate "6.5".)

---

## Module 8: The Finite-Field Wall (highest design priority)

This is the course's Module-6-backprop equivalent: everything before it is intuitive,
everything after it is payoff, and it is where students quit. It deserves more design effort
than every other module combined, and finite fields must arrive as a **felt need**, never as
"today we do algebra." This section designs the *runnable* ladder — what the student executes
and what number on screen refuses to improve until GF(2⁸) appears.

**The thematic core: the metric you trusted was the wrong metric.** In Module 5 the student
celebrated "avalanche appears!" — flip one input bit, ~half the output bits flip. But MyCipher
*had* good avalanche and still fell to differential cryptanalysis in Module 7. Module 8's
revelation is that **avalanche (how *many* bits change) was never the thing that mattered; what
matters is whether the attacker can *follow the difference* (how *traceable* the change is).**
This is the exact move reward2reason's Module 5 makes — 84% state-coverage looked like mastery
and meant nothing — and it is a signature move of this course family: *trust a metric, then
discover it was the wrong yardstick.*

**Critical framing — branch number must NOT become "the new real metric."** The danger is that
the module reads as *"avalanche was fake, branch number is real,"* which secretly recreates the
very mistake it teaches: trusting a visible proxy. The deeper lesson is one level up —
**every metric is a proxy; the only ground truth is whether the adversary still succeeds.**
Avalanche, active-S-box count, trail probability, and branch number are all *instruments* — they
*predict* Eve, they are not Eve. The terminal question at the end of every beat is always the
same: **can Eve still follow the difference / does her attack still succeed?** Branch number is
introduced as the best *predictor* we have of that answer (and a permutation cannot raise it above
2), but the examiner is never a number on a dashboard — it is Eve running her attack. If the
module ever drifts into "optimize the branch number because branch numbers are good," it has lost
the plot. This guards the meta-lesson: *metrics are proxies, attack success is reality.*

**Provided infra (Built-In Chips):** the S-box, the permutation, MyCipher, and — crucially —
**Eve's differential tracker from Module 7**, reused here as the measuring instrument (an
instrument that *serves* Eve's verdict, never replaces it).

### Beat 1 — Follow the bit (the felt wall, runnable)

The student writes `active_bytes_per_round(cipher, input_difference)` — push a one-byte
difference through the cipher and return, per round, the set of byte positions whose value
*could* differ. Theater prints it as an ASCII 4×4 state grid per round.

- On permutation-MyCipher the difference is a **sparse, walkable trail** — a handful of active
  bytes you can literally watch hop from position to position. The tracker also prints the
  **best-trail probability / active-S-box count**: few active S-boxes ⇒ a high-probability
  characteristic ⇒ *this is exactly why Module 7's attack worked.* The escalations the student
  reaches for — more rounds, bigger permutations — barely move the number, because a permutation
  *relocates* information without ever making one output byte *depend on several input bytes.*
- Felt wall, in the student's own words: **"the bit travels but never mixes; the attacker can
  still follow it."** ("Need better diffusion" is too abstract to be a wall; *"need better
  mixing"* is the felt version.)

### Beat 2 — Combining breaks reversibility (the second wall, runnable)

The student's natural fix is to make outputs *combine* inputs, so they try the obvious thing:
`mix = XOR each byte with its neighbor` (`y[i] = x[i] ^ x[i+1]`). Re-run the tracker: the
difference **cloud now saturates the whole state in two rounds.** Mixing works!

Then they try to decrypt — and `inv_mix` doesn't exist. A demo searches and **prints two
distinct inputs that produce the same output** (the rows of that transform sum to zero over
GF(2), so it is rank-deficient and collides). The cipher is now unbreakable *and* unusable.

- Felt wall: **mixing that combines must also be *undoable*, and most ways of combining destroy
  information.** The student then tries multiply-by-a-constant on bytes and discovers ordinary
  mod-256 arithmetic fails the same way — `×2 mod 256` collapses (`2·0 = 2·128 = 0`); only some
  multipliers are invertible and the structure is ugly and doesn't play nicely with XOR.

### Beat 3 — Reversible mixing *is* a field (the resolution)

The student now states three demands they arrived at themselves: *(1) one byte should influence
many; (2) addition should be XOR, to compose with everything already built; (3) **every nonzero
multiplier must be invertible**, so any mixing matrix can be undone.* **That triple of demands is
the definition of GF(2⁸)** — and the words "finite field" are introduced only now, as the *name*
of the thing they already specified.

- The one genuinely new computation: `gf_mul(a, b)` — multiply two bytes by shift-and-XOR
  reduced modulo an irreducible polynomial (the standard `xtime` ladder). The reveal names it
  "multiplication mod an irreducible polynomial"; irreducibility is *what guarantees* demand (3).
- `mix_columns` (coefficients 2,3,1,1) and `inv_mix_columns` (14,11,13,9) over `gf_mul`. Re-run
  the tracker: the difference saturates in two rounds **and** decryption round-trips. Re-run
  **Eve's differential attack from Module 7 — and it fails**, because the best-trail probability
  has collapsed. The mixing layer is the thing that finally blunts Eve's hardest weapon, directly
  foreshadowing the Module 10 silence.

### Deliverables (reward2reason house style)

- Student file (`the_mixer.py` or similar) with TODOs: `active_bytes_per_round`, the naive
  `mix_xor_neighbors` + its (impossible) inverse, `gf_mul`, `mix_columns`, `inv_mix_columns`.
- Theater (`__main__`): the per-round ASCII active-byte grids for permutation vs. naive-mix vs.
  MixColumns, side by side, plus the best-trail-probability number under each.
- Tests: the **load-bearing examiner is Eve** — *Eve's differential attack succeeds against the
  permutation cipher and fails against the MixColumns cipher.* That is the security claim; everything
  else is a diagnostic. Supporting (instrument) tests: `gf_mul` against known vectors (e.g.
  `0x57 · 0x83 = 0xC1`); `inv_mix_columns(mix_columns(x)) == x` (reversibility — the crux,
  machine-enforced); a test asserting the naive XOR-neighbor mixer *has* a collision (the wall,
  asserted as a fact). Branch number / active-S-box counts may be *printed* as predictors, but are
  deliberately **not** the pass/fail gate — to avoid teaching "optimize the number," the mistake
  the module exists to dismantle.

### Honesty notes (forced vs. conventional)

Keep the inevitability honest, per this course's standard: *irreducibility* of the modulus is
**forced** (it is what makes every nonzero element invertible), but the *specific* polynomial
(AES's `0x11B`) and the *specific* MixColumns coefficients are **standardization choices** — any
irreducible polynomial and any MDS matrix would serve. Say so, the way we keep XOR-the-title and
ShiftRows-stays-a-permutation honest. "AES could not have looked *very* different" — not "AES
could only have looked exactly like this."

### Structure recommendation

Keep this as **one dense module**, the deliberate hard wall — mirroring reward2reason's single
dense backprop module (which builds an entire autodiff engine in one go). The three beats give it
clear internal structure. Fallback if playtesting shows fatigue: split into 8a (Beats 1–2: the
wrong metric + the reversibility wall) and 8b (Beat 3: the field + MixColumns) — at the cost of
the clean 0–11 count.

---

## Requirements

**Pedagogical format (inherit from reward2reason)**
- R1. Each module breaks exactly one named wall, stated as an impossibility in its `README.md`,
  then resolved by code the student writes.
- R2. Invent-first, name-after: the student builds the mechanism, *then* the README's "reveal"
  gives it its formal name (e.g., builds a substitution box, then learns "S-box / confusion").
- R3. Every module ends *running* — a `__main__` demo ("theater") plus `pytest` tests that bind
  pass/fail. No dead zones; the dependency chain is executable end to end.
- R4. The Built-In Chip Rule: once the student hand-builds a primitive (a cipher component or an
  attack), it becomes provided infrastructure they may import in later modules.
- R5. A retrospective final module with little or no code that maps the frontier beyond AES and
  places the student on it ("you are here") — the analog of reward2reason's Module 11. Its identity
  line is the distinctive payoff: where reward2reason ends *"I built the mind,"* XOR2AES ends
  **"I built both sides of the war"** — the student authored the attacker *and* the defender, and
  the attacker lost. Name it explicitly.

**The Eve engine (thin-engine model)**
- R6. Eve is a *thin* engine: the provided scaffolding only orchestrates (run each attack in the
  toolbox against a ciphertext, format the taunt, rank the cipher). Every **attack** — the
  cryptographically meaningful part — is student-authored. No cryptographically meaningful step
  happens offstage. ("Thin" means the student authors the attacks, not every line of the harness.)
- R6a. Eve ships with exactly one pre-loaded seed attack — frequency analysis — which is how she
  defeats the student in Module 0 (before they have built anything). The student's first hand-built
  attack *re-derives* frequency analysis and takes ownership of it, so Module 0's defeat becomes a
  debt repaid rather than magic, and by the summit the student has authored Eve's entire arsenal.
- R7. From Module 0, Eve successfully reads the student's weak ciphers; the felt arc is shutting
  her up. At the summit she fails for the first time on a real message.
- R8. Each hand-built attack is absorbed into Eve's toolbox after the module that builds it, so
  her power compounds and the summit throws the full earned arsenal.
- R9. Eve can rank any cipher by the weakest rung of her toolbox that breaks it (the difficulty-
  ladder / Elo analog), surfaced in module theater.

**Narrative and emotional engine**
- R13. The course frames the through-line as the progressive *de-powering of Eve* ("Eve2Silence"):
  she is present and active in every module, reading less each time, until she fails at the summit.
- R14. Module 1 frames XOR as the *one-time-pad goal* — combine the message with a secret until the
  output is indistinguishable from random — so every later layer reads as approximating that single
  target with a short key rather than as an unrelated new property.
- R15. Module 6 ends on an engineered high: the student *names* their SP-network cipher and watches
  Eve's existing toolbox fail against it; Module 7 then destroys that named cipher via the hand-built
  differential attack. Ownership before destruction is required, not incidental.
- R16. The Module 0 ciphertext, decrypted by the student's own AES at the summit, is not filler —
  it is a message addressed to the student at the moment of decryption (e.g. *"Everything below this
  line is plaintext. Eve is silent now. You built the machine that read this."*), turning the
  narrative into a self-referential loop. It must be a real message encrypted under the AES the
  student builds.
- R17. The "metric-betrayal" pattern is a deliberate, named structural move: at least once the
  student trusts a visible metric (avalanche) that is later revealed insufficient against reality
  (Eve), with the meta-lesson being *metrics are proxies; adversary success is ground truth* — not
  *"the old metric was fake, this new metric is real."* (Proposed as a house rule for the course
  family — see Key Decisions.)

**The summit and validation**
- R10. The student's AES implementation is validated against published NIST test vectors as the
  binary proof of correctness (the "calculus is the examiner" equivalent — an external,
  non-negotiable grader).
- R11. The epilogue demonstrates AES's *insufficiency* concretely — at minimum the ECB-penguin
  failure (same block → same ciphertext) and the lack of integrity (Eve can tamper even when she
  can't read) — and gestures at modes, MACs/AEAD, and key exchange as the next mountains.

**Tooling (match reward2reason)**
- R12. Pure Python, minimal dependencies (numpy-or-less), laptop-runnable in seconds-to-minutes
  per module; tests via `pytest`; same `learnings/NN-name.md` debrief workflow per module.

---

## Success Criteria

- A learner who finishes can implement AES from scratch, pass NIST vectors, and *explain why
  each layer exists by naming the attack it defeats* — not just recite the block diagram.
- The Module 0 → Module 10 reveal lands emotionally: the ciphertext you couldn't read at the
  start was the thing you ultimately built, and its plaintext speaks back to you.
- By the summit the student has authored **both the lock and the lockpicker** — AES *and* every
  attack in Eve's arsenal — and the lockpicker cannot open the lock. The symmetry is the ending.
- A downstream planner can take this document and the reward2reason repo and produce a module-
  by-module build plan without having to invent the spine, the summit, or the engine.
- The GF(2⁸) module does not become the place students bounce off — finite fields arrive as a
  felt need, not a math lecture.

---

## Scope Boundaries

- **Ends at AES**, not TLS. Modes, MACs, AEAD, Diffie-Hellman, certificates, and the handshake
  are *mapped* in the epilogue but not built. (The full "XOR2TLS" moonshot is a possible sequel,
  explicitly out of scope here.)
- Not a cryptanalysis course: the student hand-builds only ~3–4 canonical attacks for
  understanding; the rest live in Eve as provided infra.
- No production-grade/constant-time/side-channel-hardened crypto. This is a pedagogical AES, with
  the epilogue noting that real deployment is a further mountain.
- No asymmetric crypto (RSA/ECC) in the main arc — at most a forward-pointer in the epilogue.
- Not a from-zero Python course; assumes coding fluency, assumes *no* crypto/algebra background.

---

## Key Decisions

- **Summit = AES + a frontier epilogue** (not bare AES, not full TLS): keeps the primitive→summit
  arc tight and honest while showing the student the larger world, mirroring reward2reason M11.
- **Adversary as embodied examiner (Eve), not a static test harness:** crypto's design decisions
  are *only* explicable through the attacker, so the attacker must be present at every wall.
- **Build-and-break with the Built-In Chip Rule, ~3–4 hand-built attacks:** preserves the
  "feel the vulnerability" insight without doubling the course into a cryptanalysis track.
- **Loss-first structure preserved:** Module 0 is a defeat (Eve reads you), echoing the
  Connect-Four boss that beats you before you build.
- **Eve is continuous, not intermittent:** the deliberate improvement over reward2reason, whose
  adversary appears only at the start and end. Crypto's natural villain lets the adversary grade
  every module — this is the course's structural edge, not a cosmetic theme.
- **Primitive stays XOR, but its payload is the OTP goal:** XOR is not a generative primitive
  (AES is not made of XORs), so Module 1 must establish XOR-as-one-time-pad — the looking-random
  target the rest of the course approximates with a short key. Title kept for elegance.
- **Cherish-then-destroy folded into M6→M7, not a separate "6.5":** the student names and runs a
  cipher they're proud of (M6 high), then watches it die to differential cryptanalysis (M7),
  preserving the clean 0–11 count. Open to an explicit 6.5 if playtesting shows the beat needs more room.
- **Attack set locked at 3 (frequency, two-time-pad crib-drag, differential):** minimum failures to
  force each abstraction; linear cryptanalysis excluded as "another attack, not another revelation."
- **Eve is a thin engine, not black-box:** the student authors every attack (only orchestration is
  provided), because in this house style nothing cryptographically meaningful happens offstage. This
  buys the lock-and-lockpicker symmetry — the student builds both AES and its attacker.
- **OTP precedes the reuse disaster (M2 then M3), via two-time-pad not Vigenère/Kasiski:** chosen for
  causal continuity ("of course this happened") — reuse is a *direct consequence* of having a pad,
  not a historical detour — and because crib-dragging is the more visceral, runnable attack. Buys the
  two-silences rhyme (M2 first/hollow silence, M10 final/real silence). **Locked** — it builds a
  cleaner necessity chain than period statistics ever could: every wall is the unavoidable
  consequence of the previous fix, no historical detour.
- **Metric-betrayal as a house rule, with adversary-not-metric as ground truth:** each act contains a
  moment where a trusted metric (avalanche) proves insufficient — but the lesson is *metrics are
  proxies; adversary success is reality*, never *"the new metric is the real one."* Eve, not branch
  number, stays the examiner. Proposed as a reusable pattern across the course family (alongside
  reward2reason's coverage≠understanding, win-rate≠generalization).

---

## Dependencies / Assumptions

- Assumes the reward2reason repo's conventions are the template: `modules/NN-name/`, `tests/
  test_moduleNN.py`, a provided infra package, `learnings/`, `run.sh`/Docker, the compound-
  learning debrief workflow. (Verified against the current repo during this brainstorm.)
- Assumes published NIST AES test vectors are usable as the external grader (standard FIPS-197
  vectors — to confirm at planning time).

---

## Outstanding Questions

### Resolve Before Planning

- *(none — both prior blockers resolved: attack set locked at 3; Eve is a thin engine. See Key Decisions.)*

### Deferred to Planning

- [Affects R8 / Module 8][Needs research] The GF(2⁸) treatment now has a *proposed* path (see
  "Module 8: The Finite-Field Wall" above — failed-diffusion ladder ending at "I need reversible
  arithmetic" = a field). Planning's job is to validate it in playtesting, not invent it; this
  remains the Module-6-backprop-equivalent risk and the top design priority.
- *(Resolved & locked)* Repeating-key framing: **two-time-pad crib-dragging**, with OTP reordered
  before the reuse disaster (M2 → M3). See Key Decisions.
- [Affects R6][Technical] Eve's API shape and how toolbox compounding is implemented as
  importable infra.

---

## Next Steps

-> `/ce-plan` for a module-by-module build plan. No blockers remain. Planning's highest-priority
job is Module 8 (the GF(2⁸) "mix-and-unmix" ladder) — the one place a strong student can still
bounce off — followed by the repeating-key framing (M2) and Eve's concrete thin-engine API.
