# S4.2 number ledger

Report paths are repo-relative and committed. Short names: WIN = `docs/findings/vllm/2026-09-12-1535-vllm-window-budgets-and-rocm-knobs.md`;
EV = `campaigns/perf/2026-09-12-1844-vllm-window-budgets/results/2026-09-12-1943-vllm-bigwindow-depthcurve/`, files
`llamacpp-200k/results.jsonl` and `radiance-ctx114688-mtp3-kvauto/results.jsonl`, labels `d8000`, `d20000`, `d40000`, `d100000`;
RAD = `docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md`; AF =
`campaigns/perf/2026-09-12-1330-depth-curve-mtp/results/`, folders `llamacpp-mtp` and `radiance-r4d-mtp8`, labels `cr8000` to `cr32000`;
BC1 = `docs/findings/llamacpp/build-checks/2026-09-11-1537-llamacpp-b10909-build-check.md`, rows `llama-bench.json` under
`campaigns/build-check/2026-09-11-1537-llamacpp-b10909/results/`; BC2 =
`docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md`; HIP =
`docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md`; HR = `campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/`;
OFF and ON = `docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md` and `docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md`
with their campaigns' `results/results.jsonl`; JUL = `docs/findings/llamacpp/2026-07-11-2200-deep-context-35b.md`, rows
`campaigns/perf/2026-07-11-2200-deep-context/results/results.jsonl`. Statistics are means of `kind=request` rows unless the row says otherwise.
Status: `quotable` = checked before this article was written; `new` = traced here; `open conflict` = two sources disagree and the article says so.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27; 2026 | date of this pass; year of the runs | — | `date +%F`; report headers | — | run, read |
| 2 | 60% | lead of llama.cpp in decode at 8K, a speed ratio | INFERRED | EV `d8000` | quotable | 67.40 / 42.11 = 1.601 |
| 3 | 25% | lead of vllm-radiance in decode at 98K, a speed ratio | INFERRED | EV `d100000` | quotable | 44.32 / 35.43 = 1.251 |
| 4 | 67.4, 57.4, 49.5, 35.4; 67; 35 | decode of llama.cpp at 8K, 20K, 40K, 98K, tok/s; rounded | MEASURED | EV llama.cpp, `decode_tok_s` | quotable | 67.40, 57.43, 49.48, 35.43 |
| 5 | 42.1, 43.4, 50.6, 44.3; 42; 44; 51 | decode of vllm-radiance at the same depths, tok/s; rounded; "between 42 and 51" | MEASURED | EV vllm-radiance, `decode_tok_s` | quotable | 42.11, 43.43, 50.56, 44.32 |
| 6 | 8K, 20K, 40K, 98K; 8000, 20000, 40000, 100000 | rounded prompt sizes; nominal sizes in the command | MEASURED; config | EV `prompt_tokens`, labels | quotable | 8,180 to 8,298; 20,122 to 20,237; 40,022 to 40,137; 97,989 to 98,105 |
| 7 | 38K | where the two decode lines cross | INFERRED | EV, `line_crossing` in `img/values.md` | quotable | 38,061, linear in the drawn scales between 20K and 40K; tagged as interpolation in the text and as derived in Figure 1 |
| 8 | "at every depth from 8k to 32k" | quoted sentence of the report | — | RAD §Summary | new | read, word for word |
| 9 | 27B; 35B | model sizes, in names | — | model ids | — | read |
| 11 | 57.4, 56.1, 49.3, 49.0; 57 | decode of llama.cpp in the first test at 8K, 12K, 20K, 32K, tok/s; rounded | MEASURED | AF llama.cpp, `decode_tok_s` | new | 57.44, 56.07, 49.30, 49.05 (49.047) |
| 12 | 37.5, 41.2, 35.7, 43.8 | decode of vllm-radiance in the first test, tok/s | MEASURED | AF vllm-radiance, `decode_tok_s` | new | 37.53, 41.17, 35.73, 43.82 |
| 13 | 12K, 32K; 8.2K; 32.4K | rounded prompt sizes of the first test | MEASURED | AF `prompt_tokens` | new | 8,183 to 8,295; 12,095 to 12,211; 32,313 to 32,429 |
| 14 | 53%, 12% | lead of llama.cpp in the first test at 8K and 32K | INFERRED | rows 11, 12 | new | 57.44 / 37.53 = 1.530; 49.05 / 43.82 = 1.119 |
| 16 | 75,000 | first prompt of the pipeline, tokens, rounded | MEASURED | WIN §1, 74 507 | new | read |
| 17 | 8; 3 | draft tokens of vllm-radiance in the first and the evening test | config | AF folder name and RAD finding 21; EV `meta.txt` | new | read |
| 18 | −0.257, 0.965; +0.035, 0.208 | decode exponent and R² of llama.cpp and vllm-radiance, 8.2K to 98K, four depths | INFERRED (fit) | WIN §2d fit table; EV `summary.txt` | quotable | recomputed from the rows: same values |
| 19 | 16% | speed lost per doubling of the context at that exponent | INFERRED | row 18 | new | 1 − 2^−0.257 = 0.163 |
| 20 | 1,076, 1,036, 951, 686 | ROCm b10909, reading 2,048 new tokens behind 4K, 8K, 16K, 31K, tok/s | MEASURED | BC1 rows, folder `…1547-model-buildcmp-b10909-rocm`, `avg_ts` (mean of 3 runs) | new | 1,075.64, 1,036.27, 951.39, 686.18 |
| 21 | 971, 932, 862, 766 | Vulkan b10909, the same | MEASURED | BC1 rows, folder `…1540-model-buildcmp-b10909-vulkan`, `avg_ts` | new | 970.71, 931.57, 862.09, 765.67 |
| 22 | 4K, 16K, 31K; 2,048 | cached context, rounded; new tokens read | config | BC1 `n_depth` 4,096, 8,192, 16,384, 30,720; `n_prompt` | new | read |
| 23 | 10 to 11% | lead of ROCm at 4K, 8K and 16K | INFERRED | rows 20, 21 | new | 1.108, 1.112, 1.104 |
| 24 | 12% | lead of Vulkan at 31K | INFERRED | rows 20, 21 | new | 765.67 / 686.18 = 1.116 |
| 29 | 15.5, 28.4, 56.7, 165.8 | whole request on llama.cpp, 256-token reply, s | MEASURED | EV llama.cpp, `total_s` | quotable | 15.47, 28.42, 56.73, 165.81 |
| 30 | 12.6, 30.8, 57.2, 153.9 | whole request on vllm-radiance, s | MEASURED | EV vllm-radiance, `total_s` | quotable | 12.6493, printed 12.65 in A1 and 12.649 in its note, 30.82, 57.17, 153.86 |
| 31 | 256 | reply tokens | config, MEASURED | EV `meta.txt`, `gen_tokens` | quotable | read |
| 32 | 15.9; 9.5 | first token of the slow llama.cpp request at 8K, and of the other two, s | MEASURED | EV llama.cpp `d8000`, `ttft_s` | new | 15.9094; 9.5268, 9.5623 |
| 34 | 330, 570 | reply length at which llama.cpp catches up at 8K, without and with the slow request, about | INFERRED | EV `d8000` | new | 1 + (9.544 − 6.593) / (1/42.107 − 1/67.14) = 334; with all three 570 |
| 35 | "level" at 8K in the first test | whole request, s | MEASURED | AF `cr8000`, `total_s` | new | 13.95 against 13.80 |
| 39 | 18K; 37K; 55K; 73K | depths of the hipfire table, as the report rounds them | MEASURED | HIP §3.1 | quotable | read |
| 51 | 4.0, 2.8, 5.6 | gain in decode with the drafter at 8K, 20K, 136K | INFERRED | ON §Results; rows 52, 53 | quotable | 4.04, 2.80, 5.60 (40K, not printed: 3.71); no longer computed inside the figure |
| 52 | 33.8, 30.9, 27.4, 17.9 | decode without a drafter, tok/s | MEASURED | OFF rows `mx-cr*` | quotable | 33.81, 30.94, 27.44, 17.94 |
| 53 | 136.6, 86.7, 101.8, 100.5 | decode with the drafter, tok/s | MEASURED | ON rows `dx-cr*` | quotable | 136.62, 86.68, 101.77, 100.53 |
| 54 | 136K | largest prompt of that test, rounded | MEASURED | ON rows, 135,689 to 135,692 | quotable | read |
| 56 | 47.1, 59.7 | decode when writing code, 8K prompt, llama.cpp and vllm-radiance, tok/s, 2 requests each, sent one at a time, 150-token replies | MEASURED | `campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/llamacpp-mtp-real/results.jsonl` label `llamacpp-mtp-c1`; `…/radiance-real-32k/results.jsonl` label `radiance-full-c1` | quotable, as a hint | 45.77 and 48.33; 58.57 and 60.84; `concurrency` 1 |
| 57 | 124K, 193K | prompt sizes of the July test, rounded | MEASURED | JUL rows, `prompt_tokens` | quotable | 124,060 to 124,062; 193,346 to 193,350 |
| 58 | 71.4, 85.2; 61.2, 85.8 | decode without and with the draft head at 124K and 193K, tok/s | MEASURED | JUL rows `deep-mtp0-cr*`, `deep-mtp1-cr*` | new | 71.37, 85.19; 61.25 (61.246), 85.76; the report prints one of the two requests |
| 59 | 79.9, 87.2; 158.2, 174.8 | whole request, s | MEASURED | the same rows, `total_s` | quotable | 79.93, 87.16; 158.24, 174.79 |
| 60 | 40%; 17 | gain in decode and time lost at 193K, s | INFERRED | rows 58, 59 | new | 85.76 / 61.25 = 1.400; 16.56 |
| 61 | "about a tenth" | reading slower with the draft head | INFERRED | JUL rows, `prefill_tok_s` | quotable | −9.3% at 124K, −10.3% at 193K |
| 62 | 3,400; 3,800 | reply length at which the draft head pays at 124K and 193K, about | INFERRED | JUL rows, `ttft_s` and `decode_tok_s` | new | 1 + 7.809 / (1/71.37 − 1/85.19) = 3,436; 1 + 17.743 / (1/61.25 − 1/85.76) = 3,803 |
| 63 | 210; −100 | power cap, W, and voltage offset, mV, in October; power cap of the hipfire tests | config | OFF and ON headers; HIP §3.3 | quotable | read; not recorded for the other runs |
| 64 | b10909, b9950, 0.9.3, 0.27.1, 0.3.0, 10.0.0, 1.6.0, bf08f3db, 5233554c | versions and upstream ids | config | EV `meta.txt`; JUL, HIP, ON headers; HR row metadata | quotable | read |
| 65 | 200,000; 114,688; 150,000; 262,144 | windows | config | EV `meta.txt`; ON; JUL | quotable | read |
| 66 | 32; 31; 5; 3600; 1201; 9700 | card memory, host memory, GB; processor and GPU names | config | WIN header | quotable | read |
| 69 | 4,096; 30,720 | fit range of Figure 3, tokens | config | BC1 §Depth decay | quotable | read |
| 70 | 28,101, 2,283; 30,534, 271; 77 | peak VRAM and host memory of the evening test, llama.cpp and vllm-radiance; idle baseline of host memory, MiB | MEASURED | WIN §2d memory table | quotable | read |
| 76 | 2.2 | host memory used by llama.cpp in the evening test, GiB | MEASURED | WIN §2d memory table | quotable | 2,283 MiB / 1,024 = 2.23 |
| 77 | 0.961 | R² of the hipfire fit at its defaults, also named in step 3 | INFERRED (fit) | HIP §3.2 | quotable | read |
| 71 | 0.2 | temperature in the command | config | EV `meta.txt` | quotable | read |
| 72 | 8081; 1; 3 | port, warm-up and repeats in the command | config | EV `meta.txt` (`--reps 3 --warmup 1`) | — | read |
| 74 | 7; "seven" | draft tokens of the drafter | config | ON header | quotable | read |
| 75 | 1000000 | value of the hipfire setting | config | HIP §3.1 | quotable | read |
| 78 | 13.0; 13.3 | slowest vllm-radiance and fastest llama.cpp request at 8K, s | MEASURED | EV `d8000`, `total_s` | new | 13.027; 13.324 |
| 79 | "about 10 s"; 6 | the server's own reading time of the slow request, s; the rest of its wait, s | INFERRED | EV llama.cpp `d8000` rep 2, `prefill_tok_s` 817.95, `prompt_tokens` 8,296, `ttft_s` 15.909 | new | 8,296 / 817.95 = 10.14; 15.91 − 10.14 = 5.77; the other two requests: 0.61 and 0.56 |
| 80 | 17% | llama.cpp on the same 8K task, evening against first test | INFERRED | rows 4, 11 | new | 67.40 / 57.44 = 1.173 |
| 81 | same window and 8-bit KV in both profile names | launch profiles of the two tests | config | RAD finding 21 (`…-ctx200000-kvq8-mtp-sharp-coding`); EV `meta.txt` (`…-ctx200000-kvq8-mtp-sharp-planning`) | new | read; what else differed is not recorded |
| 83 | 147; 424 | conversation at 73K, hipfire with the two settings and llama.cpp, both 8-bit KV, tok/s | MEASURED (report) | HIP §3.1 (146.7, median of five), §3.2 (424) | quotable | read |
| 84 | 1.8; 2.9 | llama.cpp over hipfire with the fix, 8-bit KV on both sides, 18K and 73K | INFERRED | HIP §3.1, §3.2 | new | 853 / 468.6 = 1.82; 424 / 146.7 = 2.89 |
| 85 | 27% | spread of repeats at 73K around the median | MEASURED (report) | HIP §3.1 note | quotable | read |
| 86 | 32,768 | prompt depth where hipfire's fast kernel stops | config | HIP §3.1 | quotable | read |
| 87 | −0.797, 0.939; −1.324, 0.961 | exponent and R² of hipfire with the fix and at the defaults, four depths, 18K to 73K | INFERRED (fit) | HIP §3.2 | quotable | read |
| 88 | 7 of 19 | hipfire starts without its drafter whose server hung on the first large request (Appendix B) | MEASURED (report) | HIP takeaway and §4.1; HR `README.md` | quotable | read |
| 89 | "crashed once with a GPU memory fault late in a long conversation" | Sly 1.6.0 without the drafter, turn 8 of the second repetition, about 131K tokens | MEASURED (report) | OFF, table row "GPU memory fault, engine dead" and finding 5 | quotable | read |
| 111 | "came back the same day, often enough" | the same image and model, with the drafter, after the run of row 89: a second benchmark request and several boots of that evening | MEASURED (report) | `docs/articles/s5-2-gpu-fault-bit-44-one-variable/article.md`, the count table and "The health check said OK while the request hung" | quotable | read; no count printed here, because the pooled one mixes Linux kernels and image versions |
| 112 | December 4; "did fall into loops" | closing of issue 164 of the Sly project, which the launch profile calls open; loops in agent sessions with the same rule on Sly 1.8.1 and 1.9.1 | CLAIMED; MEASURED (report) | `docs/articles/s5-3-faster-tokens-slower-agent-task/article.md`, "The short version" and "How I measured"; its ledger row 54 | quotable | read; one session per setting and another build of the model, so no cause is claimed here |
| 90 | 53%, 31%; 52.9%, 30.6%, 38.9%, 44.9% | share of drafted tokens accepted, per probe with its warm-up | MEASURED (report) | ON, "Speculation per probe" | quotable | read; that the rate follows it is INFERRED there |
| 91 | "about half" | baseline decode at 136K against 8K | INFERRED | row 52 | new | 17.94 / 33.81 = 0.53; with the drafter 100.53 / 136.62 = 0.74 |
| 92 | −0.21, 0.80 | ROCm reading exponent and R², 4,096 to 30,720 tokens, four depths | INFERRED (fit) | BC1 §Depth decay; Figure 3 | quotable | report −0.210, 0.80 |
| 93 | 952.1, 872.4; 117.1, 110.2; 117, 110; 32,768; 32K | whole cold prompt, ROCm and Vulkan, tok/s; with 2,048 tokens of reply, s; one run each | MEASURED | BC2 §Results, "Very large" | new | read |
| 94 | 636.6, 618.6; 3%; 890.0, 711; 25% | llama.cpp server timing against prompt tokens over time to the first token, 98K and 8K | MEASURED; INFERRED | EV llama.cpp, `prefill_tok_s`, `prompt_tokens`, `ttft_s` | new | 98,105 / 158.60 = 618.6; 636.6 / 618.6 = 1.029; 8,297 / 11.67 = 711; 890.0 / 711 = 1.252 |
| 95 | 111 to 175; 124 to 160 | reasoning tokens inside the 256, llama.cpp evening test and drafter runs | MEASURED | EV llama.cpp and ON rows, `think_tokens` | new | min and max read from the rows |
| 96 | 82.4, 61.0; 35% | the July report's gain at 193K, from the slower request of each pair | MEASURED (report) | JUL §What moved the needle; rows `deep-mtp1-cr200000`, `deep-mtp0-cr200000` | quotable | 82.44 / 61.04 = 1.351 |
| 97 | 9 to 33% | lead of llama.cpp in the first test as its report prints it | MEASURED (report) | RAD finding 21 | quotable | (56.47 − 37.81) / 56.47 = 33.0%; (48.29 − 43.79) / 48.29 = 9.3% |
| 98 | 220,000; 150 | window of llama.cpp and reply length in the code-writing run | config | RAD finding 19 (`ctx220k`); rows of 56, `gen_tokens` | new | read |
| 99 | 1.9 to 2.2 | host memory of llama.cpp in the tables of RAD, GB | MEASURED (report) | `docs/ERRATA.md`, row 2026-09-12-1055 | — | read |
| 108 | 128K, 200K; 140K; 100K | nominal prompt sizes in the generated figure tables | config | labels `deep-*-cr128000`, `-cr200000`; `*-cr140000`; `d100000` | — | read; the real sizes are in Appendix A |
| 109 | "more than nine tokens in ten" | share of the prompt served from the cache in three agent sessions | MEASURED | `docs/articles/s2-1-prefix-reuse-decides-agent-wait/article.md`, session table: 95.5%, 93.5%, 91.9% | quotable | read |
| 110 | 55,150; 550 | one cold prompt on hipfire at its defaults before the fix, drafter off, tokens and tok/s (Appendix B) | MEASURED | HR `results/rocm10-longctx-cask-off.jsonl`, `kind=run`, `usage.prompt_tokens`, `timings.prefill_tok_s` | open conflict with the 108.7 of row 106 | 55,150 and 55,151; 550.2 and 549.0, mean 549.6, rounded to 550; cached tokens 0; "never reconciled" in HR `README.md` |
| 101 | table A1 | every depth of the evening test | MEASURED | EV, both files, `prompt_tokens`, `prefill_tok_s`, `decode_tok_s`, `ttft_s`, `total_s` | quotable | generated from the rows, means and ranges |
| 102 | table A2 | every depth of the first test | MEASURED | AF, both folders, the same fields | new | generated from the rows |
| 103 | table A3 | the two backends of b10909 | MEASURED | BC1 rows, `avg_ts`, `stddev_ts` | new | generated from the rows; the ROCm b10375 column was removed |
| 104 | table A4 | drafter off and on | MEASURED | OFF `mx-cr*`, ON `dx-cr*` | quotable | generated from the rows |
| 105 | table A5 | draft head off and on | MEASURED | JUL rows `deep-mtp0-cr*`, `deep-mtp1-cr*` | new | generated from the rows |
| 106 | conversation table in Appendix B | conversation rates with KV type and hipfire setting | MEASURED (report) | HIP §3.1, §3.2; KV type of hipfire: HR `README.md`, verdict table ("q8_0"), and HIP §3.2 (no f16 option) | quotable | copied; no public result rows |
