"""Wiring the hand-built attacks into Eve's toolbox as she earns them.

Each `Attack` here corresponds to a module where the learner built the real
thing (in `attacks.py`). This file is the Built-In Chip Rule made concrete:
the toolbox that Module 10 throws at the summit.

An attack context (`ctx`) is a small dict describing what Eve is handed for a
given target, e.g. {'single_xor': ct} or {'pair': (c1, c2)} or
{'cipher': fn}. Each attack inspects the ctx and reports whether it broke it.
"""
from .engine import Eve, Attack
from . import attacks


def _english_ratio(b: bytes) -> float:
    good = sum(chr(x).isalpha() or x == 32 for x in b)
    return good / max(1, len(b))


def freq_attack(ctx):
    ct = ctx.get("single_xor")
    if ct is None:
        return False, None
    _, pt = attacks.frequency_analysis(ct)
    if _english_ratio(pt) > 0.7:
        return True, pt[:40].decode("latin1")
    return False, None


def cribdrag_attack(ctx):
    pair = ctx.get("pair")
    if pair is None:
        return False, None
    c1, c2 = pair
    hits = attacks.crib_drag(c1, c2, ctx.get("crib", b" the "))
    off, rev = hits[0]
    if _english_ratio(rev) > 0.8:
        return True, f"offset {off}: {rev.decode('latin1')!r} bleeding through"
    return False, None


def differential_attack(ctx):
    fn = ctx.get("cipher16")
    if fn is None:
        return False, None
    _, p = attacks.best_differential(
        fn, 16, sample_diffs=[1 << i for i in range(16)] + [0x0020, 0x00b0])
    # If some differential is far above the 2^-16 noise floor, Eve grips it.
    if p > 2 ** -8:
        import math
        return True, f"differential at p=2^{math.log2(p):.1f} >> uniform"
    return False, None


def build_eve() -> Eve:
    """Eve at full strength: the arsenal a learner owns by Module 10."""
    return (Eve()
            .learn(Attack("frequency-analysis", 1, freq_attack))
            .learn(Attack("crib-drag", 3, cribdrag_attack))
            .learn(Attack("differential", 7, differential_attack)))
