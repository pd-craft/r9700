# TypeScript quality harness

Tasks and configuration for grading model-written TypeScript with `tsc`, `eslint` and `vitest`. The driver is
[`../run_capture.sh`](../run_capture.sh).

| Path | Content |
|---|---|
| `tasks/` | one directory per task: specification, rules, hidden tests |
| `lib/` | shared utilities a solution should reuse |
| `fixtures/` | known good, mediocre and bad solutions for the grader's self-test |
| `corpus/` | filler code for long prompts: 545 files of the author's own TypeScript application |
