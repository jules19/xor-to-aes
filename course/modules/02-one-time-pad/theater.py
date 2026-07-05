"""Module 2 theater -- runs YOUR the_pad.py.

    python theater.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_pad as me


def main():
    print("=" * 66)
    print(" MODULE 2 -- THE ONE-TIME PAD        (running your the_pad.py)")
    print("=" * 66)

    true_msg = b"attack at dawn!!"
    key = P.random_key(16)
    ct = P.xor_bytes(true_msg, key)
    print(f"\nEve intercepts ONE ciphertext:  {ct.hex()}")
    print("She has all the time in the universe. Watch her get nowhere.\n")

    print("You prove why: the SAME ciphertext decrypts to anything you like,")
    print("with the right key --")
    candidates = [b"attack at dawn!!", b"we surrender now", b"send more coffee"]
    for cand, k in me.forge_any_message(ct, candidates):
        check = P.xor_bytes(ct, k)
        print(f"   key {k.hex()[:12]}...  ->  {check.decode('latin1')!r}")
    print("\n   All three are perfectly consistent with what Eve holds. She cannot")
    print("   know which is real. She learns NOTHING. That is her first silence,")
    print("   and it is not hard-won -- it is PERFECT. (Provably: Shannon, 1949.)")

    print("\n" + "-" * 66)
    print(" THE CATCH")
    print("-" * 66)
    week = [b"monday: hold position", b"tuesday: advance to the river",
            b"wednesday: the bridge is ours if we move at dawn"]
    need = me.must_preshare(week)
    print(f" To send this week's {len(week)} messages, you must have ALREADY")
    print(f" securely shared {need} random key bytes -- as much secret as you")
    print(" want to send. But if you had a secure channel for the key, you could")
    print(" have just sent the messages on it. The perfect cipher solved nothing.")
    print()
    print(" Eve's first silence is REAL but HOLLOW. There will be a second silence,")
    print(" at the very end, that is real AND usable -- the whole course is the")
    print(" distance between them.")
    print()
    print(" The tempting shortcut: what if you just... reused the pad? Don't.")
    print(" That's Module 3, and it's the worst mistake in cryptography.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_pad.py is not finished yet ]  {e}")
        print("  fill in the TODOs, then run me again.")
        sys.exit(1)
