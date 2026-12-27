# S2.1 number ledger

Report paths are repo-relative and committed. Short names: SUB = `docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md`,
rows `campaigns/perf/2026-07-13-0733-27b-serving-substrate/results/results.jsonl`; RAD =
`docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md`; T1 =
`campaigns/perf/2026-09-12-1330-depth-curve-mtp/results/t1-llamacpp-mtp/results.jsonl` and `…/t1-radiance-r4d-mtp8/results.jsonl`
(label `cr32000-tail`); MRCR = `docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md`; OFF and ON =
`docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md` and `docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md` with
their campaigns' `results/results.jsonl`; HIP = `docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md`; TOK =
`campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/template_tokens.json`; SLOW = `slowness.json` in the same folder. Statistics are means of request rows unless
the row says otherwise. Status: `quotable` = checked before this article was written; `new` = traced here.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27; 2026 | date of this pass; year of the runs | — | `date +%F`; report headers | — | run, read |
| 2 | 42.7, 42.66 | cold wait at 32K, llama.cpp, s | MEASURED | SUB rows `pf-cr32000`, `ttft_s` | quotable | mean of 3 = 42.6589 |
| 3 | 3.1, 3.12 | cached wait at 32K, exact repeat, s | MEASURED | SUB rows `warm-cr32000`, `ttft_s` | quotable | mean of 4 = 3.1206 |
| 4 | 13.7 | ratio of rows 2 and 3, Appendix A | INFERRED | rows 2, 3 | quotable | 42.6589 / 3.1206 = 13.67 |
| 5 | 32K, 32,000; 8K; 64K | prompt sizes, rounded; real tokens 32,263 to 32,265 cold, 32,242 cached, 8,130 to 8,132, 62,368 to 62,369 | MEASURED | SUB rows, `prompt_tokens` | quotable | read |
| 6 | 200 | prompt speed on tiny prompts, tok/s, rounded | MEASURED | SUB §Consequences 1; `docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md` summary table | quotable | table prints 222, 218, 190, 218, 203 |
| 7 | 190, 222 | range of that table | MEASURED | same table, column prefill tok/s | new | read |
| 8 | 51, 99 | prompt lengths of that comparison, tokens | MEASURED | SUB §Summary | quotable | read |
| 9 | 30,000 | an agent's prompt in the opening example; at 200 tok/s it takes 150 s ("minutes") | example | — | — | 30,000 / 200 = 150 |
| 10 | "three to four times" | real speed against the tiny-prompt figure | INFERRED | SUB §Summary "3–4× the ~200 figure" | quotable | 666 / 200 = 3.3; 831 / 200 = 4.2 |
| 11 | "a quarter to two thirds of a second" | fixed wait, 0.25 to 0.66 s | MEASURED (report) | SUB §Consequences 1 | quotable | read |
| 12 | 238 | tokens of the shortest prompt in Figure 2 (a thinking prompt, chat API, up to 512 tokens out; the other three are code reviews, completions API, 256) | MEASURED | SUB rows `dec-think`; the campaign's `spec.json` | new | 238, 238, 237 |
| 13 | 358; 0.66 | its apparent speed, tok/s, and wait, s | MEASURED | SUB rows `dec-think` | new | 358.2; 0.6634 |
| 14 | 831, 756, 666 | cold prompt speed at 8K, 32K, 64K, tok/s | MEASURED | SUB rows `pf-cr*`, `prefill_tok_s` | quotable | 830.8, 756.3, 666.1 |
| 15 | 9.79; 93.63; "a minute and a half" | cold wait at 8K and 64K, s | MEASURED | SUB rows, `ttft_s` | new | 9.7872; 93.6269 |
| 16 | 25 | tokens that differ between the closing questions, about | MEASURED (report) | RAD finding 23 | quotable | read |
| 17 | 38.17; 44.31 | cold wait, September test, llama.cpp and vllm-radiance, s | MEASURED | T1 rep 0 | quotable | 38.1669; 44.3121 |
| 18 | 3.34 (3.32 to 3.36); 2.53 (2.41 to 2.76) | new question, mean of 3 and range, s | MEASURED | T1 reps 1 to 3 | quotable | 3.3404 (report prints 3.341), 3.3231 to 3.3635; 2.5265 (report 2.526), 2.4064 to 2.7603 |
| 19 | 3.36 (3.33 to 3.38); 2.43 (2.41 to 2.44) | exact repeat, mean of 4 and range, s | MEASURED | T1 reps 4 to 7 | quotable | 3.3567, 3.3341 to 3.3760; 2.4281, 2.4145 to 2.4371 |
| 20 | 3.33, 3.36, 3.32, 3.37, 3.33, 3.38, 3.35 | single requests in Figure 3, s | MEASURED | T1 llama.cpp reps 1 to 7 | quotable | read |
| 21 | 256; 8192 | values of the two cache flags | config | SUB §Follow-up passes | quotable | read |
| 22 | 3.11 | cached wait with the two flags, s | MEASURED | `campaigns/perf/2026-07-13-0733-27b-serving-substrate/results/2026-07-12-27b-serving-substrate-cachereuse/results.jsonl`, `warm-cr32000` | quotable | mean of 4 = 3.1087 |
| 23 | 2,090; "about 2,000" | tokens read again per cached request, about; rounded | INFERRED | T1 llama.cpp reps 1 to 7, `ttft_s` × `prefill_tok_s`; RAD finding 24; row 26 | new | 2,083 to 2,091; 2,052 |
| 24 | 2,048 | llama.cpp micro-batch `-ub` in July and for MRCR; the September run does not print it, 2,090 tokens fit one piece (RAD finding 24's reading) | config; INFERRED for September | SUB header; MRCR §Serving configuration; RAD finding 24 | new | read |
| 25 | 132,997; 133K | tokens of the MRCR prompt | MEASURED | MRCR §3 Throughput | quotable | read |
| 26 | 130,945; 2,052 | tokens from the cache and read again on later questions | MEASURED | MRCR §3 Throughput | quotable | read; 130,945 + 2,052 = 132,997; 2,052 − 2,048 = 4 |
| 27 | 551.3; 39.5 | time of the first question and median of the later ones, s | MEASURED | `campaigns/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/results/results_128k_medium.csv`, `elapsed_s` | quotable | first row; median of the other 34 |
| 28 | 70; 12 | model load in the first question, s, the report's estimate; gain without it | INFERRED (both) | MRCR §3 Throughput (CORRECTED 2026-11-23) | quotable | 551 − 132,997 / 294 (452 s) − about 31 s of decode = about 70; (551.3 − 70) / 39.5 = 12.2 |
| 29 | 294; 813 | prompt speed at 133K tokens and the report's figure for moderate contexts, tok/s | MEASURED (report) | MRCR §Throughput, and why the bench figures were wrong here | new | read |
| 30 | 0.43; "about five tokens" | exact repeat sent straight after the first, s; tokens it read | MEASURED; INFERRED | `campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/llamacpp-mtp-real/results.jsonl`, `llamacpp-mtp-real32k` rep 1; RAD finding 19 | open conflict | 0.4309 s; 0.4309 × 10.71 = 4.6 |
| 31 | 10K, 15K, 131K; 10000, 15000, 145000 | start, step and end of the conversation; probe arguments | config, MEASURED | ON §Legend and turn table; S1.1 article for the command | quotable | rows `dx-conv` |
| 32 | 10.4, 17.6, 16.8, 15.4, 16.8, 16.8, 15.6, 15.9, 15.7; 16K | thousands of new tokens per turn; rounded | MEASURED | ON rows `dx-conv`, `new_tokens` | quotable | mean of 2 runs |
| 33 | 3.7, 7.4, 8.2, 8.5, 11.0, 13.2, 13.4, 14.0, 14.3; 14 | wait per turn, s; rounded | MEASURED | ON rows `dx-conv`, `ttft_s` | quotable | mean of 2 runs; last 14.27 |
| 34 | 26K, 41K, 56K, 71K, 87K, 102K, 116K | context per turn, rounded | MEASURED | ON rows `dx-conv`, `prompt_tokens` | quotable | read |
| 35 | 90.5; 136K | cold prompt of about that size, s; tokens | MEASURED | ON rows `dx-cr140000` | quotable | mean of 90.8275 and 90.1992 = 90.51; 135,691 and 135,692 |
| 36 | "most of the 131K tokens" | tokens from the cache on turn 9 | MEASURED | ON rows, `cached_tokens` | quotable | 115,280 of 131,017 |
| 37 | "less than a quarter" | share of the sent tokens that the server read over nine turns, first run | INFERRED | ON rows `dx-conv` rep 0, sums | new | 141,036 / 641,756 = 22.0% |
| 38 | 92.9, 91.9, 184.8 | waiting, writing, total without a drafter, s | MEASURED | OFF §Results; ON §Results | quotable | read |
| 39 | 93.6, 14.7, 108.3 | the same with a drafter, s | MEASURED | ON §Results | quotable | sums over rows: 93.5976, 108.262 |
| 40 | 86 | share of prompt reading with the drafter, % | INFERRED | ON §Consequences 5 | quotable | 93.6 / 108.3 = 86.4 |
| 41 | 43, 208, 174 | requests per session | MEASURED | TOK `requests` | new | read |
| 42 | 104K, 90K, 88K | median context | MEASURED | TOK `context_median` | new | 103,508; 90,379; 88,071 |
| 43 | 4.2M, 19.0M, 15.0M | prompt tokens sent | MEASURED | TOK `prompt_tokens_total` | new | 4,240,919; 18,999,173; 15,049,265 |
| 44 | 0.19M, 1.23M, 1.21M | prompt tokens read | MEASURED | TOK `prefilled_tokens_total` | new | 190,279; 1,229,333; 1,213,905 |
| 45 | 95.5, 93.5, 91.9 | share from the cache, % | INFERRED | TOK `cached_share_pct` | new | 1 − read / sent |
| 46 | 2,300; 4,400; "more than twenty times" | lowest and highest median of new tokens per request; median context against it | MEASURED; INFERRED | TOK `prefilled_median_per_request`, `context_median` | new | 2,302; 4,361 (the third is 2,681); 103,508 / 2,302 = 45; 90,379 / 2,681 = 34; 88,071 / 4,361 = 20.2 |
| 47 | 18K | history of each hipfire agent, tokens | MEASURED | HIP §3.6 | quotable | read |
| 48 | 70,000; 400; "Four hundred", "seventy thousand" | new characters per request | MEASURED | HIP §3.6 table | quotable | read |
| 49 | 53.4, 52.2, 52.4, 52.3 | hipfire, wall time per request, s | MEASURED | HIP §3.6 table | quotable | read |
| 50 | 43.9; 2.5 | vllm-radiance, 32K, cold and exact repeat with both flags, s | MEASURED | `campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/radiance-real-32k/results.jsonl`, `radiance-full-real32k`; RAD finding 17 | quotable | 43.931; 2.5286 |
| 51 | 880, 64 | cache step with and without the drafter, tokens | MEASURED | ON §Consequences 6 | quotable | every `cached_tokens` of `dx-conv` is a multiple of 880, of `mx-conv` a multiple of 64 |
| 52 | 6K; "about four tokens"; 18.5 | the repeated prompt, what was processed, reported tok/s | MEASURED | `docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md` §Prefix-cache defeat | quotable | read |
| 53 | 806, 843 | two llama.cpp runs with a unique first line, about 6,430 tokens, median of 3 each, tok/s | MEASURED | same report, §Headline numbers; `campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results/baseline-qwen38-q4kxl-vulkan-mtp.jsonl` and `…/baseline-q4km-vulkan-mtp.jsonl`, workload `prefill`, summary row | quotable | 805.65 and 843.33; the report's text cuts the first to 805 |
| 54 | 11,706; 13,429; 618; 627; 10,300 | reported speed on a cache hit, tok/s: vllm-radiance, llama.cpp September, llama.cpp July | MEASURED | T1 reps 1 to 7 and SUB rows `warm-cr32000`, `prefill_tok_s`; RAD finding 24 | new | read; July 10,282 to 10,391, mean 10,332; 32,242 / 3.1206 = 10,332 |
| 55 | 2,100; "about twice as much" | tokens read per tool call, llama.cpp b11448 session; vLLM sessions | MEASURED | `docs/findings/agentic/2026-10-31-1640-agentic-thinking-volume-and-levers.md`, speed table and finding 9 | new | 148,450 tokens, "~2.1k"; "~3.9-4.5k" |
| 56 | 8081, 8000, 256, 8, 2; 4096; 65536, 65,536 | ports, probe arguments and server settings in commands and setup | config | SUB §Recommended config, §Methodology; ON §Legend | — | read |
| 57 | 200,000; 150,000; 204,800 | windows of the September, October and MRCR servers | config | T1 aggregate row, `model` (`…ctx200000-kvq8…`); ON header; MRCR §Serving configuration | — | read |
| 58 | 32 GB; 31 GB; 3600; 210; −100; −21 | card, RAM, CPU model; power cap in W, voltage offset in mV and clock offset in MHz of the October 22 runs | box fact | OFF and ON headers | — | read |
| 59 | 0.2 | spread of the repeated 32K requests of Figure 1, s | MEASURED | SUB rows | new | cold 42.5851 to 42.6969; cached 3.1030 to 3.1358 |
| 60 | Appendix A table, all cells | cold and cached pairs, prompt sizes as means | MEASURED; ratios INFERRED | rows 2, 3, 17 to 19, 22, 30, 50; `ttft_s`, `prompt_tokens` | mixed | 42.6685 / 3.1087 = 13.7; 38.1669 / 3.3404 = 11.4; / 3.3567 = 11.4; 44.3121 / 2.5265 = 17.5; / 2.4281 = 18.2; 43.931 / 2.5286 = 17.4; tokens 32,263.7, 32,262.7, 32,242; no ratio for the 0.43 s row |
| 61 | Appendix B table, all cells | turn by turn | MEASURED | ON rows `dx-conv` reps 0 and 1; OFF rows `mx-conv` rep 0; fields `prompt_tokens`, `cached_tokens`, `new_tokens`, `ttft_s` | quotable | read |
| 62 | 130,732; 115,648; 15,084 | turn 9 without the drafter: context, cached, new | MEASURED | OFF rows `mx-conv` rep 0 turn 8 | quotable | read |
| 63 | 135,690; 90.2; 90.5 | cold prompt without the drafter, tokens and s, two runs | MEASURED | OFF rows `mx-cr140000` | quotable | 135,689 and 135,690; 90.2162 and 90.4823 |
| 64 | 2,386; 1,099 | speed of reading new tokens, turns 2 and 9, tok/s | MEASURED | ON turn table, rep 0 | new | 17,566 / 7.3616; 15,737 / 14.316 |
| 65 | "nine tokens in ten" | lowest share from the cache is above 90% | INFERRED | row 45 | new | 91.9 |
| 66 | "almost twice" | turn 9 against turn 2 | INFERRED | row 33 | new | 14.27 / 7.36 = 1.94; new tokens 15.7K against 17.6K |
| 67 | 0.5; 0 | `RADIANCE_CACTUS_DELTA` per session; 0.5 is also the image default the drafter run of Figure 4 kept | config | `docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md`, Summary table, row "Cactus"; `campaigns/perf/2026-10-22-1406-vllm-sly-mxfp4-dflash/inputs/qwen38-mxfp4-dflash.env` | new | read |
| 68 | "three hours", "none of its three briefs" | the RedHat run at the default setting, stopped at its limit | MEASURED | same report, Summary table, row "Finished", column RedHat δ 0.5 | new | "0/3, 3 h cap" |
| 69 | 14K; 29K | context after the agent condensed its history, all three sessions | MEASURED | TOK `compaction_pre_post_tokens` | new | lowest 14,168, highest 28,658 |
| 70 | 1,500; 2,900 | tokens written per request, average, lowest and highest session | INFERRED | TOK `output_tokens` / `requests` | new | 1,460; 1,861; 2,891 |
| 71 | 101.8; 75.3; 110.4 | writing speed over the whole session, loops included, tok/s | MEASURED | SLOW `heretic_w208`, `redhat_d0_w208`, `redhat_191_w208`, `server.decode_tok_s` | new | `generated_tokens_server` / `decode_window_s` gives the same |
| 72 | 14; 26 | estimated writing time per request, without the summaries, s | INFERRED | rows 70, 71 | new | 1,460 / 101.8 = 14.3; 1,861 / 75.3 = 24.7; 2,891 / 110.4 = 26.2 |
| 73 | 7,000; 5,900 | tokens read per request, average, third and second session | INFERRED | TOK `prefilled_tokens_total` / `requests` | new | 6,976; 5,910 (first session 4,425) |
| 74 | 3.5; 5.5; 1,279; 16.8K | estimated reading time per request, s; speed of turn 6 in the first run, tok/s; its new tokens | INFERRED | row 73; ON rows `dx-conv` rep 0 | new | 16,798 / 13.1351 = 1,279; 4,425, 5,910 and 6,976 / 1,279 = 3.5, 4.6, 5.5; at half the speed 6.9, 9.2, 10.9, below row 72 per session |
| 75 | "about a sixth" | writing time with the drafter against without | INFERRED | rows 38, 39 | new | 14.7 / 91.9 = 0.16 |
| 76 | 941; 1,729; 97; 687 | tokens between the end of the match and the end of the previous prompt, lowest and highest | INFERRED | ON `dx-conv` both reps; OFF `mx-conv` both reps; previous `prompt_tokens` − `cached_tokens` | new | recomputed over all turns |
| 77 | "more than six minutes" | hang before the engine was declared dead | MEASURED | OFF §FAILED / interrupted rows; rows `mx-conv` rep 1 turn 8, `total_s` | new | the report says "~6.5 min"; the request row 402.3 s = 6.7 min |
| 78 | "three clean boots on one kernel" | evidence for the setting that ended the faults | MEASURED | `docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md`, Summary and its note of 2026-11-23 | new | 3 of 3 boots; kernel 7.0.0-34 |
| 79 | 38.1669; 3.3346; 32426; 32425 | sample output under What to run | MEASURED | T1 llama.cpp reps 0 and 1 | quotable | read |
| 80 | "some 20 tokens longer" | random id line of the cold July prompts | INFERRED | SUB rows, `prompt_tokens` | new | 32,263.7 − 32,242 = 21.7 |
| 81 | "four times as long" | MRCR prompt against 32K | INFERRED | rows 5, 25 | new | 132,997 / 32,426 = 4.1 |
| 82 | versions: b9950, b11448, 0.9.3, 0.27.1, 1.6.0, 1.8.1, 1.9.1, 0.31.0, 0.3.0-beta | engines and images | config | headers of SUB, RAD, ON, HIP and the two agentic reports | — | read |
| 83 | 16.5; 31.3 | estimated writing time per request with the summaries, lowest and highest session, s | INFERRED | SLOW `server.generated_tokens_server` / TOK `requests` / row 71 | new | 72,255 / 43 / 101.8 = 16.5; 489,768 / 208 / 75.3 = 31.3; 567,488 / 174 / 110.4 = 29.5 |
| 84 | "looped three times, once up to the output limit" | loops in the session on Sly 1.9.1 | MEASURED | report of row 67, §RedHat on Sly 1.9.1, "Loops" | new | read |
| 85 | 220K | window of the llama.cpp run with the 0.43 s repeat | config | `campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/llamacpp-mtp-real/results.jsonl`, `model` | — | `…ctx220k-kvq8…` |
| 86 | "the last of three", 43 of 149 | briefs in the heretic session; its requests on the last brief and in total | MEASURED | report of row 67, Summary table, row "Briefs in the prompt", and §Rule compliance, "Fairness"; SLOW `heretic_w208` and `heretic_all`, `transcript.requests` | new | read; the TOK entry covers 09:19:53 to 09:31:50 only |
