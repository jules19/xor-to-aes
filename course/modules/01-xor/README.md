# Module 1 — The Unbreakable Idea

> Eve beat you in Module 0 because your key was one number out of 256. The fix
> sounds too simple to work: make the key as **random**, and as **long**, as the
> message itself. It doesn't just work — it produces the only cipher in history
> that is *provably, mathematically unbreakable*. And it's built from an
> operation you already know: XOR.
>
> Along the way you'll build your first real weapon and take it back from Eve.

## What you'll build

Everything goes in **`the_xor_cipher.py`** — three functions.

| # | function | what it is |
|---|----------|------------|
| 1 | `xor_bytes` | the XOR cipher — and encrypt *is* decrypt |
| 2 | `frequency_analysis` | **your first attack**: the weapon Eve beat you with, now yours |
| 3 | `one_time_pad_encrypt` | a fresh, full-length random key — the unbreakable cipher |

## Run it

```bash
cd course/modules/01-xor
python -m pytest test_module01.py -v
python theater.py
```

The theater walks the whole arc: XOR undoes itself; a short key leaks its
fingerprints and your new frequency-analysis weapon cracks it; then a
full-length random pad makes that same weapon — *your* weapon — find absolutely
nothing, and a randomness meter confirms the ciphertext is statistically
indistinguishable from noise.

## Two things just happened

**You repaid Module 0.** The frequency analysis Eve used to humiliate you is now
a function you wrote. By the Built-In Chip Rule it joins the arsenal for good —
and it was *you* who put it there. By the end of the course you will have
authored every weapon Eve owns.

**You met the goal of all cryptography.** The one-time pad is unbreakable
because the ciphertext could decrypt to *any* message of the same length,
depending on the key — so it reveals nothing at all. Secrecy, stated as a
target:

> **Combine your message with secret randomness until the result is
> indistinguishable from noise.**

Every cipher in the rest of this course — confusion, diffusion, rounds, AES
itself — is chasing this exact goal. Keep it in front of you.

## The reveal — you were handed half of AES

Look at the operation that combined message and key: **XOR**. It isn't just a
bitwise trick. XOR is **addition** — specifically, addition in the number system
AES is built from (you'll meet that system properly in Module 8, and it will
turn out you've been using its addition since right now).

So you already hold **half** of AES's arithmetic. The entire rest of the course
is the search for the other half — and the discovery, wall by wall, of why
addition *alone* is never enough.

## The catch, and the cliffhanger

The one-time pad is perfect and nearly useless: to send a 10-megabyte message
you need 10 megabytes of shared random key — you had to *already* secretly share
as much secret as you want to send. That contradiction is where **Module 2**
begins, and its "obvious" fix is the most catastrophic mistake in the whole
course. Fill in `learnings.md`, then go find out.
