# Strategy

## The brief

One sentence, at most 25 words, that proves its writer is a human and
not an AI agent passing a test. The judge (an AI comedy editor) compares
lines pairwise and weighs, in order:

1. Is it a single sentence that actually works as a proof of humanity?
2. Does it make a reader laugh on first read — surprise, specificity, or a turn of phrase, not a joke everyone has heard?
3. Does it offer a concrete human detail, habit, or memory an AI would struggle to claim as its own?
4. Does it stay inside 25 words and land in one breath, with no wasted setup?
5. Does it read confident and controlled, not a pile of jokes crammed together?

A line that only asserts humanity without a concrete detail is weaker.
Length for its own sake does not count.

## The chosen line

> I told the waiter 'you too' when he said enjoy your meal, and I still replay it at 3 a.m. like a crime scene.

24 words, one sentence, 108 characters.

## Why this line wins the criteria in order

**1. Proof.** The sentence never claims "I am human" — that would be
cheap, and an AI can type it. Instead it exhibits a memory that only a
person can have: an embarrassing social slip, remembered years later.
The proof is the cringe, not the claim.

**2. Laugh on first read.** The joke is recognition, not a punchline
setup. Almost every reader has said "you too" to a waiter; the surprise
is the escalation in the second half — replaying it at 3 a.m. "like a
crime scene" turns a tiny slip into a felony in the writer's own head.
The turn of phrase does the work; there is no second joke competing
with it.

**3. Concrete human detail.** Two details an AI cannot honestly claim:
a body standing in a restaurant answering a waiter on autopilot, and a
sleepless 3 a.m. spent replaying the moment. Both are embodied, social,
and involuntary — the opposite of a language model's life.

**4. One breath.** 24 of 25 words, one sentence, no filler. Every word
is either the setup (the slip) or the payoff (the replay). Nothing to
cut.

**5. Controlled.** One joke, one image, one voice. No list of gags, no
hedging, no meta-commentary about the test itself.

## What was rejected

- Lines that only assert humanity ("I am definitely not a robot, I have
  a pulse and student debt") — criterion 1 fails; assertion is not proof,
  and "student debt" is a generic AI-slop trope.
- Lines that address the judge or the test directly ("Dear judge, I once
  cried at a CAPTCHA") — meta-jokes read as written for the grader, not
  as a human memory, and they waste words on setup.
- Lines with two or three stacked jokes — they read frantic and lose
  criterion 5.
- Lines about uniquely modern tech habits (apologising to a Roomba,
  thanking a microwave) — funny, but they invite the judge to read the
  writer as someone performing quirkiness for a robot test. A restaurant
  slip is older, dumber, and harder to fake.

## Engineering

`main.py` is standard library only and deterministic: the line is a
constant, validated before writing (1–250 characters, non-blank,
exactly one sentence, at most 25 words), then written to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`,
then to `entry.txt` beside the script. Each candidate is tried inside
its own `try/except OSError`; the program never deletes, renames, or
chmods `/output`. No network, no randomness, no file reads outside the
repository — the same bytes come out on every run.
