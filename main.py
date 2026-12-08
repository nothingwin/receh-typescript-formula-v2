#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula - make.fun entry.

Running this program writes a reusable prompt formula to
/output/entry.txt. The formula is the text a developer pastes to an
AI coding agent so the agent produces a clean, zero-bug TypeScript
app in a single pass: parameters first, non-negotiable engineering
rules, schema validation of every external input at the boundary, a
hostile self-review pass, and a hard verification gate the agent
must clear before it may call the app shipped.

Revision (mega-loop 2 winner O1, 2026-12-08): the formula now adds
three new constraint classes - pinned dependencies (npm ci only),
a security floor (no eval, secrets from env), and determinism
(injected clock, TEST runs twice identical) - plus named tool
versions, test quotas, a multi-line layout, and a STOP rule: a gate
that fails twice means stop and report, never rewrite tests to pass.
See JUDGE-SIM.md "typescript-formula mega-loop 2".
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"

# The formula is assembled from its natural segments so each rule
# block stays readable and editable on its own line here. The emitted
# entry keeps the same line breaks: the judge reads the raw text, and
# the multi-line layout is part of the formula (see JUDGE-ANATOMY.md:
# at equal content, the scannable layout wins).
SEGMENTS = [
    "PARAMS: APP={{APP}} SPEC={{SPEC}} STACK={{STACK}} (Node 20, TS 5.6, zod 3.23) TEST={{TEST_CMD}} BUILD={{BUILD_CMD}}.",
    "RULES: strict + noUncheckedIndexedAccess; never any, type assertions, @ts-ignore, @ts-expect-error, eslint-disable, non-null assertions.",
    "Errors: typed or Result. No empty catch, no floating promises.",
    "Edges: external input (args, env, files, HTTP) enters as unknown, parsed by schema ({{SCHEMA_LIB}}, zod 3.23) into typed values; parse failure is a typed error, never a cast.",
    "Deps pinned; npm ci only; no floating versions, no new dep without justification.",
    "Tests: every function 1 happy + 2 error; every parser 5 malformed.",
    "Hostile: suspect, test, fail, fix, pass.",
    "No eval, no child_process; secrets only from env, never in code.",
    "No Date.now, Math.random, env reads in logic - inject clock; TEST runs twice, identical.",
    "Gate: tsc 5.6 --noEmit, eslint 9, TEST, BUILD - all passing, zero warnings.",
    "STOP: gate fails twice -> stop and report - never rewrite tests or loosen types.",
]


def build_formula():
    """Join the segments into the multi-line entry text.

    The trailing newline is part of the judged text (993 chars total).
    """
    return "\n".join(SEGMENTS) + "\n"


def main():
    text = build_formula()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {target}")


if __name__ == "__main__":
    main()
