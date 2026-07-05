"""The examiner for Module 0.

Run:  python -m pytest test_module00.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module00.py

There is no security to prove here -- the point of this module is that there
ISN'T any. The tests check your cipher works, and that it falls instantly.
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_first_cipher as m

import provided as P


def test_caesar_round_trips():
    msg = b"meet me at dawn, tell no one"
    for shift in (1, 7, 13, 200):
        assert m.caesar_decrypt(m.caesar_encrypt(msg, shift), shift) == msg


def test_break_caesar_contains_the_plaintext():
    # Trying all shifts must surface the real message somewhere in the list.
    msg = b"the treasure is buried under the old oak"
    ct = m.caesar_encrypt(msg, 19)
    candidates = m.break_caesar(ct)
    assert len(candidates) == 256
    assert any(pt == msg for _, pt in candidates)


def test_eve_reads_your_caesar_instantly():
    # The wall of Module 0: you cannot make anything Eve can't read.
    msg = b"attack the north gate at midnight"
    ct = m.caesar_encrypt(msg, 7)
    assert P.eve_frequency_analysis(ct) == msg


def _english_ratio(b: bytes) -> float:
    return sum(65 <= c <= 90 or 97 <= c <= 122 or c == 32 for c in b) / len(b)


def test_the_blob_is_not_yet_readable():
    # You are handed LOCKED but have no cipher that opens it. Frequency analysis
    # -- the only weapon in the room -- produces garbage, not English. (Real
    # English scores ~1.0 here; the blob scores far below.)
    guess = P.eve_frequency_analysis(P.LOCKED)
    assert _english_ratio(guess) < 0.6      # the blob keeps its secret
