"""
================================================================================
 MODULE 0 -- THE LOCK             your file. your first cipher, and your first loss.
================================================================================

Read README.md first. This is the shortest module in the course. Its job is not
to teach you cryptography -- it is to make you WANT it. You will write a cipher
you are a little proud of, watch Eve read it in one line, and be handed a blob
you cannot open. That blob is the whole course's promise.

Three small TODOs.
"""


# =============================================================================
# TODO 1 -- caesar_encrypt: shift every byte forward by `shift` (mod 256).
# =============================================================================
# The oldest cipher in the world. Add the key to every byte:
#     output byte = (input byte + shift) mod 256
# Return the result as bytes.

def caesar_encrypt(text: bytes, shift: int) -> bytes:
    raise NotImplementedError("TODO 1: shift every byte forward")


# =============================================================================
# TODO 2 -- caesar_decrypt: undo it.
# =============================================================================
# If encrypting added `shift`, decrypting subtracts it. This is your first taste
# of a theme that runs all the way to AES: every operation a cipher does, it
# must be able to undo.

def caesar_decrypt(text: bytes, shift: int) -> bytes:
    raise NotImplementedError("TODO 2: shift every byte back")


# =============================================================================
# TODO 3 -- break_caesar: how big is the haystack, really?
# =============================================================================
# You don't know the shift Eve's message used -- but how many shifts are there?
# Try ALL of them and return the full list of candidate decryptions, as
#     [(shift, candidate_plaintext), ...]  for shift in 0..255
#
# When you eyeball the output you'll find exactly one that's readable English
# and 255 that are garbage. That is the whole weakness of Caesar: the space of
# keys is so tiny you can just try them all. (In Module 1 you'll automate the
# "which one is English?" step -- and that automation is a real weapon.)

def break_caesar(ciphertext: bytes) -> list:
    raise NotImplementedError("TODO 3: return every possible shift's decryption")
