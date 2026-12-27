# S1.4 number ledger

Report paths are repo-relative. Short names: **REC** = `docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-recommendation.md`; **HARD** = `docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md`; **DIG** = `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/summary.md`, table "Per-cell aggregates"; **SCO** = `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/scores_typescript.jsonl`; **RAD** = `docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md`; **T1** = `campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/radiance-real-32k/results.jsonl`; **T2** = the four `results.jsonl` under `campaigns/perf/2026-09-12-1330-depth-curve-mtp/results/radiance-r4d-mtp8/`; **L1** = `campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/llamacpp-mtp-real/results.jsonl`; **L2** = the four `results.jsonl` under `campaigns/perf/2026-09-12-1330-depth-curve-mtp/results/llamacpp-mtp/`; **T3** = `campaigns/perf/2026-09-12-1330-depth-curve-mtp/results/t1-radiance-r4d-mtp8/results.jsonl`; **HIP** = `docs/findings/hipfire/2026-09-10-0100-hipfire-bench-rocm713-final.md`; **HR** = `campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results/`; **SUB** = `docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md`; **GEM** = `docs/findings/quality/2026-07-19-0000-ornith-vs-gemma.md`; **BC** = `docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md`; **ALT** = `docs/research/vllm/2026-11-04-1702-qwen35-35b-a3b-radiance-config-alternatives.md`; **CTX** = `docs/findings/llamacpp/2026-07-12-0006-27b-maxctx-f16.md`; **RUN** = `docs/findings/quality/2026-07-27-0000-runner-benchmark-unified.md`.

Status: `quotable` = checked before this article was written; `rows` = recomputed or read in committed rows; `report` = the statement stands in a cited report; `derived` = computed here; `article` = printed by another article of this site; `setup` = a setting, date or name.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27 | date of this pass | — | `date +%F` | setup | run |
| 2 | 2.6 to 3.7 times; 3.7 | writing speed of the 35B against the two 27B files; 3.7 is against Q6_K | INFERRED | DIG `decode t/s`: 120.1 / 46.1 = 2.605; 120.1 / 32.6 = 3.684 | quotable | recomputed |
| 3 | 1.6 to 2.2 times; 2.2 | time to a full answer, same setups; 2.2 is against Q6_K | INFERRED | DIG `full s`: 156.9 / 96.2 = 1.631; 212.6 / 96.2 = 2.210 | quotable | recomputed; REC Config 3, CORRECTED 2026-11-23 |
| 4 | four months | July 2026 to 2026-11-23 | — | REC header and marker | report | read |
| 5 | 85 notes in 21 files; 80 in 17 | occurrences of `CORRECTED 2026-11-23`; the second pair in `docs/findings` only | MEASURED | `docs/findings`, `docs/research`, `docs/guides` | rows | `grep` as printed under Reproduce |
| 6 | 46.1, 32.6, 120.1 tok/s | Figure 1, writing speed; rounded in the text to 33 and 120 | MEASURED | DIG rows `un-d128-f16-rb4096`, `q6-d128-q8-rb4096`, `a3b-d128-f16-rb16384` | rows | `figures.py check` |
| 7 | 156.9, 212.6, 96.2 s | Figure 1, time to a full answer; rounded to 213 and 96 | MEASURED | the same rows | rows | `figures.py check` |
| 8 | about 133K tokens; 84K | prompt of four tasks (132,715 to 132,796) and of the fifth (84,425) | INFERRED | `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/summary_by_task.json`, `total_tok` − `think_tok` − `answer_tok`; REC and HARD, CORRECTED 2026-12-27; S3.1 article | derived | read; the fact check recomputed two tasks |
| 9 | 4,096; 16,384 | thinking budgets | setup | DIG `budget` | setup | read |
| 10 | about 8,500; about 3,700; 8,541, 3,666, 4,095 | thinking tokens per answer, 35B at 16,384, Q6_K, Q4_K_M | MEASURED | DIG `think tok` | rows | read |
| 11 | 2.6 and 3.5 times | lead in waiting time with 4,096 on both sides | INFERRED | 156.9 / 60.9 = 2.576; 212.6 / 60.9 = 3.491; DIG row `a3b-d128-f16-rb4096` | derived | recomputed; HARD prints the same range |
| 12 | 183 s; 182.7; 60.9 | three answers of the 35B, small budget | INFERRED | 3 × 60.9 | derived | recomputed; REC Config 3 |
| 13 | 289 s; 288.6 | three answers, large budget | INFERRED | 3 × 96.2 | derived | recomputed; REC Config 3 |
| 14 | 0.6; 0.3 | temperatures | setup | HARD Axis 3 | setup | read |
| 15 | −8.3, t = −4.11 | 35B at 0.3 against 27B Q4_K_M | INFERRED | SCO: per-task means, paired over 5 tasks: −8.32, −4.11 | rows | recomputed |
| 16 | −7.5, t = −2.60 | 35B at 0.3 against 35B at 0.6 | INFERRED | SCO: −7.52, −2.60 | rows | recomputed |
| 17 | 2.78 | critical value, two-sided 5%, 4 degrees of freedom (2.776) | — | HARD Axis 3 box | report | read |
| 19 | 59.7; 33.9 | first test, vllm-radiance, means of 2 (table in the story) | MEASURED | T1 `radiance-full-c1` 59.705, `radiance-full-real32k` 33.895 | rows | `rowstat.py` |
| 20 | 37.5, 41.2, 35.7, 43.8; 37.53, 43.82 | Figure 2, second test, vllm-radiance, means of 3 | MEASURED | T2 `cr8000` to `cr32000` | rows | `rowstat.py`, `figures.py check` |
| 21 | 8K, 12K, 20K, 32K; 2K; 10K | prompt sizes, nominal (8,161 to 32,428 tokens); 2K = 2,048 in BC | setup | T1, T2, L2 `prompt_tokens`; BC; ALT | setup | read |
| 22 | 28.2; 30.0 | llama.cpp without a draft head in the benchmark tool, 32K and 2K prompts | MEASURED | RAD findings 15, 16, 19; BC rows 32768 / 2048 and 2048 / 512, b10909 Vulkan | report | read |
| 23 | 98K | depth of the later comparison | setup | S4.2 article | article | read |
| 24 | 47.1, 49.1; 57.4, 56.1, 49.3, 49.0; 57.43, 49.05; 47, 57 | llama.cpp, first test means of 2 (table in the story), second test means of 3 (Figure 2); rounded in the text | MEASURED | L1 `llamacpp-mtp-c1` 47.05, `llamacpp-mtp-real32k` 49.14; L2 `cr8000` 57.43, `cr12000` 56.07, `cr20000` 49.30, `cr32000` 49.05 | rows | `rowstat.py`, `figures.py check` |
| 25 | 1.4 times; 1.7 times | llama.cpp against hipfire without and with drafter | INFERRED | 858.35 / 615.3 = 1.395; 858.35 / 497.1 = 1.727 | quotable | recomputed |
| 26 | 858; 615; 497 (858.35, 615.3, 497.1) | Figure 3, medians, tok/s; 3 requests each, except hipfire without the drafter: 6 requests in two passes of 3 (the report's n=3 is the first pass; each pass and all six: 615.3) | MEASURED | HR `baseline-qwen38-noreason.jsonl`, `hipfire-mq4pro-dflash-off.jsonl`, `hipfire-mq4pro-dflash-on.jsonl`, `kind=run`, `workload=prefill` | rows | six rows read: 613.2, 615.3, 618.0 and 615.3, 614.6, 615.6; `figures.py check` |
| 27 | about 6,400 tokens; 6.4K | prompt of Figure 3 | MEASURED | the same rows, 6,431 to 6,435 | rows | read |
| 29 | about 8 tok/s; 8.1 | ROCm, first 12K of a 32K prompt | MEASURED | SUB finding 7 | report | read |
| 30 | 756 tok/s | Vulkan, 32K prompt | MEASURED | SUB table | report | read |
| 31 | 92 times; 93 | the report's figure; 756 / 8.1 = 93.3 with its rounded values; GEM: "did NOT hold" | INFERRED | SUB finding 7; GEM, Gemma section | quotable (only with the later runs) | read; SUB has no correction marker (grep, 2026-12-27) |
| 32 | 25 minutes | length of the stopped run | MEASURED | SUB table | report | read |
| 33 | about 650, falling to 200; about 140K | Gemma 4 31B on ROCm | MEASURED | GEM, Gemma section | quotable | read |
| 34 | 952 against 872 | cold 32K prompt, ROCm and Vulkan, r=1; exact 952.1, 872.4 | MEASURED | BC, row 32768 / 2048 and Methodology | report | read |
| 35 | about 200 tok/s | the goal of the search | setup | ALT Summary | report | read |
| 36 | about 220; 219.8 | `keptn/ornith-1.5-35b-a3b-w4a8` on native Radiance at 10K | MEASURED | ALT correction note; S5.4 article | report | read; correction 17:46 against 17:02 |
| 37 | 1,456 s; 1,361, 1,371 and 1,405 s; 1,554 s | run times of the coding-agent benchmark; the last is the second run of the sixth model | MEASURED | RUN §3.1 and the table of the two samples | report | read |
| 58 | 7% at most; 7% | lead of the fastest run over the sixth model's first run; difference of that model's two runs | INFERRED | 1,456 / 1,361 = 1.070; 1,554 / 1,456 = 1.067 | derived | recomputed; RUN: ±7% on wall time |
| 38 | 23 notes, 14 of them; 11 and three | notes dated 2026-11-23 in RUN; 11 name ThinkingCap, lines 321, 336 and 359 correct its run-time claim | MEASURED | RUN | rows | counted by script |
| 39 | about 12 of 21 | server starts that faulted, as S4.0 said before its correction | MEASURED | S4.0 article, Corrections of 2026-12-27; S5.2 article, How I measured | article | read |
| 40 | 10 of 18 | the same with the coding agent, 9 on the first request | MEASURED | S5.2 article, How I measured | article | read |
| 41 | 55K to 59K; 64K | July window formula; largest window of that run | INFERRED | CTX consequence 2; S1.2 article; the 64K sentence: S1.1 article, Corrections of 2026-12-27 | report | read |
| 44 | 2026-07-14 to 15; 2026-09-11 and 12; 2026-09-10; 2026-07-13; 2026-07-19; 2026-07-27; July 13, July 19, September 11 | run dates | — | report headers | setup | read |
| 45 | 163,840 | window of the July test | setup | HARD | setup | read |
| 46 | 0.9.3; 0.27.1; 0.3.0; 7.13 | versions | setup | RAD header; HIP header | setup | read |
| 47 | 15 answers per setup | 5 tasks × 3 | MEASURED | DIG `n` | rows | read |
| 48 | 150 and 2,048 tokens; 256 | reply lengths of the two tests | MEASURED | T1, L1, T2, L2 `gen_tokens` | rows | read |
| 49 | 2026; July 2026; September 2026 | dates in figure footers | — | report headers | setup | read |
| 50 | 85 against 171 s; 84.5, 170.7, 128.6 | time to the first word of the answer, 35B at 16,384, Q6_K, Q4_K_M | MEASURED | DIG `ttfa s` | rows | read; 84.5 / 170.7 = 0.495, "half" |
| 53 | 33 to 48; 40.3; 46 to 57; 50.9; eight, seven | third run at 32K, eight requests per engine: vllm-radiance 33.20 to 48.26, mean 40.30; llama.cpp 46.33 to 57.24, mean 50.88; first request cold, the other seven from the prefix cache | MEASURED | T3 `cr32000-tail`; `campaigns/perf/2026-09-12-1330-depth-curve-mtp/results/t1-llamacpp-mtp/results.jsonl`, `cr32000-tail`; RAD finding 23 | rows | `rowstat.py`, `decode_tok_s` and `ttft_s` |
| 59 | 17%; 15% | change of the means from 8K to 32K, second test, vllm-radiance up and llama.cpp down | INFERRED | 43.82 / 37.53 = 1.168; 49.05 / 57.43 = 0.854 | derived | recomputed |
| 61 | 8 tok/s; 52.80 to 60.82 | largest spread of three requests at one point of Figure 2, llama.cpp at 12K | INFERRED | L2 `cr12000`: 60.82 − 52.80 = 8.02 | derived | all eight points computed |
| 62 | 56.5 and 48.3 | the report's medians for llama.cpp, second test, 8K and 32K | MEASURED | RAD finding 21; L2 56.47, 48.29 | rows | `rowstat.py` |
| 64 | 111 to 170 of 256 | thinking tokens in the llama.cpp replies of the second test; the field is empty in the vllm-radiance rows | MEASURED | L2 and T2 `think_tokens`, `gen_tokens` | rows | read, all 24 rows |
| 63 | 0.2 | temperature of the second test | setup | RAD finding 21 | setup | read |
| 54 | 19 entries; 6, 4, 3, 3, 2, 1; 11, 7, once; nine, and one more | counts over Appendix A as printed: kinds, new run, date 2026-11-23, and the row narrowed on that date | — | `article.md` Appendix A | article | counted from the printed table |
| 55 | 100 | scale of the scores | setup | HARD Legend, `TS %` | setup | read |
| 56 | 32 GB | memory of the card | setup | HARD and SUB headers | setup | read |
| 57 | six places on two pages; all six corrected | rows of Appendix B | — | `article.md` Appendix B; S4.0 article version 4 and S1.1 article version 2, Corrections of 2026-12-27 (before that both had "None yet") | article | counted; each row read against the Corrections entry and the corrected passage on 2026-12-27 |
| 60 | the table of Appendix A | the correction log, all cells | as marked in the row | in order: CTX header note (260 and 64 KiB per token, about 240K, 200K loaded); HARD Axis 3; HARD and `docs/findings/llamacpp/2026-07-16-0927-mtp-sampler-tax.md`; `docs/research/llamacpp/2026-07-16-1016-spec-draft-p-min-mtp.md`; `docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md` finding 3 and row `jr-rb0`; SUB finding 7 and GEM; RAD findings 20 and 21 (medians 37.81, 43.79, 56.47, 48.29, also from T2 and L2); RAD finding 19 with BC and L1; ALT; REC Config 3 (two rows); HIP Verdict; `docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md` finding 2; GEM TL;DR (12.9 / 7.4 = 1.74); `docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md` Memory and rows `jr-rb2048`, `un-nmax5` (18,718 / 1,024 = 18.28; 20,652 / 1,024 = 20.17); RUN header; RUN §3.1; ALT NOTE and `docs/research/vllm/2026-11-04-1630-qwen35-35b-a3b-vllm-rocm-decode-gap.md` ((19.22 + 14.22 + 14.08) / 3 = 15.84; 15.84 / 14.22 = 1.11); `docs/findings/workers/2026-11-05-0814-ornith-use-cases.md` | report | read row by row; ratios recomputed |
