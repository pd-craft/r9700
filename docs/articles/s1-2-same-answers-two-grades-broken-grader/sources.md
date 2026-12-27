# S1.2 number ledger

Report paths are repo-relative. Short names used below: **DET** = `docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md`; **FIRST** = `docs/findings/quality/2026-07-13-1657-27b-quality-at-depth.md`; **ORIG** and **REGR** = `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results/scores_typescript.orig.jsonl` and `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results/scores_typescript_regraded.jsonl`; **HARD** = `docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md`; **KLD** = `docs/findings/quality/2026-11-09-1825-27b-arms-kld.md`; **HIP** = `docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md`; **FT** = `docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md`; **TUNE** = `docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md`; **RUN** = `docs/findings/quality/2026-07-27-0000-runner-benchmark-unified.md`; **MAX** = `docs/findings/llamacpp/2026-07-12-0006-27b-maxctx-f16.md`; **COMBO** = `docs/findings/llamacpp/2026-07-11-1844-campaign-combo35b.md`.; **README-G** = `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/README.md`; **SCORER** = `bench/quality/score_typescript.py`.

Status: `report` = the statement stands in a cited report; `rows` = recomputed or read in committed rows; `derived` = computed here from other rows of this ledger; `setup` = a setting, date or name.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27 | date of this pass | — | `date +%F` | setup | run |
| 2 | 120 | saved answers graded twice; also "120 of 120" | MEASURED | ORIG, REGR: 120 rows each; DET §1.1 | rows | counted |
| 3 | 24–33 points (24, 33) | range of the 10 configuration means, broken grader | MEASURED | DET §1.4 table; ORIG mean of `score` by `config`: 24.0 to 32.58 | rows | recomputed |
| 4 | 67–79 points (67, 79) | the same, repaired grader | MEASURED | DET §1.4 table; REGR: 66.59 to 79.41 | rows | recomputed |
| 5 | 33 of 100 → 79 | best configuration, `un-d64-f16-rb4096`; exact 32.58 and 79.41 | MEASURED | ORIG, REGR | rows | recomputed |
| 6 | 12 | answers per configuration (6 tasks × 2 runs) | MEASURED | ORIG, REGR: 12 rows per `config`, 6 `task_id` | rows | counted |
| 7 | 10 | configurations | MEASURED | ORIG, REGR | rows | counted |
| 8 | 39 to 47 (Figure 1 title) | smallest and largest gain in points: 66.73 − 27.85 = 38.9 (`jr-d128-q8-rb2048`); 74.79 − 27.66 = 47.1 (`un-d64-f16-rb2048`) | INFERRED | difference of ORIG and REGR means | derived | recomputed |
| 9 | 64K, 128K | nominal prompt depth of the grader campaign | setup | DET header, "How to read" | setup | read |
| 10 | 1,024, 2,048, 4,096 | thinking budgets | setup | DET §1.4 labels | setup | read |
| 11 | 26 → 68, 28 → 75, 33 → 79, 24 → 68, 30 → 73, 26 → 73, 28 → 71, 27 → 72, 25 → 67, 28 → 67 | Figure 1 values: mean of 12 rows × 100, rounded half up | MEASURED | ORIG, REGR; `img/values.md` | rows | `figures.py check`, 20 of 20 match |
| 12 | nearly half | share of the score carried by the two test parts: 3.0 of 6.0 weights without the reuse part (80 answers), 3.0 of 7.0 with it (40 answers); DET says about 46% | INFERRED | `WEIGHTS` in `bench/quality/score_typescript.py`; DET §1.1 | derived | recomputed |
| 13 | 120 of 120 → 6 of 120 | answers with `objectives.tests` = 0 | MEASURED | ORIG, REGR | rows | counted |
| 14 | 120 of 120 → 3 of 120 | answers with `objectives.edge` = 0 | MEASURED | ORIG, REGR | rows | counted |
| 15 | 82 of 120, both passes | answers with `objectives.types` = 0 | MEASURED | ORIG, REGR; DET §1.1 (38 pass, 82 fail) | rows | counted |
| 16 | 85 of 120, both passes | answers with `objectives.lint` = 0 | MEASURED | ORIG, REGR; DET §1.1 | rows | counted |
| 17 | perfect on every answer in both passes | `objectives.novj` = 1.0 on 120 rows of each file | MEASURED | ORIG, REGR | rows | counted |
| 18 | 30 to 26 | broken grade at 128K, budget 2,048 → 4,096 (29.97, 25.94) | MEASURED | FIRST §(a); ORIG | rows | recomputed |
| 19 | 73 (both budgets) | repaired grade of the same two: 73.40 and 72.78 | MEASURED | DET TL;DR; REGR | rows | recomputed |
| 20 | about 15 minutes | CPU time of the second grading | MEASURED | DET §1.2, §1.5 | report | read |
| 21 | up to about 2 GiB; 785 to 2,049 MiB | peak host memory (GTT) in use by configuration; the link to vitest is the report's inference, trigger unlogged | MEASURED (memory), INFERRED (cause) | DET §1.5, §8; `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results/gpu_peaks.json` `peak_gtt_mib` 785 to 2049 | rows | read |
| 22 | 210 | answers in the next campaign, no `grade_error` | MEASURED | HARD §Results, Health line; `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/scores_typescript.jsonl`: 210 rows, 0 with `grade_error` | rows | counted |
| 23 | 15 of 120; 0 | answers with `hard_pass` true, repaired and broken | MEASURED | REGR 15, ORIG 0 | rows | counted |
| 24 | 0.1106 | first scorer, 8-bit reference against its own re-run | MEASURED | KLD §7.5; `campaigns/perf/2026-11-09-1825-27b-arms-kld/research/ws3-kld-engine-logprob-audit-2026-11-12.md` Q5; no committed score file | report | read in both |
| 25 | 0.167 | first scorer, MXFP4 model (arm d) | MEASURED | KLD §7.5; the same audit | report | read in both |
| 26 | 0.00176 (0.00072 to 0.00327) | corrected scorer, re-run of the reference, with its 95% cluster bootstrap interval over prompts | MEASURED | KLD §4, §7.5; `campaigns/perf/2026-11-09-1825-27b-arms-kld/results/forced-20261112-093746/kld-forced-final.d/kldf2-q8f.json` 0.001759 | rows | read in the JSON: 0.001759, `ci95_nats` 0.000724 and 0.003269 |
| 27 | 0.0638 | corrected scorer, MXFP4 model (arm d) | MEASURED | KLD §7.5; `campaigns/perf/2026-11-09-1825-27b-arms-kld/results/forced-20261112-093746/kld-forced-final.d/kldf2-d.json` 0.063786 | rows | read in the JSON |
| 29 | about 3% | 0.00176 / 0.0638 = 2.8% | INFERRED | rows 26, 27 | derived | recomputed |
| 30 | about 60 times; about 34 to 150 times | 0.1106 / 0.00176 = 62.8; KLD §7.5 says 60× | INFERRED | 0.1106 / 0.00176 = 62.8; across the interval 0.1106 / 0.00327 = 33.8 and 0.1106 / 0.000724 = 152.8; KLD §7.5 says 60× | derived | recomputed |
| 31 | 0.0045 | corrected distance of the 6-bit GGUF (arm q6k, UD-Q6_K) | MEASURED | KLD §2; `campaigns/perf/2026-11-09-1825-27b-arms-kld/results/forced-r3-20261113-090142/kld-forced-final.d/kldf2-q6k.json` 0.004477 | rows | read in the JSON (`join` = string, so before token ids) |
| 33 | twenty (top-20) | candidates per position the engines return | setup | KLD §7.1, §7.2 | setup | read |
| 34 | 0.000004 | vLLM re-boot, difference of the two boots' distances | MEASURED | KLD §4; `campaigns/perf/2026-11-09-1825-27b-arms-kld/results/forced-20261112-093746/kld-diffs.d/diff2-d0f-d0.json` 4e-06 | rows | read in the JSON |
| 35 | 0.0 | Radiance re-boot, the same difference | MEASURED | KLD §4; `campaigns/perf/2026-11-09-1825-27b-arms-kld/results/forced-20261112-093746/kld-diffs.d/diff2-bf-b.json` 0.0 | rows | read in the JSON |
| 36 | 128, 32, 4,096 | prompts, positions per prompt, positions in total | setup | KLD §1; JSON `n_positions` | setup | read |
| 37 | 18.5 tok/s | reported prompt speed of the discarded sweep; no model named, rows not in the repository | MEASURED (report statement) | HIP §Prefix-cache defeat | report | read |
| 38 | 0.53 s | whole request in the same sweep | MEASURED (report statement) | HIP §Prefix-cache defeat | report | read |
| 39 | about 4 | tokens processed on a repeat (`prompt_n`) | MEASURED (report statement) | HIP §Prefix-cache defeat | report | read |
| 40 | 843 | cold prompt speed, Qwen3.6-27B Q4_K_M, median of 3: 843.33 | MEASURED | `campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results/baseline-q4km-vulkan-mtp.jsonl` workload prefill (843.33, 844.03, 841.43) | rows | read in the rows |
| 41 | 806 | cold prompt speed, Qwen3.8-27B UD-Q4_K_XL, median of 3: 805.65 | MEASURED | `campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results/baseline-qwen38-q4kxl-vulkan-mtp.jsonl` workload prefill (805.65, 788.89, 805.89 → summary 805.65) | rows | read in the rows |
| 42 | 8.70; 8.91 | whole request, median of 3 `wall_s`: 8.6988; 8.9098 | MEASURED | the same two files | report | recomputed |
| 43 | 6,431; 6,432; about 6,400 | prompt tokens processed, median of 3 `timings.prompt_n`; its own median, so 6,431 / 7.62 = 844 beside the median speed 843 | MEASURED | the same two files (6,429, 6,434, 6,431; 6,432 three times) | report | read in the rows |
| 44 | about 45 times; about 44 and 46 times | cold against repeated prompt, server prompt speed on both sides | INFERRED | rows 37, 40, 41: 805.65 / 18.5 = 43.5, 843.33 / 18.5 = 45.6; HIP says 45×; one operand has no committed row | derived | recomputed |
| 45 | 2.4 times | prefill inflation of identical prompts from the second request | MEASURED (report statement) | COMBO §Methodology; `docs/guides/GUIDE.md` Measurement rules | report | read |
| 46 | 8,192 | token limit per reply | setup | FT §Truncation | setup | read |
| 47 | three replies | runaways with `truncated_thinking` false, two of one fine-tune | MEASURED | FT §Truncation | report | read |
| 49 | 4 of 5 runs, four translations, six checks | ThinkingCap overwrote working `hu.ts` values with all six named gates green | MEASURED | RUN §4.2, §4.5 item 3 (CORRECTED 2026-11-23, was "seven") | report | read |
| 50 | 48K, 64K | smallest and largest recorded window with a 16-bit cache (49,152 and 65,536) | MEASURED | MAX Results; `campaigns/perf/2026-07-12-0006-27b-maxctx-f16/results/results.jsonl` | rows | read in the rows |
| 51 | 55K to 59K; 54.9K, 58.8K | the formula's limit for a 16-bit cache, 30 and 31 GiB budget | INFERRED | MAX §Ceiling vs formula | derived | read |
| 52 | 200K, 31 s | window that loaded and its load time | MEASURED (banner statement, no committed row) | MAX correction banner | report | read |
| 53 | 3.4 to 3.6 | 200 / 58.8 = 3.40 | INFERRED | rows 51, 52: 200 / 58.8 = 3.40, 200 / 54.9 = 3.64 | derived | recomputed |
| 54 | 65,019; about 65,000 | estimated size of the 64K test prompt | INFERRED (characters per token) | COMBO Results, FAILED note | derived | read |
| 55 | 65,536 | server window | setup | COMBO header | setup | read |
| 56 | around 500 | 65,536 − 65,019 = 517 | INFERRED | rows 54, 55 | derived | recomputed |
| 57 | eight configurations | all failed at `cr64000`, "no tokens received"; overflow is the inferred cause | MEASURED (failure) | `campaigns/perf/2026-07-11-1833-starter-baseline/results/2026-07-11-1844-campaign-combo35b/results.jsonl` label `cr64000`: 8 aggregate rows, 16 request rows, all errors | rows | counted |
| 58 | 363.0, 505.0, 758.2; 542.1 | old harness block, per run and mean | MEASURED | RUN §3.2 (table only, no public rows) | report | mean recomputed 542.07 |
| 59 | 224.3, 485.2, 245.3; 318.3 | new harness, first block | MEASURED | RUN §3.2 (table only, no public rows) | report | mean recomputed 318.27 |
| 60 | 252.7, 699.4, failed; 699 | new harness, second block, per run; no mean is printed because the third run failed (after 747.5 s in the report, not printed) | MEASURED | RUN §3.2 (table only, no public rows) | report | read |
| 61 | 41% (less time) | (542.07 − 318.27) / 542.07 = 41.3% less time; three finished runs on each side | INFERRED | rows 58, 59 | derived | recomputed |
| 64 | about 61 | runs per version to resolve the pooled gap at 80% power | INFERRED | RUN §3.5 | report | read |
| 65 | first attempt; four | attempts in the old harness's block: range 1 to 4, and the run with four is the slowest (758.2 s); all three finished | MEASURED | RUN §3.2 (range), §3.5 (deep-retry table) | report | read |
| 66 | 0.6; 0.8 | sampling temperature of the runner benchmark; the old harness raised it to 0.8 from the third attempt | setup | RUN §2.1, §2.2, §3.5 | setup | read |
| 67 | 2026-07-11, 2026-07-12, 2026-07-13, 2026-07-14, 2026-07-27, 2026-09-10, 2026-11-12, 2026-11-13 | dates of the runs and gradings | — | headers of the reports above | setup | read |
| 68 | 27B-A3B, 35B-A3B, b9950, b11448, 1.11.0, 3.8-27B, 3.6-27B | model and build names | setup | headers of COMBO, FT, KLD; RUN §2.1 | setup | read |
| 69 | 12 tasks | tasks in the fine-tune comparison, 1 run each | setup | FT §Methodology | setup | read |
| 70 | Appendix B, all cells | mean of 12 `score` × 100 and count of `hard_pass` by `config`, broken and repaired | MEASURED | ORIG, REGR | rows | recomputed for every row |
| 71 | Appendix C table, all cells (+11%, −28% included) | succeeded, mean, population SD and shift for two models with two blocks on the new harness, all 12 runs finished | MEASURED; the shift INFERRED | RUN §3.2, §3.4 (σ relabelled population SD, CORRECTED 2026-11-23) | report | means and shifts recomputed from the per-run times: 213.4, 237.1, +11.1%; 281.2, 201.7, −28.3% |
| 72 | 3.8 to 4.3; 3.9 to 4.6 (out of 5) | blind language-model judge, lowest and highest configuration mean per criterion: design 3.83 to 4.25, clarity 3.92 to 4.58 | MEASURED (judge scores) | `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results/judge_scores.jsonl`, mean of `design` and of `clarity` by `config`; the judge was untouched by the fault, DET §1.3 | rows | recomputed |
| 73 | 81 of 120 | answers with `objectives.tests` = 1, repaired | MEASURED | REGR | rows | counted |
| 74 | 110 of 120 | answers with `objectives.edge` = 1, repaired | MEASURED | REGR | rows | counted |
| 75 | 38 of 120, 35 of 120 | answers with `types` = 1 and `lint` = 1; every other value is 0, so the July grader scored both as pass or fail | MEASURED | REGR; DET §1.1, §8 | rows | counted |
| 76 | 100, 36, 0 points; 1.0, 0.36, 0.0 | self-test scores of the good, mediocre and bad stored solution with working tests, July grader (types and style pass or fail) | MEASURED (report statement) | README-G §3 | report | read; the self-test was not run for this article |
| 77 | 57, 14, 0 points | the same with both test parts at zero, July grader: (7 − 3) / 7 = 0.571; (2.5 − 1.5) / 7 = 0.143; 0 | INFERRED | row 76 and `WEIGHTS` in SCORER, the same values as in July (tests 1.5, edge 1.5, total 7 with reuse); the mediocre solution's 2.5 of 7 points are its own tests 1.5, test names 0.5 and no old library 0.5, with types and style at 0 on the July pass-or-fail scale, read from `bench/quality/ts-harness/fixtures/count-words-mediocre/` | derived | recomputed; no run with the test step disabled is known |
| 78 | 90; 30 and 80; 20 (0.9; 0.3 and 0.8; 0.2) | levels the self-test demands, besides `hard_pass` for the good solution only and the order good > mediocre > bad | setup | SCORER, `selftest` branch | setup | read in the code |
| 79 | 3 of 7 | weight of the two test parts when a task has the reuse part | setup | `WEIGHTS` in SCORER | setup | read |
| 80 | inside their range | repaired best configuration 79 against reference averages of 74, 85 and 95; the references were graded with working tests, one answer each without extended thinking, and not at the same context depth | MEASURED; the depth caveat from HARD | DET TL;DR, §2, §8; HARD Summary, caveat 2; `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/eval-design.md` §5 | report | read |
| 81 | about 40% | corrected floor against the 6-bit distance: 0.001759 / 0.004477 = 39.3%; the paired difference is resolved, +0.0027 (0.0018 to 0.0038) | INFERRED | rows 26, 31; KLD §1 for the paired difference | derived | recomputed |
| 82 | 7.62; 7.98 | prompt reading time, median of 3 `timings.prompt_ms` / 1,000: 7.6234; 7.9836 | MEASURED | the two files of rows 40 and 41 | rows | read in the rows |
| 83 | 16 of 65 | blocks of Qwen3.6-27B whose cache grows with each token; 48 others keep a fixed state | MEASURED (model file) | MAX correction banner | report | read |
| 86 | 102 seconds, 128; 483.5, 381.4; five per version | pooled difference over finished runs and its standard error (483.5 − 381.4 = 102.1; SE 128.1; t = 0.80). Old side: the three runs of row 58 and two iterations the report calls salvaged and does not describe. New side: the five finished runs of rows 59 and 60, the failed run excluded | INFERRED | RUN §3.5; §2.2 for the salvaged iterations | report | difference recomputed; the new side's mean recomputed from its five runs, 381.4; the old side's mean cannot be recomputed |
| 87 | 1.0 (temperature) | sampling temperature of the fine-tune comparison, called a bug in the later report | setup | FT §Results; TUNE Legend | setup | read |
| 88 | 71.5; 71.49 | repaired mean of `un-d128-q8-rb2048`; Figure 1 prints 71 | MEASURED | REGR | rows | recomputed: 0.71492 |
| 91 | 95%, 80% | level of the bootstrap interval; statistical power behind the 61 runs | setup | KLD §7.2; RUN §3.5 | setup | read |
| 92 | 2.2, 7.3, 7.5, 3.2, 3.4, 3.5, 4.2, 4.5, 8.2 | section numbers of the cited reports in Sources | — | the reports' headings | setup | read |
| 93 | 28% (less time) | second block of the unsloth 35B-A3B `UD-Q5_K_M` build against its first, same harness, all six runs finished: (281.17 − 201.70) / 281.17 = 28.3% | INFERRED | RUN §3.2 per-run times (395.2, 227.4, 220.9; 157.8, 201.2, 246.1); §3.4 prints −28% | derived | recomputed |
| 94 | 8-bit in three runs, 16-bit in two | KV cache of the five ThinkingCap samples; the overwrite occurred in two of three at q8_0 and in both at f16 | setup | RUN §3.1, §4.2 | setup | read |
| 95 | 128K, 130K (window) | server window and KV cache type of the two cold runs: ctx128k, f16; ctx130k, q8 | setup | `note` field of the meta rows in the two files of rows 40 and 41 | setup | read |
| 96 | two attempts (per run, on average); first attempt | attempts per run in the two blocks of the unsloth 35B-A3B `UD-Q5_K_M` build: 2.00 (range 1–3) and 1.00 (all on the first attempt) | MEASURED | RUN §3.2 table, the two `unsloth/35B-A3B-UD-Q5_K_M` rows | report | read in the report |
| 97 | 73.4; 74.0; 11 answers; 8,192 | `un-d128-f16-rb2048`, repaired: 73.40 over all 12 answers; 74.01 without the cut one, averaged per task and then over the six tasks (the plain mean of the 11 is 76.3). The cut answer is `expr-eval`, rep 1, score 0.417 | MEASURED; which rep was cut is INFERRED | REGR; DET §3.2 (one rep with 8,193 answer tokens, `finish_reason: length`; the rep is taken as the one whose own tests score 0); `campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results/summary_by_task.json` (`cap_hit_pct` 50 for this pair) | rows | recomputed |

Row numbers 28, 32, 48, 62, 63, 84, 85, 89 and 90 are not used: the numbers left the article in a revision.
