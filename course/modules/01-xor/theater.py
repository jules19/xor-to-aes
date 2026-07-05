"""Module 1 theater -- runs YOUR the_xor_cipher.py.

    python theater.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_xor_cipher as me


def main():
    print("=" * 66)
    print(" MODULE 1 -- THE UNBREAKABLE IDEA    (running your the_xor_cipher.py)")
    print("=" * 66)

    print("\n1. XOR is its own inverse -- encrypt and decrypt are ONE function:")
    msg = b"tell no one"
    k = b"KEY"
    once = me.xor_bytes(msg, k)
    twice = me.xor_bytes(once, k)
    print(f"   xor({msg!r}, {k!r})      = {once.hex()}")
    print(f"   xor(that, {k!r})         = {twice!r}   <- back to the start")

    print("\n2. But a SHORT key leaves fingerprints. You built the weapon that")
    print("   finds them (the one Eve beat you with in Module 0 -- now it's yours):")
    secret = (b"the fleet sails at first light tomorrow, tell the western "
              b"garrison to hold the ridge until dawn and trust no messenger")
    ct = me.xor_bytes(secret, bytes([0x5B]))
    key, recovered = me.frequency_analysis(ct)
    print(f"   single-byte-XOR ciphertext cracked: key=0x{key:02x}")
    print(f"        \"{recovered.decode('latin1')}\"")

    print("\n3. So stop reusing key bytes. Make the key as long AND as random as")
    print("   the message itself -- the ONE-TIME PAD:")
    otp_ct, pad = me.one_time_pad_encrypt(secret)
    _, otp_guess = me.frequency_analysis(otp_ct)
    print(f"   your own weapon, aimed at the pad:")
    print(f"        \"{otp_guess.decode('latin1', 'replace')[:39]}\"   <- nothing.")
    n_text = P.looks_like_noise(secret)
    n_pad = P.looks_like_noise(otp_ct)
    print(f"   randomness meter:  english = {n_text:5.2f}   pad = {n_pad:5.2f}"
          "   (lower = flatter = more like pure noise)")

    print("\n" + "-" * 66)
    print(" THE REVEAL")
    print("-" * 66)
    print(" Secrecy = combine your message with secret randomness until the")
    print(" result is indistinguishable from noise. That is the GOAL every")
    print(" cipher chases, and the one-time pad hits it perfectly.")
    print()
    print(" And the operation that combined them? XOR is ADDITION -- specifically,")
    print(" addition in the number system AES lives in. You were just handed HALF")
    print(" the arithmetic of AES. The whole course is the search for the other")
    print(" half. (The pad has a fatal catch, though. That's Module 2.)")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_xor_cipher.py is not finished yet ]  {e}")
        print("  fill in the TODOs, then run me again.")
        sys.exit(1)
