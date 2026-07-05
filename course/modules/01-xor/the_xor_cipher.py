"""
================================================================================
 MODULE 1 -- THE UNBREAKABLE IDEA        your file. XOR, and your first weapon.
================================================================================

Read README.md first. In Module 0 Eve beat you with a weapon you didn't have.
Here you build that weapon yourself -- and you discover the single most powerful
idea in cryptography, hiding inside an operation you already know: XOR.

Three TODOs.
"""
from provided import random_key, looks_like_noise  # noqa: F401


# =============================================================================
# TODO 1 -- xor_bytes: the XOR cipher.
# =============================================================================
# XOR each byte of `data` with a byte of `key`, repeating the key as needed:
#     output[i] = data[i]  XOR  key[i % len(key)]
#
# Notice something the moment you write it: XOR is its own inverse. Encrypting
# and decrypting are THE SAME FUNCTION -- xor_bytes(xor_bytes(m, k), k) == m.
# (That is your first glimpse of why XOR is special. Hold it.)

def xor_bytes(data: bytes, key: bytes) -> bytes:
    raise NotImplementedError("TODO 1: XOR data against a repeating key")


# =============================================================================
# TODO 2 -- frequency_analysis: your first hand-built attack (repay Module 0).
# =============================================================================
# In Module 0, Eve read your Caesar with frequency analysis you didn't own. Now
# you build it, against single-byte-XOR ciphertext. Try all 256 possible key
# bytes; for each, XOR it against the whole ciphertext and score how English the
# result looks (count spaces and common letters -- e t a o i n s h r d l u...).
# Return the (best_key_byte, recovered_plaintext) for the highest score.
#
# This is the moment Eve's seed weapon becomes YOURS. From here on it lives in
# her permanent toolbox -- because you put it there.

def frequency_analysis(ciphertext: bytes) -> tuple:
    raise NotImplementedError("TODO 2: recover a single-byte XOR key by scoring")


# =============================================================================
# TODO 3 -- one_time_pad_encrypt: the idea that changes everything.
# =============================================================================
# Frequency analysis beat single-byte XOR because one byte of key is reused
# across the whole message -- its fingerprints show. So don't reuse anything:
# make the key EXACTLY AS LONG AS THE MESSAGE, and fully random.
#
#   generate a fresh random key of len(message) bytes   (use random_key)
#   return (ciphertext, key)  where ciphertext = xor_bytes(message, key)
#
# Then in the theater you'll watch looks_like_noise() confirm the impossible:
# the output is statistically indistinguishable from pure noise. Frequency
# analysis -- the weapon you just built -- finds nothing to grip. This is the
# ONE-TIME PAD, and it is provably unbreakable.

def one_time_pad_encrypt(message: bytes) -> tuple:
    raise NotImplementedError("TODO 3: encrypt under a fresh full-length random key")
