# Module 9 — Building AES

> This is the summit. Everything you have built since Module 1 — XOR as the
> field's addition, confusion, diffusion, and in Module 8 the field's
> *multiplication* — comes together here into AES-128, the cipher that guards
> most of the secrets on Earth.
>
> **There is no wall in this module.** The walls are behind you. This module is
> the assembly, and its examiner is not Eve and not a metric — it is the United
> States government. Your AES either reproduces the exact bytes in the published
> FIPS-197 test vector, or it doesn't. Nothing to argue with. That is the
> point.

## What you'll build

Everything goes in **`the_cipher.py`** — nine functions, in dependency order, so
you build each on solid ground. From Module 8 you earned **`gf_mul`**; it's
provided now, and you'll lean on it hard.

| # | function | what it is |
|---|----------|-----------|
| 1 | `gf_inverse` | the field inverse, via your `gf_mul` — the seed of the S-box |
| 2 | `sub_byte` | **grow the S-box from the field**: inverse + affine, no lookup table |
| 3 | `sub_bytes` | apply the S-box to the whole state (confusion) |
| 4 | `shift_rows` | the cross-column permutation |
| 5 | `mix_columns` | your Module 8 mixer, on real AES columns (diffusion) |
| 6 | `add_round_key` | XOR the key in — the only place the secret enters |
| 7 | `key_expansion` | stretch 16 key bytes into 11 round keys |
| 8 | `encrypt_block` | assemble the 10 rounds |
| 9 | `decrypt_block` | run them backwards |

Read the **state layout** note at the top of `provided.py` once before you
start — the `state[r + 4*c]` convention prevents almost every AES bug.

## Build it green, one function at a time

```bash
cd course/modules/09-building-aes
python -m pytest test_module09.py -v
```

The tests are deliberately granular. Turn them green top to bottom: `gf_inverse`
→ the S-box → each transform (checked against FIPS-197's own worked examples) →
the key schedule → and finally **`test_nist_vector`**, the known-answer test:

```
plaintext : 00112233445566778899aabbccddeeff
your AES   : 69c4e0d86a7b0430d8cdb78070b4c55a
NIST says  : 69c4e0d86a7b0430d8cdb78070b4c55a
```

When that line matches, run the spectacle:

```bash
python theater.py
```

## The reveal — the S-box was never magic

Every other course hands you the AES S-box as a 256-entry table to memorize.
You didn't memorize it. You **grew** it: `sub_byte(b)` is the multiplicative
inverse of `b` in the field you built in Module 8, followed by a fixed affine
scramble. The inverse is what makes it maximally nonlinear (the *confusion* you
have needed since Module 4 broke your linear cipher); the affine step erases the
tidy algebraic structure the inverse leaves behind, so no attacker can exploit
it.

So look at what AES actually is, now that you've built every part:

- **AddRoundKey** = XOR = the field's **addition** (Module 1).
- **SubBytes** = field **inverse** + affine (Modules 8 → 9).
- **MixColumns** = field **multiplication** by a matrix (Module 8).
- **ShiftRows** = a permutation, so the columns actually reach each other.

Add, multiply, shuffle. **AES is arithmetic in a finite field**, and you have
now written every operation of that arithmetic yourself. The thing that guards
the planet's secrets is something you can hold in one hand.

## Debrief & cliffhanger

Fill in `learnings.md`. Then: you have a cipher the NIST vectors bless and Eve
has never once cracked. In **Module 10** she gets to try. You will throw her
*entire* arsenal — every attack you hand-built across the whole course — at the
machine you just finished. And then you will point it at the blob she handed you
in Module 0.
