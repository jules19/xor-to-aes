"""Module 9 theater -- runs YOUR AES from the_cipher.py.

    python theater.py

Until the TODOs are filled it stops at the first one. Fill them top to bottom
and watch AES come up piece by piece, then pass the U.S. government's own test.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import the_cipher as me
from provided import format_state


def main():
    print("=" * 68)
    print(" MODULE 9 -- BUILDING AES        (running your the_cipher.py)")
    print("=" * 68)

    print("\n-- The S-box is not a magic table. You grew it from the field. ------")
    row = [me.sub_byte(b) for b in range(8)]
    print("   sub_byte(0x00..0x07) =", " ".join(f"{b:02x}" for b in row))
    print("   (0x63 0x7c 0x77 ... -- the real AES S-box, from gf_inverse + affine)")

    print("\n-- The known-answer test (FIPS-197 C.1). The examiner is the NIST. --")
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    ct = me.encrypt_block(pt, key)
    expect = "69c4e0d86a7b0430d8cdb78070b4c55a"
    print(f"   plaintext : {pt.hex()}")
    print(f"   your AES  : {ct.hex()}")
    print(f"   NIST says : {expect}")
    print("   MATCH." if ct.hex() == expect else "   MISMATCH -- keep debugging.")
    assert ct.hex() == expect
    print(f"   and it round-trips: decrypt -> {me.decrypt_block(ct, key).hex()}")

    print("\n-- What Eve sees now. --------------------------------------------")
    msg = b"attack at dawn!!"
    enc = me.encrypt_block(msg, key)
    print(f"   plaintext : {msg!r}")
    print("   ciphertext state:")
    print("\n".join("     " + ln for ln in format_state(list(enc)).splitlines()))
    flip = me.encrypt_block(b"Attack at dawn!!", key)
    diff = sum(bin(a ^ b).count("1") for a, b in zip(enc, flip))
    print(f"   flip ONE bit of the plaintext -> {diff}/128 ciphertext bits change.")
    print("   To Eve this is noise. Next module, she'll try everything anyway.")

    print("\n   You built AES. By hand. It passes the vectors. Bring it to M10.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_cipher.py is not finished yet ]  {e}")
        print("  fill in the TODOs top to bottom, then run me again.")
        sys.exit(1)


