"""Module 3 --- The Two-Time Pad.  (`python -m xor2aes.modules.m03_two_time_pad`)

Module 2 gave you the one-time pad and Eve's first silence -- but the key was
as long as the message, unusable. The tempting fix: reuse the pad. This module
is the catastrophe. C1 ^ C2 = P1 ^ P2: the key cancels, and Eve drags a guess
until English falls out of BOTH messages at once.
"""
from ..ciphers.toy import xor_stream
from ..eve import attacks

PAD = bytes([37, 201, 88, 14, 255, 3, 120, 66] * 8)


def run():
    print("=" * 66)
    print("MODULE 3 -- THE TWO-TIME PAD")
    print("=" * 66)
    p1 = b"the meeting is at noon by the old bridge tomorrow"
    p2 = b"bring the documents and tell no one we ever spoke"
    key = PAD[:len(p1)]
    c1, c2 = xor_stream(p1, key), xor_stream(p2, key)

    print("\nYou reused the pad on two messages. Eve sees only:")
    print(f"  c1 = {c1.hex()[:48]}...")
    print(f"  c2 = {c2.hex()[:48]}...")
    print("\nEve XORs them together -- the key cancels -- and drags ' the ':\n")
    for off, rev in attacks.crib_drag(c1, c2, b" the ")[:4]:
        print(f"  offset {off:2d}: {rev!r}")
    print("\n  Those fragments are plaintext from your OTHER message.")
    print("  --> The wall: a pad you reuse is no pad. But a fresh pad is as long")
    print("      as the message. You need to STRETCH a short key into a long,")
    print("      random-LOOKING stream. That stretching is the rest of the course.")


if __name__ == "__main__":
    run()
