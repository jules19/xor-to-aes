"""The examiner for Module 4.

Run:  python -m pytest test_module04.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module04.py
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_keystream as m

from provided import KEY_SIZE, looks_like_noise


def _bits_to_bytes(bits):
    return bytes(int("".join(map(str, bits[i:i + 8])), 2)
                 for i in range(0, len(bits) - 7, 8))


def test_keystream_is_deterministic():
    assert m.keystream(0x12345678, 128) == m.keystream(0x12345678, 128)
    assert m.keystream(0, 64) == [0] * 64            # seed 0 -> pure zeros (linear)


def test_keystream_looks_like_a_pad():
    ks = _bits_to_bytes(m.keystream(0xACE12345, 8 * 400))
    # Flat, noise-like distribution -- it really does look random. That's the trap.
    assert looks_like_noise(ks) < 2.0


def test_the_generator_is_linear():
    # The fatal property: superposition. This "True" is the whole vulnerability.
    assert m.is_linear() is True


def test_eve_recovers_the_entire_key():
    key = 0xD82C07CD
    observed = m.keystream(key, 3 * KEY_SIZE)        # ~12 bytes of known plaintext
    recovered = m.recover_key(observed)
    assert recovered == key


def test_recovered_key_reproduces_the_whole_stream():
    # Total break: with the key, Eve generates all past and future keystream.
    key = 0x0BADF00D
    observed = m.keystream(key, 3 * KEY_SIZE)
    recovered = m.recover_key(observed)
    assert m.keystream(recovered, 1000) == m.keystream(key, 1000)


def test_break_is_cheap():
    # A short known-plaintext is enough -- this is not brute force over 2^32.
    key = 0x5EED1234
    assert m.recover_key(m.keystream(key, 2 * KEY_SIZE)) == key
