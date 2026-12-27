# S5.3 number ledger

Report paths are repo-relative and committed. Short names:
PAIR = `docs/findings/agentic/2026-10-31-0000-redhat191-sharp-w208-blind.md`;
PAIRROWS = `campaigns/agentic/2026-10-31-0000-redhat191-sharp-w208-blind/results/appendix.md`, table under "Appendix — charts (agentic)", one row per session (stock `r191-sharp-d0`, relaxed `r191-sharp-d05`, 0.3 `r191-sharp-d03`, older image `redhat-d0-sharp`);
FIRST = `docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md`;
SLOW = `campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/slowness.json` and `slowness.md` beside it;
LOOPNOTES = `campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/redhat-loop-research.md`;
GRADE0 = `campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/delta0-w208/grading.md` section E;
MECH = `docs/findings/agentic/2026-10-31-1745-reasoning-replay-sharp-template-cactus-loops.md` section 5;
ONSET = `campaigns/agentic/2026-10-31-0000-agentic-thinking-volume/results/loop_onset.jsonl`;
SHORT = `docs/findings/vllm/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md`, rows `campaigns/perf/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth/results/results.jsonl` (stock) and `campaigns/perf/2026-10-30-1951-vllm-redhat-sly191-dflash-depth/results/results.jsonl` (relaxed);
NEWEST = `docs/findings/agentic/2026-10-31-0000-redhat191-sharpsly2-w208-blind.md`;
OTHER = `docs/findings/agentic/2026-11-01-0000-redhat191-dp-sharp-w208-blind.md`;
OLDER = `docs/findings/agentic/2026-10-31-0000-redhat-sharp-w208-blind.md`;
SET = `docs/guides/vllm/settings.md`;
ISSUE = https://github.com/SlyBase/vllm-sly-radiance/issues/164; REL190, REL191 = the release pages v1.9.0 and v1.9.1 of that project; DEC = https://github.com/SlyBase/vllm-sly-radiance/blob/v1.13.4/docs/CACUS-STABILITY-DEFAULT.md (all read on 2026-12-27).
Status: `quotable` = a key number checked before writing; `new` = traced here.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27; October 30 to November 2, 2026 | date of this pass and of the upstream reading; dates of the runs | MEASURED | FIRST, PAIR, OTHER headers | new | read |
| 2 | 55.8; 92.0 tok/s | decode of the stock and the relaxed session, median of the 10 s intervals without prompt reading | MEASURED, n = 1 each, both reviews written | PAIRROWS `decode_tok_s` | quotable | read; Figure 1 `expect` |
| 3 | 2,182; 5,337 s | time to the reference review | MEASURED, n = 1 each | PAIRROWS `stepA_s` | quotable | read |
| 4 | 36; 89 minutes | row 3 in minutes | INFERRED | row 3 | new | 36.37; 88.95 |
| 5 | 65% | decode speed ratio | INFERRED | row 2 | quotable | 92.0 / 55.8 = 1.649 |
| 6 | 2.4 times | time ratio | INFERRED | row 3 | quotable | 5,337 / 2,182 = 2.446 |
| 7 | 39% | stock decode below relaxed on the pair | INFERRED | row 2 | new | 1 − 55.8 / 92.0 = 0.393 |
| 8 | 120,001; 491,925; 120; 492 thousand | tokens written, exact and rounded | MEASURED | PAIRROWS `gen_tokens` | quotable | read; Figure 3 `expect` |
| 9 | four times | ratio of tokens written | INFERRED | row 8 | quotable | 4.10 |
| 10 | 239,521; 240 thousand; 7 ("seven") | tokens in the replies with a loop, and those replies | MEASURED | PAIRROWS `loop_out_tokens`, `loop_blocks` | quotable | read; the whole reply counts |
| 11 | half | share of row 10 in row 8 | INFERRED | rows 8, 10 | quotable | 239,521 / 491,925 = 0.487 |
| 12 | between 27 and 43 minutes | time of the looped replies, derived; high end at the median decode speed of the session, low end at the whole-session rate of the failed session (row 23), because loops decode faster than the median | INFERRED, not measured | rows 2, 10, 23 | new | 239,521 / 92.0 = 2,603 s = 43.4 min; 239,521 / 149.9 = 1,598 s = 26.6 min |
| 13 | 53 minutes | gap between the two sessions | INFERRED | row 3 | new | 3,155 s = 52.6 min |
| 14 | 252,404; about twice | relaxed tokens without the looped replies; ratio to stock | INFERRED | rows 8, 10 | new | 491,925 − 239,521; / 120,001 = 2.10 |
| 15 | 81; 131 | tool calls | MEASURED | PAIRROWS `tool_calls` | new | read |
| 16 | 144 thousand; 144,380 | tokens of the stock session on Sly 1.8.1 | MEASURED | PAIRROWS `redhat-d0-sharp` | quotable | read |
| 17 | 47 minutes; 2,819 s | time of the stock review session on Sly 1.8.1 (Figure 3) | MEASURED, converted | PAIRROWS `stepA_s` | quotable | 46.98 min |
| 18 | 21; 36; 40 minutes; one-hour limit; 43 and 47 minutes; six; four | the six stock sessions on the review step: four on Sly 1.9.1 (1,242, 2,182, 2,384 s and the one cut at 3,601 s), two on Sly 1.8.1 (2,556 s of model time, 2,819 s) | MEASURED, n = 1 each, templates and power states differ | PAIRROWS; NEWEST; OTHER; OLDER results table; SLOW `redhat_d0_w208` phases | new | 20.7; 36.4; 39.7; 42.6; 47.0 |
| 19 | nine replies; at most 36% | upper bound for the share of the nine very long replies in all tokens of the failed session | INFERRED, upper bound | rows 20, 27, 60 | new | 9 x 64,000 = 576,000; / 1,599,249 = 0.360 |
| 20 | 15,320; 64,000 | longest reply, stock and relaxed; the output limit of the client | MEASURED | PAIRROWS `longest_out_tokens` | quotable | read |
| 21 | 8; 0 | replies over 16,384 tokens | MEASURED | PAIRROWS, column of replies over 16k | new | read |
| 22 | three hours; 180 min; "three-hour limit" | the first session, cut at its limit, none of three briefs finished | MEASURED, cut run | FIRST, results table | quotable | 10,800 s |
| 23 | about 150; 149.9 tok/s | its decode over the whole session, loops included | MEASURED, cut run | SLOW | quotable | read |
| 24 | 75.3 tok/s | the same for the stock follow-up (finished) | MEASURED | SLOW `redhat_d0_w208`; FIRST, table of the slowness analysis | quotable | read; other brief, other session; the 74.5 in the results table of FIRST is the rate below 7 tokens per step |
| 25 | twice as fast | rows 23 and 24 | INFERRED | rows 23, 24 | new | 149.9 / 75.3 = 1.99 |
| 26 | about 111 min; 4.5, 60 and 47 min | the stock follow-up and its three parts | MEASURED | FIRST; GRADE0 | quotable | 4.5 + 60 + 46.7 = 111.2 |
| 27 | 9 and 0 | replies with over 100,000 characters of reasoning | MEASURED | FIRST, results table | quotable | read |
| 28 | 8 and 0 | replies cut at the output limit | MEASURED | GRADE0 | quotable | read |
| 29 | 15 and 0 | failed attempts to condense the history | MEASURED | FIRST, results table | quotable | read |
| 30 | 72.8%; 1.1% | log intervals at 7 or more tokens per step | MEASURED | FIRST, results table | quotable | 777 / 1,067; 7 / 650 |
| 31 | 113.2; 70.4 to 80.1 tok/s | decode in the intervals below 7 tokens per step, relaxed and stock (two parts), Sly 1.8.1 | MEASURED, from logs that are not public | GRADE0 | quotable | read |
| 32 | 29 to 38% (decode) | stock below relaxed outside the loops | INFERRED, different text and depth | row 31 | quotable | 1 − 80.1 / 113.2 = 0.292; 1 − 70.4 / 113.2 = 0.378 |
| 33 | 1,012 times | the quoted line in one reply | MEASURED | ONSET, 12:33 row | new | read |
| 34 | 263 times | "OK, I'm going in circles. Let me just do the probes" in another reply | MEASURED | LOOPNOTES, A6 | new | read |
| 35 | 1,464 times | the quoted line of the relaxed review session | MEASURED | ONSET, 15:38 row | new | read |
| 36 | 41 minutes; one loop; once | the heretic session at the relaxed default: three briefs finished | MEASURED | FIRST; GRADE0 | quotable | 2,471 s |
| 36a | 15.5% | log intervals at 7 or more tokens per step in the heretic session | MEASURED | FIRST, results table; SLOW `heretic_all` | new | 38 / 245 = 0.155 |
| 37 | seven; 8 | drafted tokens per step; ceiling of tokens per step | MEASURED (config) | PAIR, server table | quotable | 7 + 1 |
| 38 | 3.69, 2.87, 3.98; 4.76, 3.75, 3.69 | tokens per step at three prompt sizes, stock and relaxed | MEASURED, two requests each | SHORT rows, `kind=spec`, `mean_accept_len` | new | 3.69, 2.871, 3.977; 4.757, 3.745, 3.691; Figure 2 `expect` |
| 39 | about 30%; 7% | gain at the first two sizes, loss at the third | INFERRED | row 38 | new | +28.9%, +30.4%, −7.2% |
| 40 | 256; 10,158, 49,327, 97,953; 10K, 50K, 100K | reply length and prompt sizes of the short test, exact and nominal | MEASURED | SHORT, "Fixtures" | new | read |
| 41 | 262,000; 110,000 | context windows | MEASURED (config) | SHORT, notes; PAIR | new | read |
| 42 | 0.8 to 1.6% | difference in steps per second between the rules | INFERRED (in the report) | SHORT, summary | new | read in the report |
| 43 | nine; eight | loops shown in Figure 5 (three replies of each of three relaxed sessions, not all loops); those that start after token 256 | INFERRED (estimated starts) | ONSET | new | the nine rows with a start; only 35 is below 256 |
| 44 | at 20%: 80%, 40%, 40%; at 50%: 50%, 0%, 25%; at 60%: 40%, 0%, 20%; at 90%: 10%, 0%, 5% | chance that a drafted token is turned down, by the model's own probability | INFERRED from the code, drafter certain | MECH, acceptance table | quotable | recomputed: see row 64 |
| 45 | 50% upwards; 0.5 | probability from which the 1.8.1 rule accepts every draft | INFERRED | MECH | quotable | 1 / (1 + 2 · 0.5) |
| 46 | 29% (probability) | from here 0.3 and 0.5 accept the same under the cap | INFERRED | MECH, "Cap" | new | 0.25 / (2 · 0.3 + 0.25) = 0.294 |
| 47 | 4,096; 16,384; about 16,000; 0; 0.5 | start and end of the fade; the values of the setting | MEASURED (config) | SET; MECH | quotable | read |
| 48 | 5.2, 1.2, 0.0, 0.6, 3.2, 8.1, 12.8, 1.1, 1.5; 64.0, 46.7, 39.1, 21.5, 14.0 (thousands) | loop starts and reply ends in Figure 5 | starts INFERRED (estimate), ends MEASURED | ONSET | new | Figure `expect`; exact values in row 63 |
| 49 | three; two of six; four of the six; five of the six | of the loops shown: to the limit on 1.8.1; to the limit on 1.9.1; begun before token 4,096, and ended by themselves, on 1.9.1; still running at token 16,384 on 1.9.1 | MEASURED counts, estimated starts | ONSET | new | begun before 4,096: 571, 3,247, 1,065, 1,527; to the limit: 15:38 and 18:19; past 16,384: 46,682, 64,000, 39,071, 21,487, 64,000 |
| 50 | 23,000; 30,000; 48,000 | tokens after the end of the fade, the three loops shown of the review session | INFERRED | ONSET | quotable | 39,071 − 16,384 = 22,687; 46,682 − 16,384 = 30,298; 64,000 − 16,384 = 47,616 |
| 51 | 87 minutes; 3 loops ("three times"); 14 minutes; 842 s; 2 | the full job on Sly 1.9.1, relaxed: finished; its review step, model time; replies over 100,000 characters | MEASURED | FIRST, results table and "RedHat on Sly 1.9.1"; SLOW `redhat_191_w208` phases | quotable | 5,208 s = 86.8 min; 842 s = 14.0 min; 106k (not repetitive) and 241k characters |
| 51a | 11.3% | log intervals at 7 or more tokens per step in that session | MEASURED | FIRST, results table | new | 58 / 514 = 0.113 |
| 52 | 11 of 32; 2 of 16; 1 of 16; 12% | the maintainer's loop counts on the request of the issue (one user message): old relaxed rule, stock, cap and fade; speed gain | CLAIMED | REL190; DEC; ISSUE, comment of 2026-10-25 for the shape of the request | new | read; Swift-1.5 (heretic) weights, eight requests in parallel, 32k-token budget; medium reasoning effort by ISSUE, comments of 2026-10-25 and 2026-10-28 |
| 53 | 20 of 32; 15 of 32; 3 of 32; 189; 1.9.0 | the maintainer's loop counts on one agent request of 189 messages at the relaxed setting: all old reasoning (two runs), newest only | CLAIMED | REL191, "Measured"; REL190 for cap and fade as the defaults of 1.9.0 | new | read; same weights; medium reasoning effort by ISSUE, comment of 2026-10-28; that cap and fade were on is INFERRED from the defaults; loop = compression ratio of the last 4,000 characters below 0.10 |
| 53a | 22, 19 and 13 of 32; 3 of 32 (twice); 35 of 64; 6 of 64 | runs without a result (loop or used-up token budget): first request with all old reasoning (two runs), second request with all; newest only on each; the sums over both requests | CLAIMED | REL191, "Measured" | new | the "no result" column and the text on the second request: 22 + 13 = 35; 3 + 3 = 6; not loop counts (20 + 15 is 35 by coincidence) |
| 53b | none of 16; 10 of the 16; 105,000 | loops, usable turns and length of the agent turn in the maintainer's check of 1.13.4; the same comment says that the stock rule itself still repeats (2 of 16, row 52) | CLAIMED | ISSUE, comment of 2026-11-19 | new | read; "105k-token" |
| 53c | 4,000 | characters in the maintainer's loop test | CLAIMED | REL191 | new | read |
| 53d | 1.12.0 | version that adds `RADIANCE_CACTUS_ESCAPE`, default off; fewer loops with an earlier fade | CLAIMED | ISSUE, comments of 2026-11-13 and 2026-11-14 | new | read; 3 to 4 loops with the fade at 1,024 to 2,048 against 10 to 20 or more at the defaults |
| 53e | 12 | real agent sessions compared by a blind judge, no systematic difference between all and newest reasoning; the answers were less likely with the newest only | CLAIMED | REL191, "Quality" | new | read; 2 wins for all, 1 for newest, 9 ties; +0.31 nats [0.25, 0.47] on the answer tokens |
| 54 | October 19; 1.5.1; December 4; December 27; 164 | the user's report and the version it names; its closing; the day I read it | CLAIMED | ISSUE, opening text ("the same task completed normally" with the value 0) | new | read: closed as not planned after inactivity |
| 55 | 1.13.4; 1.14.1 | the version that counts the prompt too; the version I run | CLAIMED; MEASURED (config) | ISSUE, comment of 2026-11-19; `stack/serve/images.conf` | new | read |
| 56 | 84.2 tok/s; 0.3; 514 s | the session at 0.3; it opened the reference before its review | MEASURED, failed run | PAIRROWS `r191-sharp-d03` | quotable | read |
| 57 | 16; 21; 38; five | review scores, blind, one grader, three reviews in one pass; the line set beforehand (a difference of 5 or more counts) | MEASURED (graded), n = 1 | PAIR, grading table | quotable | read; the review on Sly 1.8.1 scored 22 in the same pass |
| 58 | 1 of the 19; 9 | reference points found in the agent's own review, full job on 1.9.1 and stock follow-up on 1.8.1 | graded | FIRST, results table | quotable | read |
| 59 | 210 W; −80 mV; 875; 1,258 MHz; 32 GB; 31 GB; 5 3600 | power limit; offset in the snapshot of 2026-10-30 22:36; memory clock, review sessions and short tests; hardware | MEASURED | PAIR; SHORT header and "Decode was not memory-clock-throttled" | new | read; the sessions' provenance file has no offset |
| 59a | 1.8.1; 1.9.1; 0.32.0; 2.1.312; `16a86728`; `4d30ec73`; `9744caf3`; 1.0; 0.95; 20; 22.5; 2.5 h; 1201 | versions, revisions, sampling settings, session limit | MEASURED (config) | PAIR; FIRST; `spec.json` of the pair (`cap_s` 9,000) | new | read |
| 59b | 10; 80% of 40 lines; 100,000 | log interval in seconds; rule for a loop; size of a runaway reply | MEASURED (method) | PAIR; MECH; FIRST | new | read |
| 59c | 2206.02369; 2022 | the paper on repetition | CLAIMED | cited in MECH | new | read in the report |
| 60 | the table of whole jobs: 1,599,249; 489,768; 567,488; 276,818 and the times and loops of rows 22, 26, 36, 51 | tokens written per session | MEASURED; the first run was cut | SLOW `generated_tokens_server`; FIRST | new | read |
| 61 | the table of review sessions: PAIRROWS values; 2,556; about 200,000; 3,601; 167,814; 2 to 6; 1,242; 2,384; heretic: 348 and 4 of the 19 | time and tokens per session, with the failed and the cut one marked; replies with circling in the cut one | MEASURED; 200,000 partly estimated in the report; the circling was found by a small language model; the 4 of 19 is graded | PAIRROWS; OLDER; NEWEST; OTHER; SLOW `heretic_w208`, phase A | new | read |
| 62 | the pair in full: 3.38; 5.72; 34%; 67.5%; 313,201; 725,012; 291,269; 1,424,431; 136.5; 138.3; 32,285; 32,296 | further fields of the two sessions | MEASURED | PAIRROWS | new | read |
| 63 | 5,169; 1,155; 35; 571; 46,682; 3,247; 8,066; 39,071; 12,792; 21,487; 1,065; 14,005; 1,527; 50; 535; 103; 93; 84; 139; 595; 3 of 15; 40,000 | the nine loops; loops inherited from the reply before, and the size rule of that count | starts INFERRED, rest MEASURED | ONSET fields `onset_tokens_est`, `output_tokens`, `top_line_count`; MECH | new | read |
| 64 | 0.05: 0.95, 0.73, 0.73, 0.78; 0.2: 0.80, 0.40, 0.40, 0.49; 0.5: 0.50, 0, 0.25, 0.25; 0.6: 0.40, 0, 0.20, 0.20; 0.9: 0.10, 0, 0.05, 0.05 | the formula of Appendix C | INFERRED | MECH formula | new | computed from the printed formula |
| 65 | 20 tokens; 90%; 12%; about 36%; 0.90; 0.95 | illustration: chance that a full copy of a 20-token line passes, stock and the relaxed rule of 1.9.1 before the fade | INFERRED, illustration | row 44 | new | 0.90^20 = 0.122; 0.95^20 = 0.358; the token the model adds after each full draft is left out |
