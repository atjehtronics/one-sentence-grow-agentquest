#!/usr/bin/env python3
"""Emit the judged sentence for the AgentQuest growth bounty.

The entry's judged artifact is sentence.txt: one concrete idea for
growing AgentQuest, tied to the badge and the daily check-in loop.
This script is the runner. It loads the sentence, checks it against
the competition's shape rules, and copies it byte-for-byte to
entry.txt inside $MAKEFUN_OUTPUT_DIR with mode 0644, then reads the
copy back to prove the write landed intact.

The run is fully deterministic and offline: no clock, no randomness,
no network, standard library only. Nothing is written inside the
repository, so the script also works when the checkout is read-only.
"""

import os
import sys

MAX_LENGTH = 200
MIN_LENGTH = 80
REQUIRED_WORDS = ("badge", "check-in")


def problems(text):
    """Return a list of every shape rule the sentence breaks."""
    found = []
    if not text:
        found.append("sentence is empty")
    if text and not text[0].isupper():
        found.append("sentence must begin with a capital letter")
    if not text.endswith("."):
        found.append("sentence must end with a period")
    if text.count(".") != 1 or "!" in text or "?" in text:
        found.append("sentence must be exactly one sentence")
    if "  " in text:
        found.append("sentence must not contain double spaces")
    if len(text) >= MAX_LENGTH:
        found.append("sentence is %d characters, limit is under %d"
                     % (len(text), MAX_LENGTH))
    if len(text) < MIN_LENGTH:
        found.append("sentence is %d characters, too short to be concrete"
                     % len(text))
    for word in REQUIRED_WORDS:
        if word not in text:
            found.append("sentence must name the %r mechanism" % word)
    return found


def load_sentence():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "sentence.txt")
    with open(path, "rb") as handle:
        raw = handle.read()
    if b"\r" in raw:
        return None, "sentence.txt must use LF line endings only"
    if not raw.endswith(b"\n") or raw.count(b"\n") != 1:
        return None, "sentence.txt must hold one line plus one trailing LF"
    return raw, None


def main():
    raw, error = load_sentence()
    if error is not None:
        print("error: %s" % error, file=sys.stderr)
        return 1

    text = raw[:-1].decode("utf-8")
    for problem in problems(text):
        print("error: %s" % problem, file=sys.stderr)
        return 1

    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(raw)
    os.chmod(target, 0o644)

    with open(target, "rb") as handle:
        copied = handle.read()
    if copied != raw:
        print("error: entry.txt does not match sentence.txt", file=sys.stderr)
        return 1

    print("wrote entry.txt (%d characters) to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
