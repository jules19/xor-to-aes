# Module 10 — Eve's Silence

> This is the rematch. Ten modules ago, Eve read your Caesar cipher in seconds
> and slid a blob of bytes across the table you couldn't begin to open. Since
> then you have hand-built every weapon she owns — frequency analysis, the
> two-time-pad crib-drag, differential cryptanalysis — and in Module 9 you
> finished a cipher those weapons have never touched.
>
> **Now you throw all of them at it at once.** And for the first time since
> Module 0, Eve has nothing to say. Then you pick up the blob.

There is no new cryptography in this module. Everything here you already built.
This is where it pays off.

## What you'll build

Everything goes in **`the_verdict.py`** — three small functions that assemble
what you already own.

| # | function | what it does |
|---|----------|--------------|
| 1 | `weakest_break` | run Eve's arsenal weakest-first; report the lowest rung that breaks a cipher (or `None`) |
| 2 | `eve_is_silent` | did the cipher survive the *entire* arsenal? |
| 3 | `read_the_blob` | chain your AES in CBC mode to finally read the Module 0 ciphertext |

Eve's arsenal (`ARSENAL`) and your AES (`encrypt_block`/`decrypt_block`) are
provided — they are the Built-In Chips you earned in Modules 1, 3, 7, and 9. So
is the gauntlet: `build_gauntlet()` hands you your own past ciphers in the order
you built them, ending with your AES.

## Run the boss fight

```bash
cd course/modules/10-eves-silence
python -m pytest test_module10.py -v      # green = the summit is real
python theater.py                          # watch it happen
```

The theater walks Eve up the ladder:

```
  Caesar (M0)                      |  broken at rung 1 (frequency-analysis)
  Two-time pad (M3)                |  broken at rung 3 (crib-drag)
  Permutation MyCipher (M6)        |  broken at rung 7 (differential)
  Your AES (M9)                    |  Eve: ...  ( SILENCE )
```

That climbing rung is the whole course in one column: every module, you took
one more weapon out of Eve's hands, until the cipher you built defeats all of
them. **The felt story was never "XOR2AES." It was "Eve to Silence" — the
progressive de-powering of an adversary, one module at a time.**

The load-bearing test, `test_aes_silences_the_whole_arsenal`, asserts exactly
that: `weakest_break(your_AES) is None`, and every cipher before it still falls.

## Notice what just happened

An "attack" meant something different for each cipher — frequency analysis
*recovered plaintext*, crib-drag *bled real words out of pad reuse*, differential
*distinguished the cipher from random*. They assume different things and look for
different weaknesses. **That is exactly why a real cipher has to survive all of
them at once**, and why you spent the whole course collecting them: a cipher is
only as strong as the *weakest* attack that breaks it. AES survives the arsenal
you built because every one of its layers answers one of these attackers by
name — the S-box answers frequency and linear structure, the field mixing
answers differential, the key schedule and randomized mode deny crib-drag its
reused keystream.

## The reveal — the blob speaks

The bytes Eve handed you in Module 0 were never noise. They were AES-CBC
ciphertext all along — a message waiting ten modules for a machine that could
read it. You just built that machine. When `read_the_blob` runs, it says:

```
Everything below this line is plaintext.
Eve is silent now -- you took her voice one module at a time.
You built the lock and you built the lockpick, and the lock won.
...
```

The key shipped with the course from the start. The secret was never the key —
it was *a machine able to use it*, and you spent ten modules becoming the person
who could build it.

## Debrief & cliffhanger

Fill in `learnings.md`. Then, one loose thread: `read_the_blob` made you chain
each block onto the previous one. Why? What breaks if you *don't* — if you just
encrypt every block on its own? Eve isn't quite as silent as she looks. That
crack is where **Module 11 — The Frontier** begins.
