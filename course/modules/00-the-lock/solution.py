"""Reference solution for Module 0. CI grades it via XOR2AES_SOLUTION=1."""


def caesar_encrypt(text: bytes, shift: int) -> bytes:
    return bytes((b + shift) % 256 for b in text)


def caesar_decrypt(text: bytes, shift: int) -> bytes:
    return bytes((b - shift) % 256 for b in text)


def break_caesar(ciphertext: bytes) -> list:
    return [(shift, caesar_decrypt(ciphertext, shift)) for shift in range(256)]
