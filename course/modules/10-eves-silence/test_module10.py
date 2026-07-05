"""The examiner for Module 10 --- the whole course's claim, in three tests.

Run:  python -m pytest test_module10.py -v
CI  :  XOR2AES_SOLUTION=1 python -m pytest test_module10.py

The load-bearing gate is `test_aes_silences_the_whole_arsenal`: every attack you
built across the entire course, thrown at your AES, and not one of them lands.
That silence is the summit.
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

if os.environ.get("XOR2AES_SOLUTION") == "1":
    import solution as m
else:
    import the_verdict as m

import provided as P


def _gauntlet():
    return {t.name: t for t in P.build_gauntlet()}


# --- The ladder climbs: each weak cipher breaks at exactly its rung. ---------
def test_ladder_grades_each_weak_cipher():
    g = _gauntlet()
    assert m.weakest_break(g["Caesar (M0)"])[0] == 1              # frequency
    assert m.weakest_break(g["Two-time pad (M3)"])[0] == 3        # crib-drag
    assert m.weakest_break(g["Permutation MyCipher (M6)"])[0] == 7  # differential


def test_weakest_break_returns_the_weakest():
    # Caesar is breakable by frequency (rung 1); the ladder must report the
    # WEAKEST rung, never a higher one.
    rung, name, _ = m.weakest_break(_gauntlet()["Caesar (M0)"])
    assert (rung, name) == (1, "frequency-analysis")


# --- THE SUMMIT: AES silences the entire earned arsenal. --------------------
def test_aes_silences_the_whole_arsenal():
    aes = _gauntlet()["Your AES (M9)"]
    assert m.weakest_break(aes) is None
    assert m.eve_is_silent(aes) is True
    # ...and Eve is NOT silent on any cipher that came before it.
    for name in ("Caesar (M0)", "Two-time pad (M3)", "Permutation MyCipher (M6)"):
        assert m.eve_is_silent(_gauntlet()[name]) is False


# --- The loop closes: your AES reads the Module 0 blob. ---------------------
def test_the_blob_speaks_back():
    plaintext = m.read_the_blob(P.LOCKED, P.KEY, P.IV)
    assert plaintext == P.MESSAGE
    assert b"Eve is silent now" in plaintext
