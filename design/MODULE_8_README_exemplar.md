# Exemplar: the learner-facing README for Module 8

*This is what a single module's `README.md` looks like in the house style —
the format every module follows (wall stated as impossibility → build → ends
running → reveal names it). Included as a concrete pattern, since the per-module
READMEs are otherwise unbuilt (see CRITIQUE.md, C3). Module 8 chosen because it
is the course's crown and is fully validated in code.*

---

# Module 8 — The Wall

> You have built a real cipher. In Module 5 you watched it pass the test you
> most trusted: flip one input bit, and half the output bits flip. Beautiful,
> total avalanche. In Module 7 you watched Eve break it anyway.
>
> **This module's wall: you cannot make a difference *disappear* using the only
> tools you have.** You can move bits around all day. You cannot make one byte
> of the output truly *depend on several* bytes of the input — not reversibly.
> And until you can, Eve can follow any difference straight through your cipher.
>
> By the end of this module you will have built the missing tool with your own
> hands, and you will not have to be told its name — you will have written its
> definition before you hear it.

## Before you start

Run this and sit with it:

```bash
python -m xor2aes.modules.m08_finite_field
```

Watch Beat 0. Your cipher has 49% avalanche and Eve's differential still grips
it at 2⁻¹⁰·⁵. **The metric you trusted was measuring the wrong thing.** Do not
read on until that bothers you.

## What you'll build (`the_mixer.py`)

Four TODOs. Each one is a wall you hit before the next is possible.

1. `active_bytes(mix, input_diff)` — push a one-nibble difference through a
   mixing layer and report which positions could differ. Run it on the
   permutation. **Watch the difference stay trapped in one place.** That is why
   Eve wins: she only ever has to watch one nibble.

2. `mix_xor_neighbor(state)` — your first real attempt to make bytes *combine*:
   `y[i] = x[i] ^ x[i+1]`. Run `active_bytes` again — the difference finally
   spreads! Then try to write its inverse. You can't. Find the two inputs that
   collide (the test makes you). **Combining destroyed information.**

3. `gf_mul(a, b)` — multiply two bytes by shift-and-XOR, reducing modulo an
   irreducible polynomial. This is the one genuinely new computation in the
   whole course. It is grade-school multiplication in binary with a twist that
   keeps the answer one byte wide.

4. `mix_field(state)` and its inverse — mix by multiplying with a fixed matrix
   over `gf_mul`. Run `active_bytes`: the difference spreads. Run the inverse:
   it round-trips. Run Eve's differential from Module 7: **it fails.**

## You are done when

```bash
pytest tests/test_course.py -k "field or mixer or metric" -q
```

is green. The load-bearing gate is not a number on a dashboard — it is
`test_field_defeats_differential`: *Eve's attack succeeds against the
permutation cipher and fails against yours.* The branch-number test is a
diagnostic; **Eve is the examiner.**

## The reveal (read only after the tests pass)

You just wrote the definition of a **finite field** before anyone said the
words. You demanded three things, in order, because each was forced by a wall:

1. *one byte must influence many* — because a permutation only relocates, and
   Eve followed it (Beat 1);
2. *addition must stay XOR* — because everything you built since Module 1 is
   made of it;
3. *every nonzero multiplier must be invertible* — because combining that
   can't be undone gave you a cipher nobody could decrypt (Beat 2).

A set of elements with an addition (XOR) and a multiplication (`gf_mul`) where
every nonzero element has an inverse **is a finite field**, written GF(2⁸). The
"irreducible polynomial" you reduced by is not a magic constant — *irreducibility
is the exact property that guarantees demand 3*, that every nonzero byte can be
undone.

And the thing you built has a name you'll meet again in one module: it is
**MixColumns**, and the field is where **all** of AES lives. Remember XOR, back
in Module 1? That was this field's *addition*. You have spent eleven modules
discovering you also needed its *multiplication*. You just finished the
arithmetic.

## The cliffhanger

Your field mixer has branch number 5: one byte in forces all four out, a
guarantee no permutation can make. Eve's hardest weapon just went blunt.

She has one module left to try everything she has ever known on the cipher you
are about to assemble. Bring the whole field to Module 9. Build AES.
