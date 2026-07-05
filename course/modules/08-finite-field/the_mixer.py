"""
================================================================================
 MODULE 8 -- THE MIXER            your file. fill in the four TODOs.
================================================================================

Read README.md first. Then run the theater and watch your cipher fail:

    python theater.py

It will fail because the functions below aren't written yet. Your job is to
write them, in order. Each one is a wall; the next isn't possible until you've
hit the one before it. When `python -m pytest test_module08.py` goes green,
you have built the thing this whole course has been walking toward.

You may import anything you earned in earlier modules from `provided`:
"""
from provided import nibbles, pack, MDS4, GF4_MOD, AES_MODULUS  # noqa: F401


# =============================================================================
# TODO 1 -- gf_mul: multiplication in a finite field.
# =============================================================================
# This is the one genuinely new computation in the entire course, and the
# crown of Module 8. It is grade-school long multiplication, done in binary,
# with ONE twist: whenever the running answer grows past the field's width, you
# fold it back down by XOR-ing the modulus. That fold is the whole trick.
#
# `a` and `b` are field elements (a nibble for the toy field, a byte for AES).
# `mod` is the irreducible polynomial: GF4_MOD (0x13) for nibbles, AES_MODULUS
# (0x11B) for bytes. Because `mod` is a parameter, the SAME function multiplies
# in the toy field AND in AES's field -- a field is a field.
#
# Algorithm (shift-and-add, a.k.a. "Russian peasant"):
#   result = 0
#   repeat once per bit of b:
#       if the low bit of b is set:  result ^= a      (XOR *is* field addition)
#       b >>= 1
#       a <<= 1                                        (a <- a * x)
#       if a has overflowed the field width:  a ^= mod (fold back in)
#   return result
#
# The field width in bits is mod.bit_length() - 1  (4 for 0x13, 8 for 0x11B).
#
# Sanity checks you are aiming for:
#   gf_mul(0x57, 0x83, AES_MODULUS) == 0xC1     (the classic AES vector)
#   gf_mul(x, 1, mod) == x   for every x        (1 is the identity)

def gf_mul(a: int, b: int, mod: int) -> int:
    raise NotImplementedError("TODO 1: build finite-field multiplication")


# =============================================================================
# TODO 2 -- mix_xor_neighbor: your first, doomed attempt at real mixing.
# =============================================================================
# In Module 8 you discover a permutation only MOVES a difference (run the
# theater's Beat 1). So you try to make each output nibble actually COMBINE
# two inputs. The obvious way: XOR each nibble with its neighbour.
#
#   given the four nibbles [n0, n1, n2, n3], return the packed 16-bit state
#   [ n0^n1, n1^n2, n2^n3, n3^n0 ]
#
# It will mix beautifully. Then Beat 2 will show you it has no inverse -- two
# different inputs collide -- so a cipher built on it can encrypt but never
# decrypt. That failure is the point. Build it anyway; feel the wall.

def mix_xor_neighbor(state: int) -> int:
    raise NotImplementedError("TODO 2: build the naive XOR-neighbour mixer")


# =============================================================================
# TODO 3 -- mix_field: mixing by MULTIPLICATION, which CAN be undone.
# =============================================================================
# The resolution. Instead of XOR-ing neighbours, treat the four nibbles as a
# vector and multiply it by the fixed matrix MDS4 over the field -- every
# output nibble becomes a field-weighted combination of ALL FOUR inputs:
#
#   out[r] = gf_mul(MDS4[r][0], n0, GF4_MOD)
#          ^ gf_mul(MDS4[r][1], n1, GF4_MOD)
#          ^ gf_mul(MDS4[r][2], n2, GF4_MOD)
#          ^ gf_mul(MDS4[r][3], n3, GF4_MOD)
#
# Return the packed 16-bit state. Because every nonzero field element is
# invertible, this whole layer is invertible -- diffusion you can undo. That is
# what a permutation could never give you, and what finally blunts Eve.

def mix_field(state: int) -> int:
    raise NotImplementedError("TODO 3: build the field mixer")


# =============================================================================
# TODO 4 -- inv_mix_field: prove it undoes.
# =============================================================================
# The inverse mixing layer uses the INVERSE matrix over the same field. You can
# either (a) hardcode the inverse of MDS4 -- provided below as INV_MDS4 -- and
# multiply by it exactly as in TODO 3, or (b), for extra credit, compute the
# inverse yourself. Return the packed 16-bit state.
#
# The test that matters: inv_mix_field(mix_field(x)) == x for all x.

INV_MDS4 = [[0xD, 0x9, 0xE, 0xB],
            [0xB, 0xD, 0x9, 0xE],
            [0xE, 0xB, 0xD, 0x9],
            [0x9, 0xE, 0xB, 0xD]]


def inv_mix_field(state: int) -> int:
    raise NotImplementedError("TODO 4: build the inverse field mixer")
