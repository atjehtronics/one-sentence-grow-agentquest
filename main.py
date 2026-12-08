#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty.
The judged artifact is sentence.txt: a single concrete growth idea
tied to the badge and the daily check-in loop -- a weekly
streak-freeze badge that forgives one missed daily check-in, so a
single busy day can never break a streak and every check-in feels
worth protecting.

This program is the one-shot runner: it reads sentence.txt from its own
directory, validates it (exactly one sentence, under 200 characters, LF
only), and writes identical bytes to entry.txt in $MAKEFUN_OUTPUT_DIR
(mode 0644).

Deterministic: two runs produce byte-identical output. No clock, no
randomness, no network, stdlib only. It writes nothing into the
repository directory, so it runs cleanly against a read-only repo.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SENTENCE_PATH = os.path.join(HERE, "sentence.txt")

MAX_CHARS = 200


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    return 1


def main():
    with open(SENTENCE_PATH, "rb") as fh:
        data = fh.read()

    # LF only: a single CR anywhere fails the run.
    if b"\r" in data:
        return fail("sentence.txt contains CR characters (must be LF only)")

    # The file holds the sentence plus one trailing newline.
    if not data.endswith(b"\n") or data.count(b"\n") != 1:
        return fail("sentence.txt must be one line ending in a single LF")

    text = data[:-1].decode("utf-8")

    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation anywhere.
    if not text.endswith("."):
        return fail("sentence.txt must end with a period")
    if text.count(".") != 1:
        return fail("sentence.txt must contain exactly one sentence")
    if "!" in text or "?" in text:
        return fail("sentence.txt must contain exactly one sentence")

    # A growth idea is one clear sentence: it starts with a capital
    # letter and ends with a single period.
    if not text[0].isupper():
        return fail("sentence.txt must start with a capital letter")
    if "  " in text:
        return fail("sentence.txt must not contain double spaces")

    # Under 200 characters, so the line is short enough to remember,
    # and long enough to be a concrete mechanism, not a slogan.
    if len(text) >= MAX_CHARS:
        return fail("sentence is %d characters, must be under %d"
                    % (len(text), MAX_CHARS))
    if len(text) < 80:
        return fail("sentence is %d characters, too short to be concrete"
                    % len(text))

    # The idea must name the badge mechanism it grows AND the loop it
    # protects: a streak-freeze badge that forgives a missed check-in.
    for needle in ("badge", "check-in"):
        if needle not in text:
            return fail("sentence.txt does not contain %r" % needle)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(data)
    os.chmod(out_path, 0o644)

    # Read back and confirm the judged artifact is byte-identical to the
    # sentence; a partial write must fail the run, not ship silently.
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        return fail("entry.txt differs from sentence.txt after writing")

    print("sentence.txt: %d characters, entry.txt written to %s"
          % (len(text), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
