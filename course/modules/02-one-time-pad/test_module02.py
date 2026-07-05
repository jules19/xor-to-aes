"""The examiner for Module 2.

Run:  python -m pytest test_module02.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module02.py
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_pad as m

from provided import xor_bytes, random_key


def test_key_for_makes_the_ciphertext_say_anything():
    ct = xor_bytes(b"attack at dawn!!", random_key(16))
    target = b"we surrender now"
    assert len(target) == 16
    assert xor_bytes(ct, m.key_for(ct, target)) == target


def test_forge_any_message_is_perfect_secrecy():
    ct = xor_bytes(b"the gold is hidden here", random_key(23))
    candidates = [b"the gold is hidden here",
                  b"there is no gold at all",
                  b"meet me at the docks!!!"]
    forged = m.forge_any_message(ct, candidates)
    # Every candidate is consistent with the SAME ciphertext...
    for cand, key in forged:
        assert xor_bytes(ct, key) == cand
    # ...via a DIFFERENT key. Eve cannot tell which is the truth.
    keys = [key for _, key in forged]
    assert len(set(keys)) == len(keys)


def test_eve_cannot_read_a_one_time_pad():
    from provided import eve_frequency_analysis
    secret = b"the fleet sails for the northern strait before first light" * 2
    ct = xor_bytes(secret, random_key(len(secret)))
    assert eve_frequency_analysis(ct) != secret       # her weapon fails


def test_must_preshare_counts_the_hidden_cost():
    messages = [b"good morning", b"status normal", b"proceed as planned!!"]
    assert m.must_preshare(messages) == sum(len(x) for x in messages)   # 45
    # The cost equals everything you want to say -- the pad's fatal catch.
    assert m.must_preshare(messages) == 45
