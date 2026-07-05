"""Eve's arsenal --- the attacks the *learner* writes.

In the course each function here starts as a TODO in a module and graduates
into Eve's permanent toolbox (the Built-In Chip Rule). They are collected here
so the engine can throw the whole earned arsenal at the summit in Module 10.

Nothing cryptographically meaningful happens off-stage: these are the real
attacks, in full, small enough to read in one sitting.
"""
from collections import Counter

# English letter frequencies (Eve's only pre-loaded knowledge, Module 0).
_FREQ_ORDER = " etaoinshrdlucmfwypvbgkjqxz"


def frequency_analysis(ciphertext: bytes) -> tuple[int, bytes]:
    """Break a single-byte XOR (or Caesar) by matching the most common byte to
    space/'e'. Returns (best_key, recovered_plaintext). This is the seed attack
    that defeats the learner in Module 0, then gets re-derived in Module 1."""
    best = None
    for key in range(256):
        guess = bytes(b ^ key for b in ciphertext)
        # Score by how English-like the byte distribution looks.
        score = sum(guess.lower().count(ord(c)) * (len(_FREQ_ORDER) - i)
                    for i, c in enumerate(_FREQ_ORDER) if ord(c) < 128)
        printable = sum(32 <= b < 127 for b in guess)
        score += printable * 5
        if best is None or score > best[0]:
            best = (score, key, guess)
    return best[1], best[2]


def crib_drag(ct1: bytes, ct2: bytes, crib: bytes) -> list[tuple[int, bytes]]:
    """Two-time-pad attack. Because ct1 ^ ct2 == pt1 ^ pt2 (the key cancels),
    dragging a guessed word ('crib') along the XOR of the ciphertexts reveals,
    at the correct offset, a run of readable text from the *other* message.

    Returns [(offset, revealed_bytes)] ranked by how English-like the reveal
    is --- the correct alignment floats to the top."""
    xored = bytes(a ^ b for a, b in zip(ct1, ct2))
    results = []
    for off in range(0, len(xored) - len(crib) + 1):
        window = xored[off:off + len(crib)]
        revealed = bytes(w ^ c for w, c in zip(window, crib))
        score = sum((32 <= b < 127) + (chr(b).isalpha() or b == 32)
                    for b in revealed)
        results.append((score, off, revealed))
    results.sort(reverse=True)
    return [(off, rev) for _, off, rev in results[:8]]


def solve_linear_xor(known_pairs, keystream_len: int):
    """Break a purely-linear (XOR/shift) keystream generator. If the keystream
    is a linear function of the key over GF(2), a little known plaintext gives
    a linear system Eve solves by Gaussian elimination --- one shot, no search.

    Demonstrates *why* pure XOR is not enough and nonlinearity (Module 4) is
    forced. `known_pairs` is [(position, keystream_bit)]; returns the recovered
    key bits, proving the 'random-looking' stream was never random."""
    # Represented abstractly for the design slice: real module fills the matrix.
    rows = [pos_bits for pos_bits, _ in known_pairs]
    rhs = [bit for _, bit in known_pairs]
    return _gaussian_gf2(rows, rhs, keystream_len)


def _gaussian_gf2(rows, rhs, nvars):
    mat = [r | (b << nvars) for r, b in zip(rows, rhs)]
    piv = 0
    for col in range(nvars):
        sel = next((i for i in range(piv, len(mat)) if mat[i] >> col & 1), None)
        if sel is None:
            continue
        mat[piv], mat[sel] = mat[sel], mat[piv]
        for i in range(len(mat)):
            if i != piv and (mat[i] >> col & 1):
                mat[i] ^= mat[piv]
        piv += 1
    sol = 0
    for i in range(piv):
        col = next(c for c in range(nvars) if mat[i] >> c & 1)
        sol |= ((mat[i] >> nvars) & 1) << col
    return sol


# ---- Differential cryptanalysis: the hard attack (Module 7). ----------------
def differential_profile(encrypt_fn, input_diff: int, space_bits: int = 16,
                         table=None):
    """EXACT differential profile of a 16-bit cipher: for a fixed input
    difference, enumerate all 2^space_bits plaintexts and tally output
    differences. Returns (best_output_diff, probability).

    A weak cipher (few active S-boxes) has one output difference occurring far
    more often than 2^-16 --- that spike is the crack differential
    cryptanalysis drives a wedge into. Strong diffusion flattens the profile to
    uniform and the attack has nothing to grip. Pass a precomputed `table`
    (list of all ciphertexts) to avoid re-encrypting."""
    N = 1 << space_bits
    if table is None:
        table = [encrypt_fn(x) for x in range(N)]
    tally = Counter()
    for x in range(N):
        tally[table[x] ^ table[x ^ input_diff]] += 1
    out_diff, count = tally.most_common(1)[0]
    return out_diff, count / N


def best_differential(encrypt_fn, space_bits: int = 16, sample_diffs=None):
    """Scan input differences for the highest-probability characteristic ---
    the single number that says how exposed a cipher is to differential
    cryptanalysis. Lower is safer; 2^-space_bits is ideal (uniform)."""
    diffs = sample_diffs if sample_diffs is not None else range(1, 1 << space_bits)
    table = [encrypt_fn(x) for x in range(1 << space_bits)]   # build once
    best = (0, 0.0)
    for d in diffs:
        _, p = differential_profile(encrypt_fn, d, space_bits, table=table)
        if p > best[1]:
            best = (d, p)
    return best
