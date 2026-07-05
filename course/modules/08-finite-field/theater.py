"""Module 8 theater -- runs YOUR code from the_mixer.py.

    python theater.py

Before you've filled the TODOs it will stop at the first NotImplementedError.
That is the module talking to you: build the thing, then watch it work.
"""
import math
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_mixer as me


def _grid(diff):
    return " ".join("##" if (diff >> (12 - 4 * i)) & 0xF else ".."
                    for i in range(4))


def main():
    print("=" * 68)
    print(" MODULE 8 -- THE FINITE FIELD      (running your the_mixer.py)")
    print("=" * 68)

    print("\n-- BEAT 0: the metric you trusted lied ------------------------------")
    spn = P.MiniSPN(0xB3A7, mix=P.mix_bitperm)          # your Module 5 MyCipher
    av = P.avalanche(spn.encrypt16)
    _, p = P.best_differential(spn.encrypt16)
    print(f"   MyCipher avalanche = {av*100:.0f}%   (you celebrated this!)")
    print(f"   yet Eve's differential still grips it at p = 2^{math.log2(p):.1f}")
    print("   avalanche counts how MANY bits move. Eve asks if she can FOLLOW")
    print("   the difference. Different questions -- you trusted the wrong one.")

    print("\n-- BEAT 1: a permutation only MOVES a difference --------------------")
    perm = P.MiniSPN(0xB3A7, mix=P.mix_permute)
    od, pp = P.differential_profile(perm.encrypt16, 0x0020)
    print(f"   difference 0020 through a permutation lands in ONE nibble:")
    print(f"        {_grid(od)}   ({od:04x}),  best p = 2^{math.log2(pp):.1f}")
    print(f"   branch number of a permutation = {P.branch_number(P.mix_permute)}"
          "  (1 nibble in -> 1 out)")
    print("   the bit TRAVELS but never MIXES. Eve just follows it.")

    print("\n-- BEAT 2: combining by XOR mixes, but cannot be undone -------------")
    col = P.find_collision(me.mix_xor_neighbor)
    if col:
        a, b = col
        y = me.mix_xor_neighbor(a)
        print(f"   your XOR-neighbour mixer spreads the difference... but")
        print(f"   {a:04x} and {b:04x} BOTH map to {y:04x}. no inverse exists.")
    print("   mixing that combines must ALSO be undoable. most ways aren't.")

    print("\n-- BEAT 3: field multiplication mixes AND undoes -------------------")
    print(f"   gf_mul(0x57,0x83,0x11B) = 0x{me.gf_mul(0x57,0x83,P.AES_MODULUS):02X}"
          "  (you built this!)")
    print(f"   your field mixer is a bijection: "
          f"{'yes' if P.find_collision(me.mix_field) is None else 'NO'}")
    print(f"   its branch number = {P.branch_number(me.mix_field)}  "
          "(MDS optimum -- 1 nibble in -> ALL 4 out)")
    field = P.MiniSPN(0xB3A7, mix=me.mix_field)
    _, pf = P.best_differential(field.encrypt16)
    print(f"   Eve's differential now: p = 2^{math.log2(pf):.1f}  -- she loses her grip.")
    print()
    print("   You built MULTIPLICATION. XOR was the field's ADDITION all along.")
    print("   A set with both, every nonzero element invertible, is a FINITE")
    print("   FIELD. AES is arithmetic in GF(2^8). You just forged its other half.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_mixer.py is not finished yet ]  {e}")
        print("  fill in the TODOs, then run me again.")
        sys.exit(1)
