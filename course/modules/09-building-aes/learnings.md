# Module 9 — my debrief

*Fill this in after `test_nist_vector` is green, before Module 10.*

**The bug that cost me the most.** _(AES has famously unforgiving indexing. Which
transform fought back hardest — shift_rows layout? the key schedule word order?
mix_columns matrix? How did you finally find it?)_

>

**The S-box moment.** _(You grew the AES S-box from gf_inverse + affine instead
of pasting a table. Did "it's not magic" actually land? Could you explain to a
friend why SubBytes is an inverse?)_

>

**AES in one sentence.** _(Now that you've built all four steps: what IS AES?
Say it in terms of the field — add, multiply, shuffle.)_

>

**What I'd still have to do to make this safe to deploy.** _(You built a
*pedagogical* AES. Name one thing that separates it from a production cipher.
Module 11 will confirm your guess.)_

>

---
*Instructor's note: if the key schedule broke your brain, you're in excellent
company — it's the fiddliest part of AES and contributes nothing to security
intuition, which is why real cryptographers just trust the standard. You built
it once so you never have to wonder what's inside it again. That's the whole
Built-In Chip Rule.*
