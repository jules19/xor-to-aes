"""Module 4 theater -- runs YOUR the_keystream.py.

    python theater.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_keystream as me

KEY_SIZE = P.KEY_SIZE


def _bits(msg: bytes):
    return [(b >> (7 - i)) & 1 for b in msg for i in range(8)]


def _bytes(bits):
    return bytes(int("".join(map(str, bits[i:i + 8])), 2)
                 for i in range(0, len(bits) - 7, 8))


def encrypt(msg: bytes, key: int) -> bytes:
    ks = me.keystream(key, len(msg) * 8)
    return _bytes([m ^ k for m, k in zip(_bits(msg), ks)])


def main():
    print("=" * 68)
    print(" MODULE 4 -- THE LINEAR TRAP        (running your the_keystream.py)")
    print("=" * 68)

    key = 0xC0FFEE42
    print("\n1. You stretch a 32-bit key into a long stream with XOR and shifts,")
    print("   and it looks GLORIOUSLY random -- you think you've faked the pad:")
    ks = _bytes(me.keystream(key, 8 * 400))
    english = P.looks_like_noise(b"the quick brown fox jumps over the lazy dog " * 9)
    print(f"   randomness meter:  your stream = {P.looks_like_noise(ks):5.2f}"
          f"   english = {english:5.2f}   (near a pad!)")

    secret = b"the reinforcements arrive on thursday at the harbor gate"
    ct = encrypt(secret, key)
    print(f"\n   you encrypt a real order -> {ct.hex()[:44]}...  (looks like noise)")

    print("\n2. Then Eve checks ONE property. Is the generator linear?")
    print(f"   is_linear(): {me.is_linear()}   <- superposition holds. fatal.")

    print("\n3. Eve guesses just the first 12 bytes of your message (a routine")
    print("   header), turning them into known keystream bits, and SOLVES:")
    known = b"the reinforc"                          # 12 bytes she guesses
    observed = [p ^ c for p, c in zip(_bits(known), _bits(ct[:len(known)]))]
    recovered = me.recover_key(observed)
    print(f"   probed the generator, built {len(observed)} equations, ran Gaussian")
    print(f"   elimination ->  key = {hex(recovered)}   (your key was {hex(key)})")
    full = _bytes([c ^ k for c, k in zip(_bits(ct), me.keystream(recovered, len(ct) * 8))])
    print(f"   she now decrypts the WHOLE message she never had the key for:")
    print(f"        \"{full.decode('latin1')}\"")

    print("\n" + "-" * 68)
    print(" THE WALL")
    print("-" * 68)
    print(" Anything built from XOR and shifts is LINEAR, and linear means")
    print(" SOLVABLE -- Eve doesn't guess your key out of 4 billion, she computes")
    print(" it from a dozen known bytes with school algebra. More rounds, longer")
    print(" registers, cleverer taps -- all still linear, all still one solve away.")
    print()
    print(" You need an operation XOR and shifting cannot give you: one where the")
    print(" output is NOT a straight-line function of the input. That missing")
    print(" ingredient has a name -- CONFUSION -- and you build your first piece")
    print(" of it in Module 5. (Addition alone was never going to be enough.)")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_keystream.py is not finished yet ]  {e}")
        print("  fill in the TODOs, then run me again.")
        sys.exit(1)
