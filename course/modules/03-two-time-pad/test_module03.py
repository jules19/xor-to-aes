"""The examiner for Module 3.

Run:  python -m pytest test_module03.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module03.py
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_attack as m

from provided import xor_bytes, intercepted_pair, _MSG1, _MSG2


def test_combine_cancels_the_key():
    c1, c2 = intercepted_pair()
    # c1 XOR c2 must equal p1 XOR p2 -- the key is gone, no key was used.
    assert m.combine(c1, c2) == xor_bytes(_MSG1[:len(c2)], _MSG2[:len(c2)])


def test_english_score_prefers_english():
    assert m.english_score(b"the meeting is at noon") > m.english_score(b"\x00\x91\xa2\xffz\x03")


def test_crib_drag_recovers_real_plaintext():
    # Dragging a common word must reveal a genuine fragment of the OTHER message.
    c1, c2 = intercepted_pair()
    hits = m.crib_drag(c1, c2, b" the ")
    revealed = b" ".join(rev for _, rev in hits)
    # These fragments are real substrings of the two plaintexts (key never known).
    assert (b"eetin" in revealed or b"ell no" in revealed
            or b" documen" in revealed or b"ridge" in revealed)


def test_the_pad_is_the_only_flaw():
    # Proof the disaster is caused by REUSE, not by XOR. With the SAME pad, the
    # drag leaks a real fragment of a plaintext; with DIFFERENT pads it doesn't.
    from provided import random_key
    p1 = b"the meeting is at noon by the old bridge"
    p2 = b"bring the documents and tell no one now!"

    def leaks_real_text(c1, c2):
        for _, rev in m.crib_drag(c1, c2, b" the "):
            if len(rev) >= 4 and (rev in p1 or rev in p2):
                return True
        return False

    same_pad = random_key(len(p1))
    assert leaks_real_text(xor_bytes(p1, same_pad), xor_bytes(p2, same_pad))
    assert not leaks_real_text(xor_bytes(p1, random_key(len(p1))),
                               xor_bytes(p2, random_key(len(p2))))
