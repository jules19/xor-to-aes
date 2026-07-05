"""Eve --- the thin engine.

Eve is deliberately dumb. She orchestrates; she does not attack. Every
cryptographically meaningful line lives in `attacks.py` and was written by the
learner. Eve's only jobs are: hold the toolbox, throw it at a ciphertext,
taunt when she wins, and rank a cipher by the weakest tool that breaks it.

This is the 'Elo ladder' of the course: a cipher's grade is the lowest rung of
Eve's arsenal that still cracks it. The whole arc is watching that rung climb
until, at the summit, nothing in the toolbox reaches.
"""
from dataclasses import dataclass, field
from typing import Callable


@dataclass
class Attack:
    name: str
    rung: int                       # difficulty rung (Module it was earned in)
    breaks: Callable                # (ctx) -> (broken: bool, evidence)


@dataclass
class Eve:
    tools: list = field(default_factory=list)

    def learn(self, attack: Attack):
        """Absorb a hand-built attack into the permanent toolbox
        (the Built-In Chip Rule)."""
        self.tools.append(attack)
        self.tools.sort(key=lambda a: a.rung)
        return self

    def attack(self, ctx) -> tuple:
        """Throw the whole arsenal, weakest rung first. Return the first
        successful break, or (None, ...) --- her silence."""
        for tool in self.tools:
            broken, evidence = tool.breaks(ctx)
            if broken:
                return tool, evidence
        return None, None

    def taunt(self, ctx) -> str:
        tool, evidence = self.attack(ctx)
        if tool is None:
            return "  Eve: ...\n  (silence. for the first time, she has nothing.)"
        return (f"  Eve [{tool.name}]: I read it. rung {tool.rung}.\n"
                f"        \"{evidence}\"")

    def grade(self, ctx) -> str:
        """A cipher's grade is the weakest rung that breaks it."""
        tool, _ = self.attack(ctx)
        if tool is None:
            return "UNBROKEN by Eve's current arsenal."
        return f"broken at rung {tool.rung} ({tool.name})"
