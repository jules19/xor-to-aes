"""
================================================================================
 MODULE 10 -- EVE'S SILENCE       your file. the boss fight.
================================================================================

Read README.md first. There is no new cryptography to invent here -- you built
it all. This module is where you assemble Eve's entire arsenal, point it at the
cipher you finished in Module 9, and watch every attack you ever wrote slide
off. Then you point your AES at the blob she handed you in Module 0.

Three TODOs. Import everything you earned from `provided`.
"""
from provided import ARSENAL, decrypt_block, unpad  # noqa: F401


# =============================================================================
# TODO 1 -- weakest_break: the grade ladder.
# =============================================================================
# A cipher's grade is the WEAKEST rung of Eve's arsenal that still breaks it.
# `arsenal` is a list of (rung, name, attack_fn), already sorted weakest-first.
# Each attack_fn(target) returns (broke: bool, evidence: str).
#
# Run them in order. Return the FIRST one that breaks the target, as a tuple
#   (rung, name, evidence)
# or return None if NONE of them break it -- that None is Eve's silence.

def weakest_break(target, arsenal=ARSENAL):
    raise NotImplementedError("TODO 1: return the weakest breaking attack, or None")


# =============================================================================
# TODO 2 -- eve_is_silent: did the cipher survive the whole arsenal?
# =============================================================================
# True iff no attack in the arsenal breaks `target`. This is the single
# question the entire course has been walking toward.

def eve_is_silent(target) -> bool:
    raise NotImplementedError("TODO 2: True iff weakest_break finds nothing")


# =============================================================================
# TODO 3 -- read_the_blob: point your AES at the Module 0 ciphertext.
# =============================================================================
# The blob is AES-CBC ciphertext: a chain of 16-byte blocks. In CBC, each
# plaintext block is the decrypted cipher block XORed with the PREVIOUS cipher
# block (and the very first uses `iv`):
#
#     for each 16-byte block C[i] (i = 0, 1, 2, ...):
#         P[i] = decrypt_block(C[i], key)  XOR  (iv if i == 0 else C[i-1])
#
# Concatenate the P[i], then strip the padding with the provided unpad().
# (Why chain at all, instead of decrypting each block independently? Hold that
#  question -- it is exactly what Module 11 opens with.)

def read_the_blob(blob: bytes, key: bytes, iv: bytes) -> bytes:
    raise NotImplementedError("TODO 3: CBC-decrypt the blob with your AES")
