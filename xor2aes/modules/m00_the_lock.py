"""Module 0 --- The Lock.  (Theater: run `python -m xor2aes.modules.m00_the_lock`)

You lose in the first ten minutes. You encrypt a note; Eve reads it and hands
it back. Then she hands you a blob you cannot read, and a promise: by the end,
your own hands will open it.
"""
from ..ciphers.toy import caesar_encrypt
from ..eve import attacks
from ..secret import locked_blob


def run():
    print("=" * 66)
    print("MODULE 0 -- THE LOCK")
    print("=" * 66)
    secret = b"meet me at dawn, tell no one"
    print(f"\nYou (proud of your cipher): encrypting {secret!r}")
    ct = caesar_encrypt(secret, 7)      # Caesar shift -- your best idea
    print(f"  ciphertext: {ct.hex()}")
    print("  'Good luck reading THAT, Eve.'\n")

    key, recovered = attacks.frequency_analysis(ct)
    print(f"  Eve [frequency-analysis]: cute. shift {key}.")
    print(f"        \"{recovered.decode('latin1')}\"")
    print("  Eve keeps ONE tool in her pocket already. You have none.\n")

    print("Then Eve slides a blob across the table:\n")
    blob = locked_blob()
    print("  " + blob.hex()[:64] + "...")
    print(f"  ({len(blob)} bytes. no key you can use. no cipher you know.)\n")
    print("  Eve: \"Open it. I'll wait.\"")
    print("\n  --> The wall: you cannot make anything Eve can't read.")
    print("      The door (Module 1): what if the key were as random as the message?")


if __name__ == "__main__":
    run()
