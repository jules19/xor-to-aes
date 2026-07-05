"""The Module 0 <-> Module 10 loop.

At Module 0 the learner is handed `LOCKED` --- a blob of bytes with no key
they can use and no cipher they understand. It sits there for the whole
course, unreadable, a standing insult. At Module 10 they run their *own* AES
over it and it speaks back.

The message is real: it is AES-CBC-encrypted here, under a key that is only
*used* by the learner's finished machine. Nothing about the reveal is faked.
"""
from .ciphers.aes import encrypt_cbc, decrypt_cbc

# The key and IV are shipped with the course --- the secret was never the key.
# The secret was the *machine able to use it*, which the learner spends eleven
# modules building. (Module 11 then reveals why 'ship the key' is the last
# unsolved wall: key exchange.)
KEY = bytes.fromhex("59206f752062756900742074686d6521")   # 16 bytes
IV  = bytes.fromhex("58324153206c6f636b2d6d302d746f31")   # 16 bytes

MESSAGE = (
    b"Everything below this line is plaintext.\n"
    b"Eve is silent now -- you took her voice one module at a time.\n"
    b"You built the lock and you built the lockpick, and the lock won.\n"
    b"The blob you could not read in Module 0 was AES all along,\n"
    b"and the machine that just read it is one you wrote by hand.\n"
    b"Welcome to the other side of the wall."
)


def locked_blob() -> bytes:
    """The ciphertext handed to the learner in Module 0."""
    return encrypt_cbc(MESSAGE, KEY, IV)


def unlock(blob: bytes) -> bytes:
    """What the learner's Module 10 AES does to it."""
    return decrypt_cbc(blob, KEY, IV)


if __name__ == "__main__":
    blob = locked_blob()
    print("MODULE 0 hands you this. Good luck.\n")
    print(blob.hex())
    print("\n... eleven modules later ...\n")
    print("MODULE 10, your AES speaks:\n")
    print(unlock(blob).decode())
