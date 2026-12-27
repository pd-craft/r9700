# Number ledger: same engine, two 4-bit files

Report paths are repo-relative. Short names: **KLD** = `docs/findings/quality/2026-11-09-1825-27b-arms-kld.md`; **RES** = `campaigns/perf/2026-11-09-1825-27b-arms-kld/results`; **SCORE x** = `kldf2-x.json` in the `kld-forced-final.d` folders of RES (`forced-20261112-093746`; `d181` in `forced-r2-20261112-200238`; `q6k`, `q6kf16`, `q4kxlf16` in `forced-r3-20261113-090142`); **DIFF a-b** = `diff2-a-b.json` in the `kld-diffs.d` folders of the same runs; **AUDIT** = `campaigns/perf/2026-11-09-1825-27b-arms-kld/research/ws3-kld-engine-logprob-audit-2026-11-12.md`; **PILOT** = `campaigns/perf/2026-11-09-1825-27b-arms-kld/results/compare-20261111-210235/results.jsonl`; **HARD** = `docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md`; **UPG** = `stack/serve/radiance/UPGRADES.md`; **VERS** = `docs/guides/vllm/versions.md`.

Status: `rows` = read or recomputed in committed files; `report` = the statement stands in a cited report; `derived` = computed here from other rows of this ledger; `setup` = a setting, date or name; `claimed` = somebody else's figure.

| # | number as printed | meaning | provenance | source | status | how checked |
|---|---|---|---|---|---|---|
| 1 | 2026-12-27 | date of this pass | — | `date +%F` | setup | run |
| 2 | 0.0079; 0.007944; 0.0055 to 0.0107 | distance of IQ4R-L-V4 on Radiance 1.17.0, 95% interval; exact 0.007944, 0.005538, 0.0107 | MEASURED | SCORE c | rows | read in the JSON; `figures.py check` |
| 3 | 0.0575; 0.057516; 0.0424 to 0.0745 | the same, Quark MXFP4 on Radiance 1.17.0; exact 0.057516, 0.042422, 0.074469 | MEASURED | SCORE b | rows | read in the JSON; `figures.py check` |
| 4 | about 7 times; about seven times; 7.2 | 0.057516 / 0.007944 = 7.24; two averages over the same 4,096 places, no paired file for this pair; named as derived in the deck, the short version, the post and Figure 1 | INFERRED | rows 2, 3 | derived | recomputed |
| 5 | 0.0018; 0.0007 to 0.0033 | reference run again; exact 0.001759, 0.000724, 0.003269 | MEASURED | SCORE q8f; KLD §4 | rows | read in the JSON |
| 6 | 0.0045 (0.0030 to 0.0063) | UD-Q6_K, 8-bit KV; exact 0.004477, 0.00295, 0.006279 | MEASURED | SCORE q6k | rows | read in the JSON |
| 7 | 0.0164 (0.0095 to 0.0251) | UD-Q4_K_XL, 8-bit KV; exact 0.016355, 0.009481, 0.025051 | MEASURED | SCORE q4kxl | rows | read in the JSON |
| 8 | 0.0598 (0.0430 to 0.0791) | Quark MXFP4, Radiance 1.11.0; exact 0.059821, 0.043015, 0.079124 | MEASURED | SCORE a | rows | read in the JSON |
| 9 | 0.0638 (0.0461 to 0.0839) | RedHat MXFP4, Sly 1.11.0, drafter; exact 0.063786, 0.046137, 0.08386 | MEASURED | SCORE d | rows | read in the JSON |
| 10 | 0.0607 (0.0433 to 0.0803) | the same without a drafter; exact 0.060662, 0.043289, 0.080256 | MEASURED | SCORE d0 | rows | read in the JSON |
| 11 | 0.0562 (0.0389 to 0.0757) | the same with a full-precision output layer; exact 0.056154, 0.038873, 0.075664 | MEASURED | SCORE dfh | rows | read in the JSON |
| 12 | 0.0662 (0.0476 to 0.0878) | RedHat MXFP4, Sly 1.8.1, drafter; exact 0.066219, 0.047567, 0.087781 | MEASURED | SCORE d181 | rows | read in the JSON |
| 13 | twelve setups; nine of the twelve; six of seven MXFP4 setups; ten rows (alt text); setups 1 to 12 in Appendix A | 15 score files, 3 of them repeats (`q8f`, `d0f`, `bf`); MXFP4: a, b, d, d0, dfh, d181 and the fine-tune e; Figure 1 draws q8f and nine setups, without e, q6kf16, q4kxlf16 | MEASURED | KLD §1 with its correction of 2026-11-23; RES | rows | counted |
| 14 | 128; 32; 4,096 | prompts, places per prompt, places in total | setup | KLD §1; `n_prompts`, `n_positions` in every SCORE file | setup | read |
| 15 | 90, 14, 24 | prompts of code, English prose, chat turns | MEASURED | KLD §7.7 | report | read |
| 16 | 246 to 4,681; 246; 4,681 | shortest and longest prompt in tokens | MEASURED, no public row | KLD §7.2, §12.6 | report | read |
| 17 | 70%, 20%, 5% | example of a probability list | — | KLD §8 | setup | read; illustration |
| 18 | 0.000004; 0.0 (did not move at all) | difference after a restart, Sly vLLM and Radiance | MEASURED | DIFF d0f-d0 (4e-06), DIFF bf-b (0.0); KLD §4 | rows | read in the JSON |
| 19 | four builds clearly above the floor | the intervals of DIFF q6k-q8f, c-q8f, q4kxl-q8f, d-q8f exclude zero | MEASURED | the four files | rows | read in the JSON |
| 20 | 0.1106 | first scorer, reference against its own second run | MEASURED, no public row | KLD §7.5; AUDIT Q5 | report | read in both |
| 21 | 0.000035; 0.000394 | median distance per place, IQ4R and Quark MXFP4 | MEASURED | SCORE c, SCORE b, `kl_per_position.median` | rows | read in the JSON |
| 22 | 0.0076; 0.0874; 0.007642; 0.087431 | 90% point of the distance per place | MEASURED | SCORE c, SCORE b, `kl_per_position.p90` | rows | read in the JSON |
| 23 | about 11 times | 0.000394 / 0.000035 = 11.3; 0.087431 / 0.007642 = 11.4 | INFERRED | rows 21, 22 | derived | recomputed |
| 24 | 52; 184 | places with another favourite token: (1 − 0.9873) × 4,096 = 52.0; (1 − 0.95508) × 4,096 = 184.0 | INFERRED | SCORE c, SCORE b, `top1_agreement` | derived | recomputed |
| 25 | one in 22; one in 79; 3.5; 22 (places, reference run again) | 4,096 / 184 = 22.3; 4,096 / 52 = 78.8; 184 / 52 = 3.54; (1 − 0.99463) × 4,096 = 22.0 from SCORE q8f | INFERRED | row 24 | derived | recomputed |
| 26 | 18.70; 19.38 (GB) | file sizes, 18,700,496,896 and 19,377,119,232 bytes; both hold the drafter | MEASURED | KLD §12.4; RES `forced-20261112-093746/boots.jsonl` `rad_bytes` | rows | read |
| 29 | −0.0558 (−0.0746 to −0.0398); 0.0558 | IQ4R on Radiance minus RedHat MXFP4 on Sly 1.11.0; exact −0.055842, −0.074567, −0.039778 | MEASURED | DIFF c-d | rows | read in the JSON; `figures.py check` |
| 30 | all 128 prompts | share of prompts where IQ4R is closer than the RedHat build, 1.0 | MEASURED | DIFF c-d, `frac_prompts_a_lower` | rows | read in the JSON |
| 31 | −0.0063 (−0.0163 to +0.0040); 0.0163 | Quark MXFP4 on Radiance minus RedHat MXFP4 with drafter; exact −0.006269, −0.016323, 0.004039 | MEASURED | DIFF b-d | rows | read in the JSON; `figures.py check` |
| 33 | less than a third | 0.0163 / 0.0558 = 0.29 | INFERRED | rows 29, 31 | derived | recomputed |
| 34 | about half of mine; 0.0172; 0.0044; 0.0075; 0.0025 | 0.017222 / 0.0075 = 2.3 (UD-Q4_K_XL), 0.004449 / 0.0025 = 1.8 (UD-Q6_K), 16-bit KV | INFERRED | SCORE q4kxlf16, SCORE q6kf16; Unsloth's values read off a chart (CLAIMED), KLD §7.9 | derived | recomputed |
| 35 | −0.00003 (−0.00031 to +0.00031) | 16-bit minus 8-bit KV, UD-Q6_K; exact −0.000028, −0.000308, 0.000314 | MEASURED | DIFF q6kf16-q6k | rows | read in the JSON; `figures.py check` |
| 36 | 0.0009 (0.0002 to 0.0018); +0.00087 (+0.00015 to +0.00176) | 16-bit minus 8-bit KV, UD-Q4_K_XL; exact 0.000867, 0.000151, 0.001757 | MEASURED | DIFF q4kxlf16-q4kxl | rows | read in the JSON; `figures.py check` |
| 37 | 0.0045 (0.0032 to 0.0058); −0.00451 (−0.00578 to −0.00325) | full-precision minus 4-bit output layer; window 8,192 against 110,000 and one slot against two differ as well; exact −0.004508, −0.005782, −0.003245 | MEASURED | DIFF dfh-d0; KLD §6 | rows | read in the JSON; `figures.py check` |
| 40 | +0.00312 (−0.00017 to +0.00651) | drafter loaded minus none, no drafting in this test; exact 0.003123, −0.000174, 0.00651 | MEASURED | DIFF d-d0; KLD §5 | rows | read in the JSON; `figures.py check` |
| 41 | +0.00231 (−0.00072 to +0.00541); 0.0054 | Radiance 1.11.0 minus 1.17.0; exact 0.002305, −0.000717, 0.005407 | MEASURED | DIFF a-b | rows | read in the JSON; `figures.py check` |
| 42 | +0.00243 (−0.00330 to +0.00884); 0.0088 | Sly 1.8.1 minus 1.11.0; exact 0.002433, −0.003296, 0.008843 | MEASURED | DIFF d181-d | rows | read in the JSON; `figures.py check` |
| 43 | 16; 69; 0.0059 (0.0028 to 0.0144) | free-running comparison with and without the drafter: prompts, prompts that diverge, median first different token, distance; exact 0.005856, 0.002785, 0.014431 | MEASURED | RES `forced-20261112-093746/kld-diffs.d/diag-d-vs-d0.json`; KLD §5, §12.5 | rows | distance, interval and position read in the JSON |
| 45 | 69.8 to 80.9, intervals overlap | lowest and highest average TypeScript score of four Qwen3.6-27B files, 15 answers each: UD-Q4_K_XL 69.8, Q6_K 80.9; no file significant against Q4_K_M | MEASURED | HARD §Results, rows `xl-d128-f16-rb4096`, `q6-d128-q8-rb4096`; §Axis 1 | rows | intervals 60.7 to 78.9 and 74.7 to 87.1 read in the report table; means recomputed with `rowstat.py` over `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/scores_typescript.jsonl` |
| 46 | five tasks; three times; about 133K in four tasks | tasks, repeats, prompt length in four of the tasks: 132,715 to 132,796 tokens. HARD gives about 132.9k for all five, which is wrong for the fifth (row 79) | setup; INFERRED for the length | HARD header and §Results; `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/summary_by_task.json`, `total_tok` − `think_tok` − `answer_tok` | derived | recomputed for every configuration |
| 47 | about 12 points | smallest gap the July test can resolve | INFERRED | HARD §Uncertainty | report | read |
| 48 | 0.06; 0.008 | rounded: MXFP4 setups 0.0562 to 0.0662, IQ4R 0.007944 | MEASURED | rows 2, 9 to 12 | derived | rounded |
| 49 | 260,000; 32,768; 110,000; 8,192 | window sizes in tokens | setup | KLD §3 | setup | read |
| 50 | 94%; 120 of 128 | prompts where UD-Q6_K is closer than UD-Q4_K_XL, 0.9375 | MEASURED | DIFF q6k-q4kxl, `frac_prompts_a_lower` | rows | read in the JSON |
| 51 | 1.76 GiB; 15.39; 13.63 | weights loaded with full-precision and 4-bit output layer; the difference is derived | MEASURED; INFERRED for the difference | KLD §2.2, §12.4 | report | read, subtracted |
| 52 | 31,008; 32,624 (MiB) | memory in use with UD-Q6_K at the 260,000 window, and the card's total | MEASURED | RES `forced-r3-20261113-090142/boots.jsonl` `vram_ready_mib`; KLD header | rows | read |
| 53 | 1.17.0; 1.11.0; 1.8.1; 1.16.0; 1.14.1; 2.x; 2.3.0; b11448; 0.32.0 | versions: measured; the last release that refuses the IQ4R file (CLAIMED, model card); what runs today, and what 2.x refuses (`fp8`); the vLLM base of Sly 1.11.0 | setup | KLD §3, §7.6, §10 item 12, §12.4; UPG, entry 2026-11-27; VERS | setup | read |
| 54 | 7; 596; 2; 99 | draft tokens, headroom in MiB, sequences or slots, layers on the card | setup | RES `forced-20261112-093746/server-b.txt`, `server-c-boot2.txt`; `forced-r3-20261113-090142/server-q6k.txt` | setup | `diff` of the two Radiance files: only the mounted folder, the model file and the served name differ |
| 55 | 100K | example of a long context | — | — | setup | not a measurement |
| 56 | 20; 512; 2,000; 95% | candidates per place, longest continuation, bootstrap resamples, interval level | setup | KLD §7.2 | setup | read |
| 57 | 9 to 10%; 3% | places with fewer than 20 returned entries: Radiance 9.2 to 9.8%, vLLM 3.1 to 3.2% | MEASURED | KLD §7.3 | report | read |
| 58 | 29 GB; 8.5; 16; 55 GB | the 8-bit file is 29,047,086,048 bytes at about 8.5 bits per weight; × 16 / 8.5 = 54.7 GB | INFERRED | KLD §2.2, §12.4 | derived | recomputed |
| 59 | 32 GB; `gfx1201`; 12.0.1; 5 3600; 31 GB; 24.04; 7.0.0-38; 10.1; 26.2.4 | card and host | CLAIMED (setup notes), card memory MEASURED | KLD header | setup | read |
| 60 | Appendix A, all cells | score files, fields `kl_nats_per_tok`, `ci95_nats`, `kl_per_position.median`, `kl_per_position.p90`, `top1_agreement` | MEASURED | SCORE q8f, q6k, q6kf16, q4kxl, q4kxlf16, c, b, bf, a, d, d0, d0f, dfh, d181, e | rows | read in the JSON, rounded half up |
| 61 | Appendix B, all cells | difference files, fields `diff_nats_per_tok`, `ci95_nats`, `frac_prompts_a_lower`, `verdict` | MEASURED | DIFF files named by the first two columns | rows | read in the JSON, rounded half up |
| 62 | 29,047,086,048; 21,983,677,344; 17,559,178,144; 18,700,496,896; 19,377,119,232 | file sizes in bytes (Appendix C) | MEASURED | KLD §12.4 | report | read |
| 63 | 29,790; 26,062; 31,997; 31,982 (MiB) | memory in use after loading (Appendix C) | MEASURED | KLD §12.4; the `boots.jsonl` files of RES | report | read |
| 65 | November 2026; 2026-11-12; 2026-11-13; July | dates of the runs | setup | KLD header; HARD header | setup | read |
| 66 | 27B; 3.8; 3.6; 4-bit; 6-bit; 8-bit; 16-bit; 90% | model names, precision names, the 90% point | setup | KLD §3 | setup | read |
| 67 | §12.1, §12.2; 8000 | section numbers of KLD under Sources; the port the run script needs | setup | KLD; `campaigns/perf/2026-11-09-1825-27b-arms-kld/run-forced.sh` header | setup | read |
| 68 | about 4 to 13; 4.0; 13.4 | ratio of the interval ends of the headline pair: 0.042422 / 0.0107 = 3.96; 0.074469 / 0.005538 = 13.45 | INFERRED | rows 2, 3 | derived | recomputed |
| 69 | 0.0887 (0.0669 to 0.1129) | the fine-tune in MXFP4; exact 0.088703, 0.066886, 0.112943 | MEASURED | SCORE e (`forced-20261112-093746`) | rows | read in the JSON |
| 70 | 0.0027 (0.0018 to 0.0038) | UD-Q6_K minus the reference run again; exact 0.002717, 0.001766, 0.003759 | MEASURED | DIFF q6k-q8f | rows | read in the JSON |
| 71 | 47 to 49%; 1% | share of the distance in the top 1% of places; the audit does not name the setups | MEASURED, no public row | AUDIT, "Fixes" item 6 | report | read |
| 72 | none of the 4,096; 0.0097 | identical places and distance between the RedHat build with and without the drafter; the window differs too, cause unknown | MEASURED, no public row | AUDIT Q3; KLD §5 | report | read in both |
| 73 | 4,083 | identical places after a restart of the same Sly server | MEASURED, no public row | KLD §4, §12.6 | report | read |
| 77 | 34 | test files among the 90 code prompts | MEASURED | KLD §7.7 | report | read |
| 78 | 0.005; 0.0088 | title of Figure 4 and short version: the largest of the six differences is 0.004508, the widest interval end 0.008843 | MEASURED | rows 35 to 37, 40 to 42 | rows | compared |
| 79 | about 84K | prompt length of the fifth July task, `pricing-deferred`: 84,425 tokens in every configuration; the task file's own note says 84,411 | INFERRED | `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/summary_by_task.json`, as row 46; `campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/inputs/tasks.jsonl` | derived | recomputed; note read |
| 80 | two requests per file; two depths; a single usable depth | the speed pilot: labels `b-10k-tg512-n1`, `b-100k-tg512-n1`, `c-10k-tg512-n1`, `c-100k-tg512-n1`, two requests each; at the 10K depth most replies stopped early | MEASURED | PILOT; KLD §9.2; pilot status in KLD §10 item 2 and §11 | rows | counted; no speed is printed |
| 81 | one ported policy | Sly is built on vLLM and `vllm-radiance` and credits native Radiance for one ported policy | CLAIMED (Sly's README) | `docs/findings/radiance/2026-11-04-1746-ornith15-radiance-vs-sly-35b-27b.md`, finding 10 | claimed | read in the report, README not opened |
| 82 | `HIP_FORCE_DEV_KERNARG=0`; once | set during the one memory fault of `IQ5R-S-V4` on Radiance 1.17.0 | MEASURED, no public row | KLD §10 item 12 | report | read |
