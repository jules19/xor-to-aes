"""Reference solution for Module 2. CI grades it via XOR2AES_SOLUTION=1."""
from provided import xor_bytes


def key_for(ciphertext: bytes, target: bytes) -> bytes:
    return xor_bytes(ciphertext, target)


def forge_any_message(ciphertext: bytes, candidates: list) -> list:
    return [(c, key_for(ciphertext, c)) for c in candidates]


def must_preshare(messages: list) -> int:
    return sum(len(m) for m in messages)
