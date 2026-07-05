"""
================================================================================
 MODULE 4 -- THE LINEAR TRAP        your file. the pad you fake, and how it falls.
================================================================================

Read README.md first. Module 3 left you needing to stretch a SHORT key into a
long, random-looking stream. Your natural tools are the ones you have: XOR and
bit shifts. So you build a keystream generator out of them, and it works --- the
output looks gloriously random. You've faked the pad!

Then Eve notices one property of everything built from XOR, and it undoes you in
a single shot. Three TODOs.
"""
from provided import (KEY_SIZE, FEEDBACK_TAPS, OUTPUT_TAPS,
                      xor_bytes, solve_gf2)  # noqa: F401


# =============================================================================
# TODO 1 -- keystream: stretch a short key into a long random-looking stream.
# =============================================================================
# Build a linear-feedback shift register (LFSR). The 32-bit `key` is the initial
# state. To produce each output bit:
#   1. output bit = XOR of the state bits at the positions in OUTPUT_TAPS
#   2. feedback  = XOR of the state bits at the positions in FEEDBACK_TAPS
#   3. shift the state right by 1 and drop `feedback` into the top (bit 31):
#        state = (state >> 1) | (feedback << (KEY_SIZE - 1))
# Collect `n_bits` output bits and return them as a list of 0/1 ints.
#
# Reading a state bit at position p:  (state >> p) & 1.
# (Notice: seed 0 gives all-zero output. The whole generator is pure XOR.)

def keystream(key: int, n_bits: int) -> list:
    raise NotImplementedError("TODO 1: build the LFSR keystream generator")


# =============================================================================
# TODO 2 -- is_linear: the fatal property, made visible.
# =============================================================================
# Everything built from XOR obeys SUPERPOSITION: feeding in (a XOR b) gives the
# same output as (output for a) XOR (output for b). Check it: for several random
# key pairs a, b, is
#       keystream(a ^ b, n)  ==  [x ^ y for x, y in zip(keystream(a,n), keystream(b,n))] ?
# Return True if it holds every time. (It will. That "True" is the crack.)

def is_linear(n_bits: int = 64, trials: int = 20) -> bool:
    raise NotImplementedError("TODO 2: test superposition of keystream")


# =============================================================================
# TODO 3 -- recover_key: solve the cipher like a homework problem.
# =============================================================================
# Because the generator is linear, each output bit is a fixed XOR of key bits:
#     output_bit_i  =  (row_i) . key      over GF(2)
# and Eve can learn each row_i by PROBING: run keystream on the basis keys
# e_j = (1 << j). By superposition, keystream(key)[i] = XOR over j of
# key_j * keystream(e_j)[i]. So:
#
#   * build the matrix: row for output i has bit j set iff keystream(1<<j)[i] == 1
#   * `observed` is the list of real keystream bits Eve recovered (from known
#     plaintext: keystream bit = plaintext bit XOR ciphertext bit)
#   * call solve_gf2(rows, observed, KEY_SIZE) to get the key back
#
# From about KEY_SIZE known keystream bits -- a few bytes of guessed plaintext --
# Eve recovers the ENTIRE key, and can now generate the whole stream. Total break.

def recover_key(observed: list) -> int:
    raise NotImplementedError("TODO 3: probe the generator and solve for the key")
