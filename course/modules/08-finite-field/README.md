# Module 8 — The Finite Field

> You built a real cipher. In **Module 5** it passed the test you trusted most —
> flip one input bit, half the output bits flip. Total avalanche. In **Module 7**
> you watched Eve break it anyway.
>
> **This module's wall:** with the only tools you have — moving bits around —
> you cannot make a difference *stop being followable*. You can shuffle bits all
> day; you cannot make one piece of the output truly *depend on several* pieces
> of the input **and still be able to undo it**. Until you can, Eve follows any
> difference straight through your cipher.
>
> By the end you will have built the missing tool with your own hands, and you
> will have written its *definition* before anyone tells you its *name*.

This is the hardest module in the course and the one everything points at. Take
your time. It has one genuinely new idea in it, and it is worth it.

---

## 0. Feel the wall first (5 minutes, no coding)

```bash
cd course/modules/08-finite-field
python theater.py
```

It stops almost immediately — your code isn't written yet. But read **Beat 0**
that it prints first:

```
   MyCipher avalanche = 49%   (you celebrated this!)
   yet Eve's differential still grips it at p = 2^-10.5
```

Sit with that. The cipher you were proud of has *near-perfect avalanche* and
Eve breaks it regardless. **Avalanche measures how *many* bits move. Eve asks
whether she can *follow* the difference.** They are not the same question, and
you have been trusting the wrong one. Do not read on until that bothers you.

---

## 1. What you'll build

Everything happens in **`the_mixer.py`**. Four functions, in order — each a wall
you must hit before the next makes sense. You may import anything you earned in
earlier modules from **`provided.py`** (the S-box, your cipher harness, Eve's
differential instruments — the Built-In Chip Rule).

| # | function | the wall it answers |
|---|----------|---------------------|
| 1 | `gf_mul(a, b, mod)` | the one new idea: multiply in a finite field |
| 2 | `mix_xor_neighbor` | combining by XOR mixes — but cannot be undone |
| 3 | `mix_field` | combining by *multiplication* mixes **and** undoes |
| 4 | `inv_mix_field` | prove it: the mixing round-trips |

Work function by function. After each, run the theater again and watch that
beat come alive with *your* code. The comments in `the_mixer.py` walk you
through the algorithm for each — enough to build it, not enough to rob you of
the click when it works.

---

## 2. You're done when the examiner is green

```bash
python -m pytest test_module08.py -v
```

The load-bearing test is **`test_field_defeats_differential`**. Read it. It does
not check a number on a dashboard — it runs *Eve's actual attack* against your
cipher and demands it fail. Same cipher, same key; the only thing that changes
is the mixing layer, and that one change is the difference between Eve winning
and Eve losing. **Eve is the examiner.** The branch-number test is a
*diagnostic* — a good predictor, never the judge — precisely so you never fall
into "optimize the number," which is the exact mistake this module exists to
dismantle.

Stuck? `solution.py` is right here. It ships on purpose — pretending you can't
find it is naive. But the thing this course gives you is the *experience of the
wall breaking*, and that is the one thing copy-paste cannot hand you.

---

## 3. The reveal — read only after the tests pass

You just wrote the definition of a **finite field** before anyone said the
words. You demanded three things, each forced by a wall you hit yourself:

1. **one piece must influence many** — because a permutation only *relocated*
   the difference and Eve followed it (Beat 1);
2. **addition must stay XOR** — because everything you've built since Module 1
   is made of it;
3. **every nonzero multiplier must be invertible** — because combining that
   *couldn't* be undone gave you a cipher no one could decrypt (Beat 2).

A set of elements with an addition (XOR) and a multiplication (`gf_mul`) in
which every nonzero element has an inverse **is a finite field**, written
GF(2ⁿ). The "irreducible polynomial" you reduced by is not a magic constant —
*irreducibility is exactly the property that guarantees demand 3*: that every
nonzero element can be undone.

And now look back at the very start of the course. **XOR, in Module 1, was this
field's *addition*.** You have spent eight modules discovering that you also
needed its *multiplication* — and you just built it. You didn't learn a new
cipher property. You finished the *arithmetic*.

Two things worth noticing:

- Your `gf_mul` took a `mod` parameter, so the *same function* multiplies in the
  toy field (`0x13`) and in **AES's** field (`0x11B`). `gf_mul(0x57, 0x83,
  0x11B) == 0xC1` — that is a real AES computation, and you just ran it. A field
  is a field.
- Your mixing matrix's coefficients are `{1,1,2,3}`. AES MixColumns' are
  `{2,3,1,1}`. **The same recipe, one field apart.**

---

## 4. Debrief

Fill in `learnings.md` before moving on — one honest paragraph on where you got
stuck and what finally clicked. (Future-you, building Module 9, will thank you.)

## 5. The cliffhanger

Your field mixer has branch number **5**: one nibble in forces *all four* out —
a guarantee no permutation can make. Eve's hardest weapon just went blunt.

She has one module left to try everything she has ever learned against the
cipher you are about to assemble. Bring the field to **Module 9**. Build AES.
