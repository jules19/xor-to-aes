"""Module 8 --- The Finite Field.  (`python -m xor2aes.modules.m08_finite_field`)

The hard wall, and the whole course in one module. You have addition (XOR)
since Module 1. Here you discover, by hitting walls, that you need the *other*
half of arithmetic --- multiplication --- and that multiplication done so
nothing is ever lost is exactly a finite field.

Four measured beats:
  0. Your MyCipher (bit-permutation) has GORGEOUS avalanche -- and dies anyway.
  1. A permutation only RELOCATES a difference (branch number 2). Eve follows.
  2. Combining by XOR mixes but cannot be undone (collisions).
  3. Combining by field multiplication mixes AND undoes -- branch number 5.
"""
import math
import random
from ..ciphers.toy import (MiniSPN, mix_permute, mix_bitperm, mix_xor_neighbor,
                           mix_field, _nibbles, _pack)
from ..eve.attacks import differential_profile, best_differential

SAMPLE = [1 << i for i in range(16)] + [0x0020, 0x00b0, 0x0011, 0x1001, 0x1234]


def _avalanche(fn, trials=1500):
    random.seed(7)
    tot = bits = 0
    for _ in range(trials):
        x = random.randrange(1 << 16)
        for b in range(16):
            tot += bin(fn(x) ^ fn(x ^ (1 << b))).count("1")
            bits += 16
    return tot / bits


def _branch_number(mix):
    def wt(x):
        return sum((x >> (4 * i)) & 0xF != 0 for i in range(4))
    return min(wt(d) + wt(mix(d)) for d in range(1, 1 << 16))


def _grid(diff):
    return " ".join("##" if (diff >> (12 - 4 * i)) & 0xF else ".."
                    for i in range(4))


def beat0_the_metric_lied(key=0xB3A7):
    print("\n-- BEAT 0: MyCipher has beautiful avalanche... and dies anyway --")
    spn = MiniSPN(key, rounds=4, mix=mix_bitperm)      # what you built in M5
    av = _avalanche(spn.encrypt16)
    _, p = best_differential(spn.encrypt16, 16, SAMPLE)
    print(f"  avalanche = {av*100:.0f}%  (you celebrated this in Module 5!)")
    print(f"  yet Eve's differential still grips it at p=2^{math.log2(p):.1f}.")
    print("  avalanche measures how MANY bits move. differential asks whether")
    print("  Eve can FOLLOW the difference. They are different questions, and")
    print("  the one you trusted was the wrong one.")


def beat1_follow_the_bit(key=0xB3A7):
    print("\n-- BEAT 1: a permutation only MOVES a difference (branch # = 2) --")
    perm = MiniSPN(key, rounds=4, mix=mix_permute)
    od, p = differential_profile(perm.encrypt16, 0x0020)
    print(f"  push difference 0020 through a nibble-permutation cipher:")
    print(f"  it lands in ONE nibble:  {_grid(od)}   ({od:04x}), best p=2^{math.log2(p):.1f}")
    print(f"  branch number of any permutation = {_branch_number(mix_permute)}"
          "  (1 byte in -> 1 byte out).")
    print("  felt wall: the bit TRAVELS but never MIXES. Eve just follows it.")


def beat2_combining_breaks_reversibility():
    print("\n-- BEAT 2: combining by XOR mixes, but cannot be undone --")
    seen, collision = {}, None
    for x in range(1 << 16):
        y = mix_xor_neighbor(x)
        if y in seen:
            collision = (seen[y], x, y)
            break
        seen[y] = x
    a, b, y = collision
    print(f"  y[i] = x[i] ^ x[i+1] finally COMBINES inputs... but:")
    print(f"  {a:04x} and {b:04x} both map to {y:04x}.  no inverse exists.")
    print("  and plain x2 mod 256 collapses too:  2*0 = 2*128 = 0.")
    print("  felt wall: mixing that combines must ALSO be undoable.")


def beat3_the_field(key=0xB3A7):
    print("\n-- BEAT 3: field multiplication mixes AND undoes (branch # = 5) --")
    print("  gf_mul(0x57,0x83)=0xc1  (shift-and-XOR mod an irreducible poly)")
    outs = len({mix_field(x) for x in range(1 << 16)})
    print(f"  the field mixer is a BIJECTION: {outs}/65536 distinct outputs.")
    print(f"  its branch number = {_branch_number(mix_field)}  (MDS optimum -- "
          "1 byte in -> ALL 4 out).")
    field = MiniSPN(key, rounds=4, mix=mix_field)
    _, pf = best_differential(field.encrypt16, 16, SAMPLE)
    print(f"  Eve's best differential now: p=2^{math.log2(pf):.1f}, and the branch")
    print("  number GUARANTEES it keeps decaying with every round -- a promise")
    print("  no permutation can make.")
    print("  reveal: you built MULTIPLICATION. XOR was addition all along. A set")
    print("  with both, every nonzero element invertible, is a FINITE FIELD.")
    print("  AES is arithmetic in GF(2^8). You just forged its missing half.")


def run():
    print("=" * 66)
    print("MODULE 8 -- THE FINITE FIELD")
    print("=" * 66)
    beat0_the_metric_lied()
    beat1_follow_the_bit()
    beat2_combining_breaks_reversibility()
    beat3_the_field()


if __name__ == "__main__":
    run()
