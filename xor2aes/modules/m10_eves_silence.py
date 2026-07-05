"""Module 10 --- Eve's Silence.  (`python -m xor2aes.modules.m10_eves_silence`)

The boss fight. You throw Eve's ENTIRE earned arsenal at your own AES. Every
attack fails. Then you point your AES at the Module 0 blob, and it speaks.
"""
from ..eve.arsenal import build_eve
from ..ciphers.aes import encrypt_block
from ..ciphers.toy import MiniSPN, mix_permute
from ..secret import locked_blob, unlock


def run():
    print("=" * 66)
    print("MODULE 10 -- EVE'S SILENCE")
    print("=" * 66)
    eve = build_eve()
    print(f"\nEve's arsenal (everything you built): "
          f"{', '.join(t.name for t in eve.tools)}\n")

    # First, remind yourself the arsenal is lethal against weak ciphers.
    weak = MiniSPN(0xB3A7, rounds=4, mix=mix_permute)
    tool, _ = eve.attack({"cipher16": weak.encrypt16})
    print(f"  vs your old permutation MyCipher:  {eve.grade({'cipher16': weak.encrypt16})}")

    # Now the summit. AES-encrypt a real message; hand Eve everything.
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    msg = b"attack at dawn!!"                       # exactly one block
    ct = encrypt_block(msg, key)
    ctx = {"single_xor": ct, "pair": (ct, ct[::-1]), "cipher16": None}
    print(f"\n  vs your AES ({ct.hex()}):")
    tool, evidence = eve.attack(ctx)
    if tool is None:
        print("        Eve: ...\n        (silence. for the first time, she has nothing.)")
    else:
        print(f"        Eve broke it with {tool.name}?!  (bug -- investigate)")

    print("\nNow point your AES at the blob from Module 0:\n")
    print(unlock(locked_blob()).decode())


if __name__ == "__main__":
    run()
