# Module 2 — The One-Time Pad

> In Module 1 you built a cipher that *looks* unbreakable. Here you prove it
> actually is — the only cipher in history with a mathematical guarantee of
> perfect secrecy. Then you discover the catch that makes it nearly worthless.
>
> This is the first time Eve goes silent. Savour it. It won't last, and it was
> never as useful as it looks.

## What you'll build

Everything goes in **`the_pad.py`** — three short functions that turn "looks
secure" into *proof*.

| # | function | what it shows |
|---|----------|---------------|
| 1 | `key_for` | a key that makes a ciphertext decrypt to **any** message you want |
| 2 | `forge_any_message` | so the same ciphertext could be anything — Eve learns nothing |
| 3 | `must_preshare` | the hidden cost: you must pre-share as much secret as you send |

## Run it

```bash
cd course/modules/02-one-time-pad
python -m pytest test_module02.py -v
python theater.py
```

The theater intercepts one ciphertext and shows it decrypting — with three
different keys — to `"attack at dawn!!"`, `"we surrender now"`, and `"send more
coffee"`. All three are perfectly consistent with what Eve holds. She cannot
prefer one. She learns **nothing**.

## The reveal — what "perfect secrecy" really means

Most ciphers are "secure" because breaking them would take longer than the age
of the universe. The one-time pad is different in kind: breaking it is not *hard*,
it is *meaningless*. A ciphertext of length *n* could decrypt to **every** message
of length *n*, each under some key, all equally likely. So the ciphertext carries
literally zero information about the plaintext. This is Claude Shannon's 1949
theorem, and you just demonstrated it with `forge_any_message` — no math lecture
required, because you can *run* it.

## The catch — the first silence is hollow

The proof needed the key to be random, as long as the message, and used only
once. Add that up: to send someone 100 megabytes of secrets, you must have
already, secretly, given them 100 megabytes of random key. But **if you had a
secure way to deliver the key, you could have just delivered the message that
way.** The perfect cipher doesn't create secrecy — it only *moves* the problem,
from "share a message secretly" to "share a key of the same size secretly."

That is why this silence is **real but hollow**. Remember it: there is a *second*
silence waiting at the end of this course (Module 10), and that one is real *and*
practical. Everything between here and there is the engineering of getting a
pad-like guarantee out of a **short** key instead of an impossibly long one.

## The cliffhanger — the worst idea in cryptography

The pad is unusable because you keep needing fresh key. There's an obvious,
tempting shortcut: just... reuse it. Encrypt two messages with the same pad. What
could go wrong?

Everything. That's **Module 3**, and it hands you your second attack. Fill in
`learnings.md`, then go make the mistake — on purpose, so you never make it by
accident.
