"""Reference solution for Module 1. CI grades it via XOR2AES_SOLUTION=1."""
from provided import random_key

_FREQ = " etaoinshrdlucmfwypvbgkjqxz"


def xor_bytes(data: bytes, key: bytes) -> bytes:
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def frequency_analysis(ciphertext: bytes) -> tuple:
    best = None
    for k in range(256):
        guess = bytes(b ^ k for b in ciphertext)
        score = sum(32 <= b < 127 for b in guess) * 5 + sum(
            guess.lower().count(ord(c)) * (len(_FREQ) - i)
            for i, c in enumerate(_FREQ))
        if best is None or score > best[0]:
            best = (score, k, guess)
    return best[1], best[2]


def one_time_pad_encrypt(message: bytes) -> tuple:
    key = random_key(len(message))
    return xor_bytes(message, key), key
