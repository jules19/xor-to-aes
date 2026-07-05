"""The examiner for Module 8.

Run:  python -m pytest test_module08.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module08.py   (grades solution.py)

The load-bearing gate is `test_field_defeats_differential`: your cipher passes
not because a number on a dashboard looks good, but because Eve's actual attack
fails against it. Eve is the examiner. Everything else is a diagnostic.
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

# Grade the student's file by default; the repo's CI grades the solution.
if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_mixer as m

import provided as P


# --- TODO 1: gf_mul is real field multiplication. ---------------------------
def test_gf_mul_aes_vector():
    assert m.gf_mul(0x57, 0x83, P.AES_MODULUS) == 0xC1     # the classic


def test_gf_mul_identity_and_zero():
    for x in range(256):
        assert m.gf_mul(x, 1, P.AES_MODULUS) == x          # 1 is the identity
        assert m.gf_mul(x, 0, P.AES_MODULUS) == 0


def test_gf_mul_every_nonzero_byte_is_invertible():
    # The property that MAKES it a field: every nonzero element has an inverse.
    # (This is exactly what guarantees mixing can always be undone.)
    for a in range(1, 256):
        assert any(m.gf_mul(a, b, P.AES_MODULUS) == 1 for b in range(1, 256)), a


def test_gf_mul_is_field_agnostic():
    # Same function, toy field: 1 is still the identity in GF(2^4).
    for x in range(16):
        assert m.gf_mul(x, 1, P.GF4_MOD) == x


# --- TODO 2: the naive mixer combines, but cannot be undone (the wall). ------
def test_xor_neighbor_actually_mixes():
    # A one-nibble difference must reach more than one output nibble.
    d = m.mix_xor_neighbor(0x1000) ^ m.mix_xor_neighbor(0x0000)
    active = sum((d >> (4 * i)) & 0xF != 0 for i in range(4))
    assert active >= 2, "the naive mixer should spread the difference"


def test_xor_neighbor_is_not_invertible():
    assert P.find_collision(m.mix_xor_neighbor) is not None, \
        "the naive mixer must collide -- that is the wall this beat teaches"


# --- TODO 3 & 4: the field mixer combines AND undoes. ------------------------
def test_field_mixer_is_a_bijection():
    assert P.find_collision(m.mix_field) is None            # invertible


def test_field_mixer_round_trips():
    for x in range(0, 1 << 16, 7):                          # sample the space
        assert m.inv_mix_field(m.mix_field(x)) == x


def test_field_mixer_is_mds():
    # branch number 5: one active nibble in forces all four out. A guarantee no
    # permutation (branch number 2) can make. A supporting DIAGNOSTIC, not the
    # security gate -- see the next test for that.
    assert P.branch_number(m.mix_field) == 5
    assert P.branch_number(P.mix_permute) == 2


# --- The security claim: Eve, the examiner, decides. ------------------------
def test_metric_betrayal_avalanche_is_not_security():
    # Your MyCipher (bit-permutation diffusion) has near-ideal avalanche...
    spn = P.MiniSPN(0xB3A7, mix=P.mix_bitperm)
    assert P.avalanche(spn.encrypt16) > 0.45
    # ...and Eve's differential still grips it. Good avalanche is not security.
    _, p = P.best_differential(spn.encrypt16)
    assert p > 2 ** -14


def test_field_defeats_differential():
    # THE gate. Same cipher, same key -- only the mixing layer changes. Eve's
    # differential succeeds against the permutation and fails against the field.
    perm = P.MiniSPN(0xB3A7, mix=P.mix_permute)
    field = P.MiniSPN(0xB3A7, mix=m.mix_field)
    _, p_perm = P.best_differential(perm.encrypt16)
    _, p_field = P.best_differential(field.encrypt16)
    assert p_perm > 2 ** -3           # she owns the permutation cipher
    assert p_field < p_perm / 16      # the field collapses her differential
