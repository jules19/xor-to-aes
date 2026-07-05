"""Module 0 theater -- runs YOUR the_first_cipher.py.

    python theater.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_first_cipher as me


def main():
    print("=" * 66)
    print(" MODULE 0 -- THE LOCK        (running your the_first_cipher.py)")
    print("=" * 66)

    secret = b"meet me at dawn, tell no one"
    print(f"\nYou, proud of your cipher, encrypt:  {secret!r}")
    ct = me.caesar_encrypt(secret, 7)
    print(f"   ciphertext: {ct.hex()}")
    print("   \"good luck reading THAT, Eve.\"\n")

    read = P.eve_frequency_analysis(ct)
    print(f"   Eve [frequency-analysis]: cute.")
    print(f"        \"{read.decode('latin1')}\"")
    print("   She had that weapon before you sat down. You have none.\n")

    print("Why was it so easy? You try every shift yourself:")
    candidates = me.break_caesar(ct)
    english = [(s, pt) for s, pt in candidates
               if sum(c in b" etaoin" for c in pt.lower()) > len(pt) * 0.3]
    print(f"   256 possible keys. {len(english)} produce readable English:")
    for s, pt in english[:3]:
        print(f"     shift {s:3d}: {pt.decode('latin1')!r}")
    print("   The haystack has 256 straws. That is not a lock. It's a suggestion.\n")

    print("Then Eve slides a blob across the table:\n")
    print("   " + P.LOCKED.hex()[:64] + "...")
    print(f"   ({len(P.LOCKED)} bytes. no key you can use. no cipher you know.)\n")
    print("   Eve: \"Open it. I'll wait.\"")
    print("\n   THE WALL:  you cannot make anything Eve can't read.")
    print("   THE DOOR:  what if the key were as random, and as long, as the")
    print("              message itself?   ->  Module 1.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_first_cipher.py is not finished yet ]  {e}")
        print("  fill in the TODOs, then run me again.")
        sys.exit(1)
