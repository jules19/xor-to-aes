"""The examiner. Every load-bearing claim the course makes, machine-checked.

These are the pytest gates a learner's own code must pass at each wall. They
double as the design's proof: if any assertion here fails, the corresponding
lesson is false and must be rewritten (the course's first law:
'run every demo before you write its lesson').
"""
import math
import pytest

import random

from xor2aes.ciphers import field, aes, toy
from xor2aes.ciphers.toy import (MiniSPN, mix_permute, mix_bitperm,
                                  mix_xor_neighbor, mix_field, _nibbles, _pack)
from xor2aes.eve import attacks
from xor2aes import secret


# --- The summit is real: AES from the field passes NIST. --------------------
def test_sbox_is_derived_not_a_table():
    # First four S-box bytes, generated from gf_inverse + the affine map.
    assert field.build_sbox()[:4] == [0x63, 0x7c, 0x77, 0x7b]


def test_gf_mul_known_vector():
    assert field.gf_mul(0x57, 0x83) == 0xc1


def test_aes_fips197_vector():
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    ct = aes.encrypt_block(pt, key)
    assert ct.hex() == "69c4e0d86a7b0430d8cdb78070b4c55a"
    assert aes.decrypt_block(ct, key) == pt


def test_mixcolumns_reversible():
    col = [0xdb, 0x13, 0x53, 0x45]
    assert field.inv_mix_column(field.mix_column(col)) == col


# --- Module 3: pad reuse is fatal (crib-drag reveals English). --------------
def test_crib_drag_reveals_plaintext():
    p1 = b"the meeting is at noon by the old bridge tomorrow"
    p2 = b"bring the documents and tell no one we ever spoke"
    key = bytes([37, 201, 88, 14, 255, 3, 120, 66] * 8)[:len(p1)]
    c1, c2 = toy.xor_stream(p1, key), toy.xor_stream(p2, key)
    hits = attacks.crib_drag(c1, c2, b" the ")
    revealed = b" ".join(rev for _, rev in hits)
    # Real English fragments bleed through from the other message.
    assert b"eetin" in revealed or b"ell n" in revealed


# --- Module 8: the finite-field ladder. -------------------------------------
def test_xor_neighbor_mixer_collides():
    seen = {}
    for x in range(1 << 16):
        y = mix_xor_neighbor(x)
        if y in seen:
            return  # found a collision -> not invertible, as the lesson claims
        seen[y] = x
    pytest.fail("expected the naive XOR-neighbor mixer to collide")


def _branch_number(mix):
    def wt(x):
        return sum((x >> (4 * i)) & 0xF != 0 for i in range(4))
    return min(wt(d) + wt(mix(d)) for d in range(1, 1 << 16))


def test_field_mixer_is_bijection_and_mds():
    outs = {mix_field(x) for x in range(1 << 16)}
    assert len(outs) == 65536                       # invertible
    assert _branch_number(mix_field) == 5           # MDS optimum
    assert _branch_number(mix_permute) == 2         # any permutation caps at 2


def _avalanche(fn, trials=800):
    random.seed(7)
    tot = bits = 0
    for _ in range(trials):
        x = random.randrange(1 << 16)
        for b in range(16):
            tot += bin(fn(x) ^ fn(x ^ (1 << b))).count("1")
            bits += 16
    return tot / bits


def test_metric_betrayal_good_avalanche_still_broken():
    # The house rule, verified: the bit-permutation cipher has near-ideal
    # avalanche yet a differential Eve can still exploit. Good avalanche is not
    # security -- adversary success is.
    spn = MiniSPN(0xB3A7, rounds=4, mix=mix_bitperm)
    assert _avalanche(spn.encrypt16) > 0.45         # ~ideal: half the bits flip
    _, p = attacks.best_differential(
        spn.encrypt16, 16, [1 << i for i in range(16)] + [0x1001, 0x0011])
    assert p > 2 ** -14                             # yet Eve still grips it


def test_field_defeats_differential():
    # THE load-bearing security claim: Eve's differential succeeds against the
    # permutation cipher and fails (collapses) against the field cipher.
    sample = [1 << i for i in range(16)] + [0x0020, 0x00b0]
    perm = MiniSPN(0xB3A7, rounds=4, mix=mix_permute)
    fld = MiniSPN(0xB3A7, rounds=4, mix=mix_field)
    _, pp = attacks.best_differential(perm.encrypt16, 16, sample)
    _, pf = attacks.best_differential(fld.encrypt16, 16, sample)
    assert pp > 2 ** -3          # Eve grips the permutation cipher hard
    assert pf < pp / 16          # the field collapses her differential


# --- The Module 0 <-> Module 10 loop actually closes. -----------------------
def test_the_blob_speaks_back():
    blob = secret.locked_blob()
    out = secret.unlock(blob)
    assert b"Eve is silent now" in out
    assert out == secret.MESSAGE
