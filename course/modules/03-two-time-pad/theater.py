"""Module 3 theater -- runs YOUR the_attack.py.

    python theater.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_attack as me


def main():
    print("=" * 66)
    print(" MODULE 3 -- THE TWO-TIME PAD        (running your the_attack.py)")
    print("=" * 66)

    c1, c2 = P.intercepted_pair()
    print("\nSomeone reused the pad. Eve intercepts two ciphertexts:")
    print(f"   c1 = {c1.hex()[:52]}...")
    print(f"   c2 = {c2.hex()[:52]}...")
    print("   She does NOT have the key. She will not need it.\n")

    print("Step 1 -- XOR the ciphertexts. The key cancels itself out:")
    xored = me.combine(c1, c2)
    print(f"   c1 XOR c2 = {xored.hex()[:52]}...   (this is p1 XOR p2 now)\n")

    print("Step 2 -- drag a guessed word, ' the ', and see what falls out:")
    for off, rev in me.crib_drag(c1, c2, b" the ")[:5]:
        print(f"   offset {off:2d}:  {rev!r}")
    print("\n   Those are real fragments of BOTH plaintexts -- pulled out with no")
    print("   key, just a guessed word and the operator's one mistake.")

    print("\n" + "-" * 66)
    print(" THE WALL")
    print("-" * 66)
    print(" A pad you reuse is no pad at all -- reuse leaks everything (this is")
    print(" the real bug behind Venona, WEP, and more). But a pad you DON'T reuse")
    print(" is as long as the message (Module 2's catch). You are trapped:")
    print()
    print("   * can't reuse a short key   (Eve crib-drags you open, just now)")
    print("   * can't ship a fresh long key   (that was the whole problem)")
    print()
    print(" The only way out is to STRETCH a short key into a long stream that")
    print(" merely LOOKS as random as a pad. Faking the pad with a short key is")
    print(" what confusion, diffusion, rounds, and AES itself are FOR. That fake")
    print(" is the rest of the course. (Your crib-drag joins Eve's toolbox now.)")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_attack.py is not finished yet ]  {e}")
        print("  fill in the TODOs, then run me again.")
        sys.exit(1)
