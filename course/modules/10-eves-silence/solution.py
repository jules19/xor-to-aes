"""Reference solution for Module 10. CI grades it via XOR2AES_SOLUTION=1."""
from provided import ARSENAL, decrypt_block, unpad


def weakest_break(target, arsenal=ARSENAL):
    for rung, name, attack in arsenal:
        broke, evidence = attack(target)
        if broke:
            return (rung, name, evidence)
    return None


def eve_is_silent(target) -> bool:
    return weakest_break(target) is None


def read_the_blob(blob: bytes, key: bytes, iv: bytes) -> bytes:
    out, prev = bytearray(), iv
    for i in range(0, len(blob), 16):
        block = blob[i:i + 16]
        clear = decrypt_block(block, key)
        out += bytes(a ^ b for a, b in zip(clear, prev))
        prev = block
    return unpad(bytes(out))
