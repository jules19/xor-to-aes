"""The examiner for Module 1.

Run:  python -m pytest test_module01.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module01.py
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_xor_cipher as m

import provided as P


def test_xor_is_its_own_inverse():
    msg, key = b"the crown jewels are in the east tower", b"KEY!"
    assert m.xor_bytes(m.xor_bytes(msg, key), key) == msg      # encrypt == decrypt


def test_frequency_analysis_breaks_single_byte_xor():
    # Your first hand-built weapon must recover the key AND the plaintext.
    msg = b"the enemy fleet sails at first light tomorrow morning"
    ct = m.xor_bytes(msg, bytes([0x5B]))
    key, recovered = m.frequency_analysis(ct)
    assert recovered == msg
    assert key == 0x5B


def test_one_time_pad_is_correct_and_uses_a_full_length_key():
    msg = b"we attack at dawn from the western ridge"
    ct, key = m.one_time_pad_encrypt(msg)
    assert len(key) == len(msg)                    # a fresh pad, not a repeat
    assert m.xor_bytes(ct, key) == msg             # it decrypts


def test_one_time_pad_defeats_your_own_attack():
    # THE point of the module: frequency analysis breaks single-byte XOR but is
    # helpless against a full-length random pad. The ciphertext looks like noise.
    msg = b"the quick brown fox jumps over the lazy dog " * 4
    ct, _ = m.one_time_pad_encrypt(msg)
    _, recovered = m.frequency_analysis(ct)
    assert recovered != msg                        # your weapon finds nothing
    # And statistically the ciphertext is far flatter than the English plaintext.
    assert P.looks_like_noise(ct) < P.looks_like_noise(msg) / 5


def test_one_time_pad_keys_are_fresh_each_time():
    _, k1 = m.one_time_pad_encrypt(b"same message twice!!")
    _, k2 = m.one_time_pad_encrypt(b"same message twice!!")
    assert k1 != k2                                 # never reuse a pad (Module 3...)
