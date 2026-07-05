"""
================================================================================
 MODULE 3 -- THE TWO-TIME PAD        your file. your second weapon.
================================================================================

Read README.md first. The one-time pad was perfect but unusable, so someone
reused it -- encrypted two messages with the same key. This module is the
catastrophe that follows, and you are the one who inflicts it. You build
crib-dragging, the second attack in Eve's arsenal.

Three TODOs. `xor_bytes` is provided (your Module 1 chip).
"""
from provided import xor_bytes  # noqa: F401


# =============================================================================
# TODO 1 -- combine: make the key vanish.
# =============================================================================
# Here is the crack. If two ciphertexts used the SAME pad k:
#     c1 = p1 XOR k
#     c2 = p2 XOR k
# then XOR-ing the ciphertexts together CANCELS the key completely:
#     c1 XOR c2 = p1 XOR p2
# Eve is left holding the XOR of the two plaintexts -- no key involved at all.
# Return c1 XOR c2 (over the shorter length).

def combine(c1: bytes, c2: bytes) -> bytes:
    raise NotImplementedError("TODO 1: XOR the two ciphertexts to cancel the key")


# =============================================================================
# TODO 2 -- english_score: how readable is this guess?
# =============================================================================
# You'll need to recognise plaintext when it appears. Score a byte string by how
# English it looks: reward spaces and common letters (e t a o i n s h r ...),
# punish non-printable bytes. Any reasonable scoring works; higher = more
# English. (You built the same instinct into frequency_analysis in Module 1.)

def english_score(data: bytes) -> float:
    raise NotImplementedError("TODO 2: score how English-like a byte string is")


# =============================================================================
# TODO 3 -- crib_drag: pull plaintext out of thin air.
# =============================================================================
# c1 XOR c2 = p1 XOR p2. Now GUESS a common word that might appear in one of the
# messages -- a "crib", say b" the ". Slide it along combine(c1, c2): at each
# offset, XOR the crib against that window. Because the window is p1 XOR p2, if
# your crib really is part of p1 at that spot, the XOR reveals the matching bytes
# of p2 -- and vice-versa. Readable text falling out means you guessed right.
#
# Return the best offsets as a list of (offset, revealed_bytes), sorted by
# english_score of the revealed bytes, best first. When the correct alignment
# floats to the top, you are reading a message no one gave you the key to.

def crib_drag(c1: bytes, c2: bytes, crib: bytes) -> list:
    raise NotImplementedError("TODO 3: drag the crib and rank what falls out")
