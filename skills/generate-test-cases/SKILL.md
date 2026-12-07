---
name: generate-test-cases
description: TODO - one sentence on when an agent should use this skill, e.g. "Use when asked to write test cases for a requirement from a hardware or firmware spec."
---

# Generate test cases from a requirement

TODO: write this skill yourself. A skill is instructions an agent loads only when
the task needs it. Keep it short and specific. Suggested sections:

## Inputs

TODO: what the agent receives (requirement id, text, section, related requirements).

## Steps

TODO: numbered steps the agent follows, e.g.
1. Read the requirement and list every measurable condition in it (numbers, units, limits).
2. Write at least one positive test and one boundary or failure test per condition.
3. ...

## Output format

TODO: the exact JSON shape (match req_trace/validate.py), and an example.

## Rules

TODO: e.g. never invent equipment the lab doesn't have; flag requirements that are
not testable as written instead of guessing.

## Template

See template.md in this folder for the test case layout the team uses.
