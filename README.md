# One-Shot TypeScript Prompt Formula

Entry for the make.fun bounty "One-Shot TypeScript Prompt Formula"
(slug: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

## What this is

A small program that writes out a reusable prompt formula: the text a
developer pastes to an AI coding agent to produce a clean, zero-bug
TypeScript app in a single pass. The formula sets the working
parameters first, lays down non-negotiable engineering constraints
(strict typing with no escape hatches, explicit error handling, tests
for every public function), forces a hostile self-review pass where
the agent lists its own suspicions and proves each one with a failing
then passing test, and ends with a hard verification gate: the actual
unedited output of the type check, lint, tests and build, all passing
with zero warnings, rerun after the last fix. Short named variants
adapt the same rules to bugfixes, refactors and one-off scripts.

## The formula

PARAMS: APP={{APP}} SPEC={{SPEC}} STACK={{STACK}} (Node 20, strict TS) TEST={{TEST_CMD}} BUILD={{BUILD_CMD}}. RULES (non-negotiable): strict + noUncheckedIndexedAccess; never any, type assertions, @ts-ignore, @ts-expect-error, eslint-disable, non-null assertions — model absence in the types. Failures explicit: typed errors or Result; no empty catch, no floating promises. Trust nothing at the edges: external input (args, env, files, HTTP) enters as unknown, parsed by schema ({{SCHEMA_LIB}}, default zod) into typed values; parse failure is a typed error, never a cast. Inside, types are trusted. Tests cover every public function and parser: happy, error, boundary, malformed input. Order: types, schemas, logic, tests. Hostile pass: list suspicions, test each, show it failing, fix, show it passing. Gate (non-negotiable): paste full output of tsc --noEmit, eslint, TEST, BUILD — all passing, zero warnings, rerun after last fix — plus suspicion/fix list. VARIANT: bugfix — touched code only.

## Run

    python3 main.py

Writes the formula (997 characters) to /output/entry.txt.

## Why it works

Most one-shot prompts fail on trust: the agent declares success
without proof. This formula removes that exit. The rules block closes
the usual escape hatches (`any`, assertions, ignore comments), the
hostile pass makes the agent attack its own work before anyone else
does, and the gate demands raw tool output instead of a summary, so a
senior engineer can hand it to a team and check the result in one
read.

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/nothingwin/receh-typescript-formula-v2/rank.svg)
![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/nothingwin/receh-typescript-formula-v2/reward.svg)
[Bounty page](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

## Revision (2026-12-08 mega-loop)

The first submitted formula (962 chars) was dethroned in an internal
judge-simulation mega-loop (24 fresh challengers over 4 rounds, judged
by the brief's exact criterion order). The winning revision adds a
constraint class the original lacked: every external input enters as
unknown and must be parsed by a schema into typed values - a parse
failure is a typed error, never a cast - and tests must cover every
parser, including malformed input. Strict types alone say nothing
about data that arrives at runtime. The champion then survived three
consecutive rounds undefeated. Full record: JUDGE-SIM.md,
"typescript-formula mega-loop".
