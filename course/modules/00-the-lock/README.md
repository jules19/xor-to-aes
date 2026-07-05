# Module 0 — The Lock

> Welcome. You are going to build AES — the cipher that guards most of the
> world's secrets — from a single XOR, with your own hands, and by the end you
> will break it open a message that is, right now, unreadable to you.
>
> But first you have to lose.

This is the shortest module in the course, and the only one whose job is not to
teach you a technique. Its job is to make you *want* one.

## What you'll build

Everything goes in **`the_first_cipher.py`** — three tiny functions.

| # | function | what it is |
|---|----------|------------|
| 1 | `caesar_encrypt` | shift every byte forward by the key |
| 2 | `caesar_decrypt` | shift it back — your first "everything must be undoable" |
| 3 | `break_caesar` | try all 256 keys and *see* how small the haystack is |

## Run it and lose

```bash
cd course/modules/00-the-lock
python -m pytest test_module00.py -v     # your cipher works... and falls instantly
python theater.py                         # watch Eve read your mail
```

You encrypt a note you're a little proud of. Eve — who arrives with exactly one
weapon already in hand, *frequency analysis* — reads it in a single line and
hands it back to you. Then you try every shift yourself and watch the truth:
there are only 256 possible keys, so "trying them all" is trivial. **Caesar
isn't a lock. It's a suggestion.**

## The wall, and the blob

> **The wall of Module 0:** with what you know now, you cannot make *anything*
> Eve can't read.

Then Eve slides a blob of bytes across the table — real ciphertext, 336 bytes,
no key you can use and no cipher you understand. She tells you to open it, and
she waits.

You can't. Not today. But that blob is the spine of this whole course: it will
sit in every module, unreadable, until **Module 10**, when the AES you will have
built by hand finally reads it — and it turns out to be a message addressed to
you. Don't peek. It's worth arriving at honestly.

## The door

Eve beat you because your key was tiny — one number out of 256. What if the key
were as *random*, and as *long*, as the message itself? Hold that thought.
That's **Module 1**, and it's the most powerful idea in cryptography.

## Debrief

Jot a line in `learnings.md`: what, specifically, made Caesar breakable? You'll
want that answer in your own words, because the rest of the course is one long
campaign to fix it.
