# Module 3 — The Two-Time Pad

> The one-time pad was perfect but unusable — you kept needing fresh key. So the
> operator did the obvious, tempting, catastrophic thing: they used the same pad
> twice. This module is the disaster that follows, and *you* are the one who
> inflicts it. You build crib-dragging — your second weapon, and the one that
> teaches you why every later module exists.

## What you'll build

Everything goes in **`the_attack.py`** — three functions that recover plaintext
with no key at all.

| # | function | what it does |
|---|----------|--------------|
| 1 | `combine` | XOR the two ciphertexts so the shared key **cancels** |
| 2 | `english_score` | recognise plaintext when it appears |
| 3 | `crib_drag` | drag a guessed word until real English falls out of both messages |

## Run the attack

```bash
cd course/modules/03-two-time-pad
python -m pytest test_module03.py -v
python theater.py
```

The theater hands you two ciphertexts encrypted under the same pad — and *no
key*. You XOR them (the key vanishes), drag the word `" the "` along the result,
and watch fragments of both secret messages surface. You are reading mail no one
gave you the key to.

## Why it works — the key cancels itself

If two messages share a pad `k`:

```
    c1 = p1 XOR k
    c2 = p2 XOR k
    c1 XOR c2 = p1 XOR p2        <- k is gone, no key involved
```

Now you're holding the XOR of two English messages. English is *redundant* — full
of `the`, spaces, common letters — so guessing a word in one message and XOR-ing
it in reveals the aligned bytes of the *other*. Guess right and readable text
falls out of both at once. This isn't a toy: it's the real bug behind the Venona
break of Soviet cables and the collapse of WEP Wi-Fi encryption.

The test `test_the_pad_is_the_only_flaw` proves the point precisely: with two
*different* pads, the very same crib-drag finds nothing. **The flaw is reuse, not
XOR.**

## The wall — the trap that shapes the whole course

Put Modules 2 and 3 together and you're boxed in:

- **can't reuse a short key** — Eve crib-drags you open (you just did it);
- **can't ship a fresh long key** — that was the one-time pad's fatal catch.

The only escape is to **stretch a short key into a long stream that merely
*looks* as random as a true pad.** Faking the pad with a short key — that is
exactly what confusion, diffusion, rounds, and ultimately AES are *for*. Every
remaining module is one more piece of that fake.

Your crib-drag now joins Eve's permanent toolbox (rung 3). By Module 10 you'll
throw it, and everything else you build, at your own AES — and it will bounce.

## Debrief & cliffhanger

Fill in `learnings.md`. Then: you need a keystream that *looks* random but comes
from a short key. Your first instinct will be to build it out of more XOR and bit
shuffling. In **Module 4**, Eve shows you why anything built from XOR alone —
however clever — falls in a single shot. You need something XOR can't give you.
