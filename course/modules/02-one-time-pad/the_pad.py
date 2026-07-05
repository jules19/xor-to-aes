"""
================================================================================
 MODULE 2 -- THE ONE-TIME PAD         your file. perfect secrecy, and its price.
================================================================================

Read README.md first. In Module 1 you built a cipher that looks like noise. Here
you PROVE it is perfect -- not "hard to break," but mathematically impossible to
break -- and then you discover the catch that makes it almost useless. This is
Eve's first silence, and it is hollow.

Three TODOs. `xor_bytes` is provided (your Module 1 chip).
"""
from provided import xor_bytes, random_key  # noqa: F401


# =============================================================================
# TODO 1 -- key_for: the proof of perfect secrecy, in one line.
# =============================================================================
# Here is the mind-bending fact. Given an intercepted one-time-pad ciphertext,
# and ANY message you'd like it to say (same length), there is a key that makes
# it decrypt to exactly that. Find it:
#
#     if   ciphertext = plaintext XOR key
#     then the key that decrypts `ciphertext` to `target` is:  ciphertext XOR target
#
# Return that key. (Verify: xor_bytes(ciphertext, key_for(ciphertext, target))
# should give back `target`.)

def key_for(ciphertext: bytes, target: bytes) -> bytes:
    raise NotImplementedError("TODO 1: the key that makes ciphertext say `target`")


# =============================================================================
# TODO 2 -- forge_any_message: why Eve is helpless.
# =============================================================================
# Now weaponise TODO 1. Given one ciphertext and a list of candidate plaintexts,
# produce a valid key for EACH one, proving the same ciphertext could be any of
# them. Return a list of (candidate, key) pairs where every key decrypts the
# ciphertext to its candidate.
#
# When Eve holds the ciphertext, every candidate is equally consistent with it.
# She cannot prefer one over another -- so she learns NOTHING. That is what
# "perfect secrecy" actually means, and you can now demonstrate it on demand.

def forge_any_message(ciphertext: bytes, candidates: list) -> list:
    raise NotImplementedError("TODO 2: a key for every candidate plaintext")


# =============================================================================
# TODO 3 -- must_preshare: the catch that ruins everything.
# =============================================================================
# The pad is unbreakable because the key is random and as long as the message,
# and NEVER reused. So to send someone a list of messages, you must have already
# securely shared at least as many random key bytes as their total length --
# BEFORE you could send anything. Return that number:
#
#     the total number of key bytes you must pre-share = sum of the message lengths
#
# Sit with the absurdity: to send N bytes of secret, you must first somehow
# secretly share N bytes of secret. If you had a secure channel for the key, you
# could have just sent the message on it. The perfect cipher solved nothing.

def must_preshare(messages: list) -> int:
    raise NotImplementedError("TODO 3: total key bytes needed in advance")
