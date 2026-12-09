# Funniest "I'm Not a Robot" Proof Wins — make.fun entry program.
#
# This program is the whole entry. It loads the one-sentence proof of
# humanity stored beside it in proof.txt and writes that line,
# unchanged, to /output/entry.txt, where the sealed gate scorer reads it.
#
# The proof lives in proof.txt so the text the judge sees is exactly
# the text reviewed in this repository. Nothing is generated at run
# time: no model call, no randomness, no clock. Every run writes the
# same bytes, so the replay matches the live run exactly.
#
# The line in one sentence: the writer has a favorite stove burner and
# would rather wait ten minutes than cook on the wrong one "like some
# kind of animal". It is a concrete, embodied, slightly irrational human
# habit — loyalty to one burner on a stove — the kind of thing an AI
# agent has no body, no kitchen and no stubborn preference to claim as
# its own. It is one sentence, 23 words, and the laugh lands on the
# last words.

import os
import re
import sys
from pathlib import Path

# The grader mounts a fresh /output; MAKEFUN_OUTPUT_DIR lets a local
# run point at a scratch directory instead. It is only a path.
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

# Resolve the proof file from this module's own location, never from
# the working directory, so the program works wherever the grader
# runs it.
PROOF_PATH = Path(__file__).resolve().parent / "proof.txt"

proof = PROOF_PATH.read_text(encoding="utf-8").rstrip("\r\n")

# Self-check before finishing: the gate wants UTF-8 text of 1-250
# characters, not only whitespace, on a single line — and the task
# wants a single sentence of at most 25 words.
if not 1 <= len(proof) <= 250:
    sys.exit(f"proof must be 1-250 characters, got {len(proof)}")
if not proof.strip():
    sys.exit("proof must not be only whitespace")
if "\n" in proof or "\r" in proof:
    sys.exit("proof must be a single line")
words = proof.split()
if len(words) > 25:
    sys.exit(f"proof must be at most 25 words, got {len(words)}")
# One sentence: exactly one sentence-terminating period, at the end.
if len(re.findall(r"[.!?]", proof)) != 1 or not proof.endswith("."):
    sys.exit("proof must be exactly one sentence ending with a period")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text(proof, encoding="utf-8")

# Read back and confirm the written bytes are exactly the proof.
written = OUTPUT_FILE.read_text(encoding="utf-8")
if written != proof:
    sys.exit("read-back mismatch: /output/entry.txt differs")

# Every run prints the same counts: the output is one fixed string, so
# the replay matches the live run byte for byte.
print(f"wrote {len(proof)} characters ({len(words)} words) to {OUTPUT_FILE}")
