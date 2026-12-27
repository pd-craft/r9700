# Number ledger: MRCR v2 at 131K tokens

Short names: **REP** = `docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md`; **CSV** = `campaigns/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/results/results_128k_medium.csv` (35 rows, one per question); **BENCH** = the public benchmark file `mrcr_v2p1_8needle_in_(65536,131072)_dynamic_fewshot_text_style_fast.csv`, downloaded 2026-12-27 from `storage.googleapis.com/mrcr_v2`, sha256 `f64e725bc06e24b44a21495f51adbe09ffee4a17974487f6ba1387a2b9de1ddc`, last modified 2025-07-09, not in this repository; **CHECK** = the script `check_copies.py` printed under Reproduce, run over BENCH and CSV on 2026-12-27 by the LLM agent that drafted the article; **README** = Google's `eval_hub/mrcr_v2/README.md`, read 2026-12-27.

Status: `rows` = read or recomputed in a committed file; `report` = stands in the cited report; `derived` = computed here; `setup` = a setting, date or name; `claimed` = somebody else's figure.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27 | date of this pass, of the copy check and of reading the external pages | — | `date +%F` | setup | run; the run was on 2026-09-02, 3 months and 25 days earlier ("almost four months") |
| 2 | 131,000; 131K; 133K; 132,997; 132,992 to 132,998; 130,870 to 130,875 | prompt length by Google's tokenizer and by Qwen's | MEASURED | CSV `context_len`, `prompt_tokens`; REP §1 | rows | min and max of 35 rows; 132,997 is row 0 |
| 3 | 0.850; 0.8500 | mean score, n = 35 | MEASURED | CSV `score`; REP §3 Score | rows | mean 0.850006 |
| 4 | 0.74 to 0.96; 0.1131; 1.96; 95% | 95% interval of the mean, mean ± 1.96 standard errors | INFERRED | CSV; REP §3 Score (±0.113) | rows | sd 0.341385, standard error 0.057705, times 1.96 = 0.113101; 0.7369 to 0.9631 |
| 5 | 35; 103; 0 to 102; steps of 3 | questions run, questions in the file | MEASURED | CSV `row`; REP §1 Subset used and its NOTE | rows | counted; BENCH has 103 rows |
| 6 | 30; 5; 0 | answers at 0.90 or more, below 0.10, between | MEASURED | REP §3 distribution table; CSV | rows | counted; `figures.py check` |
| 7 | 0.90; 0.10 | limits of the score bands | setup | REP §3 distribution table | setup | read |
| 8 | 9 (nine) | answers with a score of 1.0000; the same nine match their passage in every character | MEASURED (score); INFERRED (characters) | REP §3 distribution table; CSV; CHECK | rows | counted; CHECK prints 9 "exact" |
| 9 | 0.9448; 0.0365 | lowest right, highest wrong score | MEASURED | CSV rows 57 and 30 | rows | min and max of the two groups |
| 10 | 0.9914 | median score | MEASURED | CSV; REP §3 Score | rows | recomputed |
| 11 | 34 of 35; one wrong word; row 39 | answers identical to a passage of the transcript once curly quotes and apostrophes are written straight; the one that is not | INFERRED | CHECK | derived | run: 9 "exact" + 25 "same words" = 34, 1 "differs"; the difference in row 39 is "think" against "thought" |
| 12 | about 9,900; 9,879 | words in the 35 answers without the code | INFERRED | CSV `prediction` | derived | text after the first 12 characters, split at spaces |
| 13 | 5, 6; 2, 3; 8, 6; 5, 6; 5, 4 | position asked for and delivered in the five misses; four neighbours, one two places off; Figure 3 | INFERRED | CHECK rows 9, 12, 15, 30, 54 | derived | run; `figures.py` reads the same values from Appendix A |
| 14 | 0.9974; 0.9950; 0.9995; 0.9920 | similarity between a wrong answer and the text it copied | INFERRED | CHECK rows 9 and 15, 12, 30, 54 | derived | run; for row 54 also seen in CSV: its answer equals that of row 51 |
| 15 | 0.0128; 0.0282; 0.0258; 0.0302 | scores of the misses (with 0.0365, row 9 of this table) | MEASURED | CSV rows 9, 12, 15, 54 | rows | read |
| 16 | 308; groups of eight | writing requests in the transcript; 38 requests occur eight times and 4 once; space exploration is the most common topic (88) | INFERRED | BENCH, `queries` after the marker `EXAMPLE 3` | derived | counted: 38 × 8 + 4 = 308; 11 × 8 = 88, the next topic has 64 |
| 17 | 18 of 35; 17 | questions about space exploration, and the rest | INFERRED | CHECK | derived | counted |
| 18 | three of the five misses; three times out of three; two riddles on other topics | questions for the archaic riddle about space exploration, all missed; riddles in rows 75 and 87, both right | MEASURED | CSV rows 9, 12, 15, 75, 87; CHECK | rows | same code `NTHFdzSyfngu` in the three; scores 1.0000 and 0.9986 in the two |
| 19 | 0.15; 0.01 | score of a random relevant text and of any random text | CLAIMED | README, "Noise rates" (~15%, ~1%) | claimed | read |
| 20 | 1.0 | sampling temperature | setup | REP §2 Serving configuration | setup | read |
| 21 | 30.42; 29.54; 31.86 | GiB: under the long prompt, loaded, card total | MEASURED | REP §3 VRAM | report | read; no committed row. The calculated 29.06 is no longer printed |
| 22 | 0.9 | GiB added by the long prompt | INFERRED | row 21 | derived | 30.42 − 29.54 = 0.88 |
| 23 | 551.3; nine minutes | time of the first question, s, model load included | MEASURED | CSV `elapsed_s` row 0 | rows | 551.3 / 60 = 9.2 |
| 24 | 39.5; 40; 34 | median time of the 34 later questions, s | MEASURED | CSV `elapsed_s` rows 3 to 102 | rows | recomputed; 27.6 to 65.5 |
| 25 | 32; half an hour | minutes for the whole run | MEASURED | REP Headline (1928 s) | report | the times in CSV add up to 1927.3 s |
| 26 | 130,945; 2,052; 2,000 | tokens from the cache and read again on later questions | MEASURED | REP §3 Throughput | report | 130,945 + 2,052 = 132,997 |
| 27 | 70 | s of model load in the first question, estimate of the report | INFERRED | REP §3 Throughput | report | read |
| 28 | 12; 14 | gain of a later question without and with the load | INFERRED | rows 23, 24, 27; REP §3 Throughput (CORRECTED 2026-11-23) | derived | (551.3 − 70) / 39.5 = 12.2; 551.3 / 39.5 = 14.0 |
| 29 | 294; 30.5 | reading and writing speed at 131K, tok/s | MEASURED | REP §3 Throughput | report | read; no committed row |
| 30 | 452; seven and a half minutes | time to read the transcript without the cache, s | INFERRED | rows 2, 29; REP §3 Throughput (~452 s) | derived | 132,997 / 294 = 452.4; / 60 = 7.5 |
| 31 | 691; 735 | drafted tokens accepted, drafted | MEASURED | REP §3 Throughput (CORRECTED 2026-11-23) | report | 691 / 735 = 94.0% |
| 32 | 133,120; 122 to 128; 71,800 | window of the setup with the 16-bit cache; what the prompts leave of it and of the window of 204,800 | INFERRED (room) | REP §2 Serving configuration; row 2 | derived | 133,120 − 132,998 = 122, − 132,992 = 128; 204,800 − 132,998 = 71,802, − 132,992 = 71,808 |
| 33 | 1.6% | Qwen's count over Google's | INFERRED | REP §2 | derived | 132,997 / 130,874 = 1.0162 |
| 34 | 493; 860; 1,664 | shortest, median and longest answer in tokens, thinking included | MEASURED | CSV `completion_tokens` | rows | recomputed |
| 35 | 204,800; 16; 8 | window; bits of the two cache types (`f16`, `q8_0`) | setup | REP §2 | report | read; context shift off by default in the build: the same section |
| 37 | 0.970; 0.935; 0.815 | MRCR v2, 8 needles, 128K average: Gemini 3.7 Flash, GPT-5.6 Terra, Claude Sonnet 5 | CLAIMED | Google, model card of Gemini 3.7 Flash, 13 August 2026 (97.0%, 93.5%, 81.5%) | claimed | read 2026-12-27; "self computed" and "cumulative" in its methodology PDF |
| 38 | 0.849 (two rows); 4.6 | the same, Gemini 3.1 Pro and Claude Sonnet 4.6; a model's version | CLAIMED | Google, model card of Gemini 3.1 Pro, 19 February 2026 (84.9% in both columns); REP §4 | claimed | read 2026-12-27; providers' own numbers for other companies, by its methodology PDF |
| 39 | 0.664 | the same, Gemma 4 31B | CLAIMED | Google, model card of `google/gemma-4-31B-it`, undated (66.4%); REP §4 | claimed | read 2026-12-27 |
| 40 | 0.716; 0.773; 3.5 | the same in the July card: Claude Sonnet 5, Gemini 3.5 Flash; a model's version | CLAIMED | Google, model card of Gemini 3.6 Flash, 21 July 2026 (71.6%, 77.3%); Sonnet 5 from contextarena.ai by its methodology PDF; REP §4 for 0.773 | claimed | read 2026-12-27 |
| 41 | five; four of those five | hosted models in Appendix B; those inside the interval of row 4 | INFERRED | rows 4, 37, 38 | derived | 0.815, 0.849, 0.849, 0.935 inside; 0.970 outside |
| 42 | 0.856; 85.6% | GPT-5.2 on OpenAI's own MRCR v2, 8 needles, 64K to 128K | CLAIMED | OpenAI, Introducing GPT-5.2, 11 December 2025; REP §4 | claimed | read 2026-12-27; the page names it "OpenAI MRCRv2" |
| 43 | 0.158; 0.0808; 20 | half width of the interval of the mean with questions grouped by request; its standard error; number of groups | INFERRED | CSV, groups = the 12-character code at the start of `prediction` | derived | square root of the summed squared group sums of (score − mean) / 35, times sqrt(20 / 19) = 0.08083; times 1.96 = 0.1584 |
| 44 | 2026-09-02; September 2026 | date of the run | — | REP header | setup | read |
| 45 | 20.47 | GiB, model file | MEASURED | REP §2 Model and quantisation | report | read |
| 46 | `6fdd0ac`; v240; 2048; 4096; 0.95; 20; 0; 99; 1 | build, router and server settings | setup | REP §2 | setup | read; the report's NOTE of 2026-11-23: only the commit is recorded, no build number |
| 56 | b10655 plus four commits; 11 September 2026 | build number of commit `6fdd0ac`; date of the build check that names it | INFERRED | `docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md`, header, line "Builds": `b10655-4-g6fdd0ac-vulkan` (10655 (6fdd0ac)) | setup | read; the label is tag, commits since the tag, commit; same commit as in REP §2 |
| 47 | 0.853; 0.979; 0.712; 0.886; 0.793; 7, 7, 7, 9, 5; 1, 0, 2, 1, 1 | mean score, questions and misses by position | MEASURED | REP §3 Depth of the target within the context | report | read; "five to nine questions", "four of five parts" follow from it |
| 48 | 0.1 to 0.2 | effect of one miss on the mean of a row | INFERRED | row 47 | derived | about 0.96 / 9 = 0.11 to 0.96 / 5 = 0.19 |
| 49 | 12 | characters of the code | setup | README; `run_evaluation.py` | setup | read |
| 50 | 9292; 8080; 3300; 22.1; 128K; 64K; 131,072 | ports, time limit, template version, names of test lengths, upper limit of the length bucket | setup | `bench/quality/mrcr/run_local.py`; REP §1, §2, §6; the template's first line; the name of BENCH | setup | read |
| 51 | 13 August 2026; 21 July 2026; 19 February 2026; 11 December 2025; November 2026 | dates of the external pages; month of the report's corrections | — | the pages; REP | setup | read |
| 52 | 85% | a wrong reading of the score 0.850, named to reject it | INFERRED | row 3 | derived | 0.850 × 100 |
| 53 | 0, 20, 40, 60, 80, 100% | borders of the position bands | setup | REP §3 Depth of the target within the context | report | read |
| 54 | 14%; 6 to 29%; 6.3; 29.4 | share of wrong texts, 5 of 35, and its 95% Wilson interval | INFERRED | row 6 | derived | 5 / 35 = 14.3%; centre and half width with z = 1.96: 6.26 to 29.38% |
| 55 | 61, 802, 1625, 2275, 3596, 6433, 6443, 7478, 7512 | line numbers of the eight requests and of one line of the answer in row 9 | INFERRED | BENCH, saved with `save_transcript.py`; the `grep` command in the article | derived | run 2026-12-27: six requests above the line, two below; the line occurs once |
| 60 | Appendix A, all rows | row, request, number asked for and delivered, score, match, position, tokens, time | MEASURED (score, position, tokens, time); INFERRED (delivered, match) | CSV `row`, `score`, `answer_context_position`, `completion_tokens`, `elapsed_s`; CHECK | rows | table generated from CSV and BENCH |
