# Module 4 — The Linear Trap

> Module 3 left you needing to stretch a **short** key into a long stream that
> merely *looks* as random as a one-time pad. You reach for the only tools you
> have — XOR and bit shifts — and build a keystream generator out of them. It
> works. The output is gloriously random; you encrypt a message and it comes
> out looking like pure noise. You've faked the pad!
>
> You haven't. Eve checks one property, and computes your key from a dozen
> bytes of guessed text — no searching, just algebra. This is the wall that
> forces every remaining idea in the course.

## What you'll build

Everything goes in **`the_keystream.py`** — a real (linear) stream cipher, and
the attack that demolishes it.

| # | function | what it does |
|---|----------|--------------|
| 1 | `keystream` | a linear-feedback shift register: short key → long, random-looking stream |
| 2 | `is_linear` | check superposition — the property that dooms it |
| 3 | `recover_key` | probe the generator, build a linear system, and **solve** for the key |

The Gaussian-elimination solver (`solve_gf2`) is provided — it's plain linear
algebra, not cryptography. What Eve *does* with it is the lesson.

## Run it

```bash
cd course/modules/04-the-linear-trap
python -m pytest test_module04.py -v
python theater.py
```

The theater shows your stream passing the randomness meter with flying colours,
then Eve confirming `is_linear()` is `True`, probing the generator, and
recovering your exact 32-bit key from ~12 known bytes — then decrypting the
whole message she never had the key for.

## Why it falls — linear means solvable

Everything you built is XOR and shifting, and both are **linear over GF(2)**. So
your entire keystream obeys *superposition*:

```
    keystream(a XOR b)  ==  keystream(a) XOR keystream(b)
```

That one fact is fatal. It means every output bit is a fixed XOR of key bits —
`output_i = (row_i) · key` — and Eve can learn each `row_i` just by running your
own generator on simple inputs (the basis keys `1<<j`). A handful of known
plaintext bytes give her that many equations, and a linear system with as many
independent equations as unknowns has exactly one solution. She doesn't *search*
your 2³² keys; she *computes* the answer, the way you'd solve for x in algebra
class. Bigger registers and cleverer taps don't help — they're all still linear,
all still one solve away.

## The reveal — you need something XOR can't give you

Here is the first crack in "XOR is all you need." Addition (XOR) is **linear**,
and linear ciphers dissolve under linear algebra. To stop Eve you need a step
whose output is *not* a straight-line function of its input — a genuinely
**nonlinear** operation. Cryptographers call this missing ingredient
**confusion**.

Notice what that means for the thesis of this whole course. You were handed
*addition* in Module 1. Here you hit the wall proving addition **alone** can
never be secure. The nonlinear operation you're missing is the shadow of the
course's other half — *multiplication* — and you'll build your first taste of it
in Module 5 as a lookup table called an **S-box**, then discover what it really
is in Module 8.

## Debrief & cliffhanger

Fill in `learnings.md`. Then, Module 5: you add one small nonlinear box to your
cipher, re-run Eve's linear solve — and watch it fail for the first time. But a
new, subtler weakness will be hiding in plain sight, dressed up as a metric you'll
be very proud of.
