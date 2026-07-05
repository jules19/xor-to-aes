"""
================================================================================
 MODULE 9 -- BUILDING AES         your file. this is the summit.
================================================================================

Read README.md first. This module has more TODOs than any other, because this
is where you assemble everything into the real thing: AES-128, validated against
the U.S. government's own published test vectors.

Build the functions top to bottom -- each is tested on its own, so you can turn
them green one at a time before the whole cipher runs. When
`python -m pytest test_module09.py` is green, you have built AES by hand.

From Module 8 you earned `gf_mul` -- import it and use it freely.
"""
from provided import (gf_mul, AES_MODULUS, RCON,
                      state_from_bytes, bytes_from_state)  # noqa: F401


# =============================================================================
# TODO 1 -- gf_inverse: the multiplicative inverse in the field.
# =============================================================================
# You built gf_mul in Module 8. The inverse is the byte y such that
# gf_mul(a, y) == 1. The nonzero bytes form a cyclic group of 255 elements, so
# a^255 == 1 for every nonzero a, which means:
#
#       gf_inverse(a) = a^254         (and gf_inverse(0) = 0 by convention)
#
# Compute a^254 by multiplying a by itself 254 times with gf_mul (simple), or
# faster by square-and-multiply. This is the seed of the S-box.

def gf_inverse(a: int) -> int:
    raise NotImplementedError("TODO 1: multiplicative inverse via gf_mul")


# =============================================================================
# TODO 2 -- sub_byte: build one S-box entry FROM THE FIELD (no lookup table!).
# =============================================================================
# The famous AES S-box is not a magic table someone handed down. It is two
# steps: take the multiplicative inverse (maximally nonlinear -- this is the
# 'confusion' you needed since Module 4), then apply a fixed affine scramble
# (which destroys the leftover algebraic structure the inverse leaves behind).
#
#   inv = gf_inverse(b)
#   s   = inv ^ rotl(inv,1) ^ rotl(inv,2) ^ rotl(inv,3) ^ rotl(inv,4) ^ 0x63
#
# where rotl(x, n) rotates the 8 bits of x left by n:  ((x << n) | (x >> (8-n))) & 0xFF
#
# You are aiming for: sub_byte(0x00) == 0x63,  sub_byte(0x01) == 0x7c.

def sub_byte(b: int) -> int:
    raise NotImplementedError("TODO 2: S-box entry = field inverse + affine map")


# Once sub_byte works, these tables build themselves --- provided, no work:
try:
    SBOX = [sub_byte(b) for b in range(256)]
    INV_SBOX = [SBOX.index(i) for i in range(256)]
except NotImplementedError:
    SBOX = INV_SBOX = None


# =============================================================================
# TODO 3 -- sub_bytes: apply the S-box to all 16 bytes of the state.
# =============================================================================
# Forward uses SBOX; inverse uses INV_SBOX. The state is a flat list of 16 ints.

def sub_bytes(state: list, inverse: bool = False) -> list:
    raise NotImplementedError("TODO 3: substitute every byte through the S-box")


# =============================================================================
# TODO 4 -- shift_rows: cyclically shift row r left by r (right by r to invert).
# =============================================================================
# Remember the layout: state[r + 4*c] is row r, column c. Row 0 doesn't move;
# row 1 shifts left by 1; row 2 by 2; row 3 by 3. Forward:
#
#       new[r + 4*c] = state[r + 4*((c + r) % 4)]
#
# For the inverse, shift the other way: ((c - r) % 4).

def shift_rows(state: list, inverse: bool = False) -> list:
    raise NotImplementedError("TODO 4: shift the rows")


# =============================================================================
# TODO 5 -- mix_columns: your Module 8 field mixer, on real AES columns.
# =============================================================================
# For each of the 4 columns (bytes state[0+4c..3+4c]), replace it with the
# matrix product over gf_mul. Forward matrix rows / inverse matrix rows:
#
#   FORWARD                         INVERSE
#   [2 3 1 1]                       [14 11 13  9]
#   [1 2 3 1]                       [ 9 14 11 13]
#   [1 1 2 3]                       [13  9 14 11]
#   [3 1 1 2]                       [11 13  9 14]
#
# e.g. forward out[0] = gf_mul(2,a0) ^ gf_mul(3,a1) ^ a2 ^ a3, and so on.
# This is exactly what you did in Module 8 -- same recipe, AES's field.

def mix_columns(state: list, inverse: bool = False) -> list:
    raise NotImplementedError("TODO 5: mix each column over the field")


# =============================================================================
# TODO 6 -- add_round_key: XOR the round key into the state.
# =============================================================================
# The only place the secret enters. XOR is the field's addition -- Module 1,
# all the way back. `round_key` is a 16-byte list in the same layout as state.

def add_round_key(state: list, round_key: list) -> list:
    raise NotImplementedError("TODO 6: XOR in the round key")


# =============================================================================
# TODO 7 -- key_expansion: stretch the 16-byte key into 11 round keys.
# =============================================================================
# AES-128 turns 16 key bytes into 11 * 16 = 176 bytes, as 44 four-byte "words".
#   words[0..3] = the key, split into 4 words (word i = key[4i:4i+4]).
#   for i in 4..43:
#       temp = words[i-1]
#       if i % 4 == 0:
#           temp = rotate temp left by one byte        (RotWord)
#           temp = [sub_byte(b) for b in temp]         (SubWord)
#           temp[0] ^= RCON[i//4]                      (round constant)
#       words[i] = [words[i-4][j] ^ temp[j] for j in 0..3]
#
# Return 11 round keys, each a 16-byte list laid out column-major: round r's
# key is words[4r], words[4r+1], words[4r+2], words[4r+3] concatenated (word c
# becomes column c). So round_key[r_bytes] = word0 + word1 + word2 + word3.

def key_expansion(key: bytes) -> list:
    raise NotImplementedError("TODO 7: expand the key into 11 round keys")


# =============================================================================
# TODO 8 -- encrypt_block: assemble the 10-round cipher.
# =============================================================================
#   state = the 16 plaintext bytes
#   add_round_key(state, round_keys[0])
#   for r in 1..9:  sub_bytes -> shift_rows -> mix_columns -> add_round_key(r)
#   final round 10: sub_bytes -> shift_rows -> add_round_key(10)   (NO mix)
#   return the 16 state bytes

def encrypt_block(plaintext: bytes, key: bytes) -> bytes:
    raise NotImplementedError("TODO 8: run the 10 rounds")


# =============================================================================
# TODO 9 -- decrypt_block: run it backwards.
# =============================================================================
#   state = the 16 ciphertext bytes
#   add_round_key(state, round_keys[10])
#   for r in 9..1: inv_shift_rows -> inv_sub_bytes -> add_round_key(r) -> inv_mix_columns
#   final: inv_shift_rows -> inv_sub_bytes -> add_round_key(0)
#   (use the inverse=True flags you built above)

def decrypt_block(ciphertext: bytes, key: bytes) -> bytes:
    raise NotImplementedError("TODO 9: invert the 10 rounds")
