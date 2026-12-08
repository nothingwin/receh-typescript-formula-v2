#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula - make.fun entry.

Running this program writes a reusable prompt formula to
/output/entry.txt. The formula is the text a developer pastes to an
AI coding agent so the agent produces a clean, zero-bug TypeScript
app in a single pass: parameters first, non-negotiable engineering
rules, schema validation of every external input at the boundary, a
hostile self-review pass, and a hard verification gate the agent
must clear before it may call the app shipped.

Revision (mega-loop winner, 2026-12-08): the formula now treats
runtime input as untrusted until a schema parses it into typed
values - strict types alone say nothing about data that arrives
at runtime. See JUDGE-SIM.md "typescript-formula mega-loop".
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"

# The formula is assembled from its natural segments so each rule
# block stays readable and editable on its own line here, while the
# emitted entry is one continuous line of text.
SEGMENTS = [
    "PARAMS: APP={{APP}} SPEC={{SPEC}} STACK={{STACK}} (Node 20, strict TS) TEST={{TEST_CMD}} BUILD={{BUILD_CMD}}.",
    "RULES (non-negotiable): strict + noUncheckedIndexedAccess; never any, type assertions, @ts-ignore, @ts-expect-error, eslint-disable, non-null assertions \u2014 model absence in the types.",
    "Failures explicit: typed errors or Result; no empty catch, no floating promises.",
    "Trust nothing at the edges: external input (args, env, files, HTTP) enters as unknown, parsed by schema ({{SCHEMA_LIB}}, default zod) into typed values; parse failure is a typed error, never a cast.",
    "Inside, types are trusted.",
    "Tests cover every public function and parser: happy, error, boundary, malformed input.",
    "Order: types, schemas, logic, tests.",
    "Hostile pass: list suspicions, test each, show it failing, fix, show it passing.",
    "Gate (non-negotiable): paste full output of tsc --noEmit, eslint, TEST, BUILD \u2014 all passing, zero warnings, rerun after last fix \u2014 plus suspicion/fix list.",
    "VARIANT: bugfix \u2014 touched code only.",
]


def build_formula():
    """Join the segments into the single-line entry text."""
    return " ".join(SEGMENTS)


def main():
    text = build_formula()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {target}")


if __name__ == "__main__":
    main()
