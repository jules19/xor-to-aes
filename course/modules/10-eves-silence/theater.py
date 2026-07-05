"""Module 10 theater -- the boss fight, running YOUR the_verdict.py.

    python theater.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import provided as P
import the_verdict as me


def main():
    print("=" * 68)
    print(" MODULE 10 -- EVE'S SILENCE       (running your the_verdict.py)")
    print("=" * 68)
    print("\nYou throw your whole arsenal at every cipher you ever built.")
    print("Watch the rung that breaks each one climb -- until it can't.\n")

    for target in P.build_gauntlet():
        verdict = me.weakest_break(target)
        if verdict is None:
            print(f"  {target.name:32s} |  Eve: ...  ( SILENCE )")
        else:
            rung, name, evidence = verdict
            print(f"  {target.name:32s} |  broken at rung {rung} ({name})")
            print(f"  {'':32s} |    \"{evidence}\"")

    print("\n" + "-" * 68)
    print("For the first time in ten modules, Eve has nothing to say.")
    print("Now point your AES at the blob she handed you in Module 0:\n")
    print(me.read_the_blob(P.LOCKED, P.KEY, P.IV).decode())
    print()
    print("-" * 68)
    print("You built the lock. You built the lockpick. The lock won.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"\n  [ the_verdict.py is not finished yet ]  {e}")
        print("  fill in the three TODOs, then run me again.")
        sys.exit(1)
