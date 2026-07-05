"""The examiner for Module 9 --- and here the examiner is the U.S. government.

Run:  python -m pytest test_module09.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module09.py

Tests are granular ON PURPOSE: build the functions top to bottom and turn them
green one at a time. The load-bearing gate is `test_nist_vector` --- the
published FIPS-197 known-answer test. It does not care about your feelings, your
partial credit, or your clever shortcuts. That is exactly why it's trustworthy.
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_cipher as m


# --- TODO 1-2: the S-box, DERIVED from the field (not a table). -------------
def test_gf_inverse_is_inverse():
    from provided import gf_mul
    assert m.gf_inverse(0) == 0
    for a in range(1, 256):
        assert gf_mul(a, m.gf_inverse(a)) == 1


def test_sbox_derived_from_field():
    assert [m.sub_byte(b) for b in range(4)] == [0x63, 0x7c, 0x77, 0x7b]
    # It must be a bijection -- a real substitution, no collisions.
    assert len({m.sub_byte(b) for b in range(256)}) == 256


# --- TODO 3-5: the round transforms, against FIPS-197 worked examples. -------
def test_shift_rows_roundtrips():
    st = list(range(16))
    assert m.shift_rows(m.shift_rows(st), inverse=True) == st


def test_mix_columns_fips_vector():
    # FIPS-197 sec 4.3 worked example: column db 13 53 45 -> 8e 4d a1 bc.
    st = [0xdb, 0x13, 0x53, 0x45] + [0] * 12
    assert m.mix_columns(st)[:4] == [0x8e, 0x4d, 0xa1, 0xbc]
    assert m.mix_columns(m.mix_columns(st), inverse=True) == st


def test_add_round_key_is_xor():
    assert m.add_round_key([0xff, 0x00, 0xaa], [0x0f, 0xff, 0xaa]) == [0xf0, 0xff, 0x00]


# --- TODO 7: the key schedule, against the FIPS-197 A.1 expansion. -----------
def test_key_expansion_fips_a1():
    rk = m.key_expansion(bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c"))
    assert len(rk) == 11 and all(len(r) == 16 for r in rk)
    # Round key 0 is the cipher key itself.
    assert bytes(rk[0]).hex() == "2b7e151628aed2a6abf7158809cf4f3c"
    # Last round key from the published expansion (w40..w43).
    assert bytes(rk[10]).hex() == "d014f9a8c9ee2589e13f0cc8b6630ca6"


# --- TODO 8-9: THE SUMMIT. The FIPS-197 known-answer test. -------------------
def test_nist_vector():
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    ct = m.encrypt_block(pt, key)
    assert ct.hex() == "69c4e0d86a7b0430d8cdb78070b4c55a"   # FIPS-197 C.1


def test_decrypt_roundtrips():
    key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    for pt in (b"attack at dawn!!", bytes(range(16)), b"\x00" * 16):
        assert m.decrypt_block(m.encrypt_block(pt, key), key) == pt
