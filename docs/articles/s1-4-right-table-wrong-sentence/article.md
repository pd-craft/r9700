<!-- article
id: S1.4
version: 2
updated: 2026-12-27
published: none
-->

# My table said 2.2 times as fast. My recommendation said 3.7

**The measurement was fine and the sentence was wrong. This is a log of claims I took back in my own benchmark reports, and how to catch the same mistakes in yours.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

I test local language models on one AMD Radeon AI PRO R9700, a 32 GB card. In July I wrote a recommendation for local coding agents. It said that Qwen3.6-35B-A3B gets to a full answer 2.6 to 3.7 times as fast as the two files of the 27B I had tested. The times stood in a table at the top of the same document, and they say 1.6 to 2.2.

Nobody had mistyped anything. I had divided the writing speeds and then written a sentence about waiting time. It stood there for four months.

In November I had the reports read again, sentence against table. That review left 85 dated correction notes in 21 files. At the end of this page is a log of 19 corrections that I picked: nine are from that review, the others came before or after it. Often I already had the rows that contradict me, sometimes in the same file.

So this article is not about bad measurements. It is about what I wrote next to good ones.

![Two panels of horizontal bars for three models on the same coding test. Writing speed: 27B Q4_K_M 46.1 tokens per second, 27B Q6_K 32.6, 35B-A3B 120.1. Time to a full answer: 156.9 seconds, 212.6 seconds and 96.2 seconds. Computed from these averages, the 35B writes 3.7 times as fast as the 27B Q6_K and gets to a full answer 2.2 times as fast.](img/F1.svg)

> **Figure 1.** One test, two quantities. My sentence took its ratio from the left panel and its words from the right one.

## The short version

- **The pattern:** the largest group in the log, 6 of 19 entries, are comparisons whose two sides did not match the sentence. The quantity, the model, the task or the setup was a different one.
- **The cost:** I promised that three tries with the 35B take less time than one with the slower 27B, and they take longer. I called one setting harmful without proof, and I wrote off a compute backend after a single stopped run.
- **What does not help enough:** better measuring. For 11 of the 19 entries, the correction needed no new run.
- **What to do:** before you publish a ratio, find both rows it comes from and say aloud what each one is. Then search for every other place that repeats the claim.
- **The limit:** a correction reaches only the page I put it on. On the day I wrote this, two older articles on this site still contradicted newer ones. I corrected both the same day.

## I divided the writing speeds and wrote about the waiting time

The test was five hard TypeScript tasks behind a long prompt, about 133K tokens for four of them (derived from the token counts). I compared three setups: two files of the dense 27B (the smaller Q4_K_M and the larger Q6_K), and the 35B, a mixture-of-experts model that uses only a part of itself for each token.

The 35B writes at 120 tok/s (this is what tools call decode) and the slower 27B file at 33. That is the 3.7.

But nobody waits for a writing speed. The full answer took 96 seconds against 213, and that is 2.2 times as fast. The two had different thinking budgets, 16,384 tokens for the 35B and 4,096 for the 27B.

The rest of the lead went into thinking. I recommended the 35B with the larger budget because its score was better that way. It then spent about 8,500 tokens on thinking per answer, and the slower 27B file about 3,700. The first word of the answer came after 85 seconds against 171. That is only half the time, from a model that writes so much faster.

With the small budget on both sides, the 35B gets to the full answer 2.6 and 3.5 times as fast. So my sentence was nearly true, for a setup I did not recommend. The corrected report still recommends the 35B for an agent that works in a loop. Its lead is real, only smaller than I wrote.

The same paragraph held a second mistake, and this one could have cost somebody time. I wrote that three tries with the 35B, keeping the best, take less time than one answer of the slower 27B.

| 35B, thinking budget | Three answers, s | One answer of the 27B Q6_K, s | Is the claim true? |
|---|---:|---:|---|
| 4,096 tokens | 183 | 213 | yes |
| 16,384 tokens, the one I recommended | 289 | 213 | no |

Again it holds only for the small budget. I had taken the quality from one row and the time from another. Each number was real, and no server ever had both.

If your text says "faster", ask what the reader will do with it. If they will wait, use seconds, and take them from the exact setup you tell them to run.

## A temperature looked harmful because I compared it with another model

The second case is from the same test, and I withdrew it two days after the date of the report. I wanted to know if a lower temperature makes code more reliable. The 35B ran at 0.6, the value its publisher recommends for precise coding in thinking mode, and at 0.3.

My report said that 0.3 was significantly worse. The script behind it compared every setup with one fixed reference, and that reference was the 27B (the Q4_K_M file). So the model, the temperature and the thinking budget had all changed, and I blamed the temperature.

The score runs from 0 to 100 and comes from a script that compiles, tests and lints the code. The 35B at 0.3 had a budget of 16,384 tokens, so only the second row changes one thing:

| The 35B at 0.3 compared with | Thinking budget of the reference | Difference, points of 100 | Paired test, t |
|---|---:|---:|---:|
| the 27B at 0.6, as first published | 4,096 | −8.3 | −4.11 |
| itself at 0.6 | 16,384 | −7.5 | −2.60 |

With five tasks, a result counts as significant beyond ±2.78. The two differences are almost the same size. What changed is how evenly they fall over the tasks, and with so few of them that decides the test. Against the right reference the result is no longer clear, so I withdrew the claim.

Withdrawn does not mean reversed. The 35B still scored lower at 0.3, and I would not use that value. I just cannot say that it does harm. [My article on thinking budgets](https://pd-craft.github.io/r9700/articles/thinking-budget-at-133k-tokens/) has the whole sampling test, with a stricter reading of all its comparisons.

The repair needed no new run. The right reference had been in the data from the start, and the script now takes it as an option. A default reference is convenient, and it answers a question you may not have asked.

## I compared two tasks and called the difference depth

In September I tested [vllm-radiance](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md), a vLLM build for this generation of AMD cards, against llama.cpp. This is the writing speed behind a short and a long prompt:

| First test | 8K prompt, write code, tok/s | 32K prompt, review code, tok/s |
|---|---:|---:|
| vllm-radiance | 59.7 | 33.9 |
| llama.cpp | 47.1 | 49.1 |

I wrote that the first engine degrades with depth and the second does not. (These are means of two requests. The claim in the report used the first request of each pair, and they point the same way.)

It fitted what I expected. My own rule says that a comparison at one depth can mislead, and here was a textbook case.

But read the header of the table again. The short prompt asked for new code and the long one asked for a review. The replies were not alike either, 150 tokens of code against 2,048 of review. Three things had changed, and I blamed one.

I had written the doubt down right under the claim: different content, needs the same task at four depths. The next run was exactly that.

![Line chart of writing speed in tokens per second for two engines on one code review task. vllm-radiance: 37.5 at 8K tokens of prompt, 41.2 at 12K, 35.7 at 20K and 43.8 at 32K, up and down without a direction. llama.cpp: 57.4, 56.1, 49.3 and 49.0, a little lower at every larger size.](img/F2.svg)

> **Figure 2.** The second test: the same review at four prompt sizes, three requests each. The slowdown that I had reported for vllm-radiance is not there.

Both halves of the claim fell, and the report now says withdrawn. But what may I say instead? From 8K to 32K vllm-radiance went up by 17% and llama.cpp went down by 15%. The two changes are about the same size, so I need a reason to call one of them a slowdown and the other one nothing.

The points in between are the reason. vllm-radiance goes up, down and up again, and llama.cpp is lower at every larger size. It is not a strong reason with three requests per point. In a third run I sent eight requests at the largest size. On vllm-radiance they spread from 33 to 48 tok/s. On llama.cpp it was 46 to 57, and the fastest one came close to its average at 8K.

So the sentence I can defend is a small one: in this test llama.cpp slowed down mildly, and vllm-radiance did not slow down. llama.cpp was also the faster one at every size, but part of its replies was thinking text, and I don't know if that is true for the other engine.

And why did vllm-radiance write code so much faster than a review? Both engines guess tokens ahead with the draft head, a small extra layer in the model file, and my report says that code is easier to guess. llama.cpp does not fit that. At 8K it wrote the review faster than the code, 57 against 47 tok/s. The code and the review also come from different runs, so for me the cause is open.

All of this comes from one server start per engine in the second test, and a flat line to 32K is no promise for longer prompts. How the two engines compare at 98K is in [my article on rankings and depth](https://pd-craft.github.io/r9700/articles/engine-rankings-flip-with-depth/). What I take from this one is simpler. When you vary one thing, put the other things in the table too, even if you think they do not matter.

## The verdict said 1.4 times, the table said 1.7, and both were right

[This report](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-rocm713-final.md) compared llama.cpp with hipfire, an engine with hand-written kernels for AMD cards. The verdict at the top said that llama.cpp reads a short prompt (prefill, in the usual word) 1.4 times as fast. The table a few lines below said 1.7 times.

![Three horizontal bars of prompt-reading speed at about 6,400 tokens. llama.cpp 858 tokens per second, hipfire without its drafter 615, hipfire with its drafter 497. llama.cpp is 1.4 times as fast as the first hipfire setup and 1.7 times as fast as the second.](img/F3.svg)

> **Figure 3.** hipfire's drafter slows down reading. The verdict used the middle bar, the table the bottom one, and both just said "hipfire".

The drafter is a second, small model that proposes tokens. It speeds up the writing, but it has to read the prompt too. I used hipfire without it for the verdict and with it for the table, and neither line said so until a note in November. llama.cpp wins this row either way, but a reader could not know which hipfire I meant. A later report replaced these early values, so please do not quote them as hipfire's speed.

## I closed two doors after one look

"Does not work" hides a comparison too: one attempt against every attempt you did not make. (The log files these under limits, not under comparisons.)

In July I tried llama.cpp on ROCm, AMD's own compute stack. It read the prompt at about 8 tok/s, where Vulkan did 756. I stopped it after 25 minutes, wrote that ROCm is about 92 times slower and called it unusable for long prompts. Even the ratio was uneven: the 8 is from the first 12K tokens of the prompt, the 756 from all 32K.

| When | Model on llama.cpp with ROCm | Prompt | Reading speed, tok/s |
|---|---|---|---:|
| July 13 | Qwen3.6-27B | the first 12K of 32K tokens | about 8 |
| July 19 | Gemma 4 31B | up to about 140K tokens | about 650, falling to 200 |
| September 11 | Qwen3.8-27B, newer version | 32K tokens | 952 |

Six days later I needed ROCm, because Gemma crashed the Vulkan driver on long prompts. [It ran to the end](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-19-0000-ornith-vs-gemma.md). It had one try per task, and the reading was nowhere near 8 tok/s. That report says that the 92 times did not hold.

In September a newer version read [a 32K prompt a little faster on ROCm than on Vulkan](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md), 952 against 872 tok/s. That is one run each, and the report gives no noise estimate.

The three rows have different models and versions, so they do not show what was wrong in the first run. I don't know, and I have no record of repeating it. They do show that "ROCm is unusable here" was more than one stopped run could carry.

And the claim is still out there. [The July report](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md) has no correction note on the day I write this. [My 27B article](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/) said about ROCm in llama.cpp that I did not go back. I did, twice, and since 2026-12-27 that page has a correction note.

The second door was a search. In November I looked for a 35B model that writes about 200 tok/s on this card and reported that no candidate had a real chance. [The answer was in another engine's model list](https://pd-craft.github.io/r9700/articles/one-vllm-flag-moe-decode-gap/). Ornith 1.5 35B on native Radiance measured about 220 the same afternoon, behind a 10K prompt. (Native Radiance is an engine of its own. vllm-radiance from above is vLLM with kernels by the same developer.)

"I found none" was true. That none had a real chance was a verdict on models I had not seen.

## A correction stays where I put it

The last kind of mistake needs no wrong comparison. A sentence can be right when I write it, and then a new row arrives and nobody reads the sentence again.

My report on [a coding-agent benchmark](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-27-0000-runner-benchmark-unified.md) said "all five local models". Its own list has six. It also gave the sixth one the fastest run of any local model, 1,456 seconds, while three runs in the table were faster, by 7% at most. This model's own two runs differ by as much, so the mistake is small, but "fastest" was still wrong.

Of the 23 notes in that file, 14 are about this one model. My guess is that it joined late and the summary stayed as it was.

Superlatives and counts are the first to go stale. Every new row can make "fastest", "only" and "all five" false without touching them.

It happens between documents too, and corrections have the same problem. The withdrawn depth claim from above is still standing in another finding of the same report; it is on [my list of open errata](https://github.com/pd-craft/r9700/blob/main/docs/ERRATA.md).

My articles were no better. Before writing this I had the newer ones read against the older ones. The 27B article said that the coding test from the first story had prompts of 133K tokens. The newer article on that test found that one of the five tasks had 84K. The older page still had the old sentence on the day I wrote this one.

Appendix B lists six such places on two pages. I corrected all six the same day, each with a dated note on its own page. In three of them a condition got lost on the way: which client, which task, which part of the file. That is what I would look for first when I retell an old result.

## What to check before you publish a comparison

This is the path I want every comparison to take:

```mermaid
flowchart TD
  A["Sentence compares two things"] --> B["Find both rows"]
  B --> C{"Same quantity as the sentence?"}
  C -->|"no"| X["Fix the sentence"]
  X --> S["Search for its copies"]
  S --> B
  C -->|"yes"| D{"Only one thing changed?"}
  D -->|"no"| Y{"Is there a better row?"}
  Y -->|"yes"| B
  Y -->|"no"| N["Do not name a cause"]
  D -->|"yes"| E{"More than one try?"}
  E -->|"no"| Z["Say it was one try"]
  E -->|"yes"| F["Publish with both rows"]
  Z --> F
```

> **Figure 4.** The path of one sentence. The temperature had a better row in the same data. The depth claim did not, and it should have stopped at "do not name a cause" until the next run.

The question to ask depends on the word in the sentence:

| The sentence contains | Ask | It would have caught |
|---|---|---|
| faster, sooner | is this a rate or a waiting time? | the 35B recommendation |
| worse, better | is the reference the same model with one setting changed? | the temperature |
| with depth, with size | was it the same task at every size? | the two-task curve |
| an engine's name | which setup of it? | the two verdicts |
| cannot, none, unusable | how many tries, and what did I not try? | ROCm, the 200 tok/s search |
| fastest, only, all | is it still true with today's rows? | the sixth model |

For the first four, print the rows and not a stored summary. My small script shows how many there are, the mean, the median and each single one:

```bash
python3 bench/core/rowstat.py results.jsonl \
  --field decode_tok_s --where kind=request --group label
```

The same questions work when you read somebody else's benchmark. Often you will not find both rows there. Then keep the absolute numbers that have a setup next to them, and do not repeat the ratio.

When something has to be corrected, put the date and the old claim next to the new one. Then search for the old number everywhere before you close the file. I skipped that last step more than once, and you have just read the result.

## What I did not measure

- **How often I am wrong.** The 85 notes are not 85 errors. Some repeat one correction in several places, and some only narrow a sentence. I have not sorted them by kind, and I have no count of the claims that were checked and held.
- **What the log leaves out.** I chose its 19 entries, so "6 of 19" describes the log and not all my mistakes.
- **What the review missed.** It read reports against their own tables and rows. A mistake that is the same in both would pass.
- **Why ROCm was so slow in July.** I stopped the run and did not repeat it with the same model and version.
- **Whether the checklist works.** I made it from mistakes I already knew. It would have caught these, which proves little about the next one.
- **What is still open.** Some conflicts between my reports are not settled. They are in the errata list, and a claim that is on it should not be quoted yet.

## So, to sum up

1. My instruments need checking, and I have [an article on that](https://pd-craft.github.io/r9700/articles/same-answers-two-grades-broken-grader/). But a working instrument does not protect the sentence I write about it.
2. What is missing is a tool that finds every copy of a claim when one of them changes. For now it is a search and some patience.

## How I measured

This article has no new measurement. Every number comes from a public report or its result rows, or is derived from them as listed below. The machine and the general method are on the [method page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/). Writing speed is what benchmark tools call decode, reading speed is prefill.

| Story | Date | Models and software |
|---|---|---|
| Writing speed and waiting time; temperature | 2026-07-14 to 15 | `Qwen3.6-27B-MTP-Q4_K_M` with a 16-bit KV cache, `unsloth/Qwen3.6-27B-Q6_K` with an 8-bit one, `Qwen3.6-35B-A3B-UD-Q4_K_M` with a 16-bit one; llama.cpp Vulkan b9950, draft head on, window 163,840; 5 tasks, 3 answers each |
| Two tasks as one curve | 2026-09-11 and 12 | `RedHatAI/Qwen3.8-27B-INT4` at `bf08f3db` on `stilldeadcode/vllm-radiance:0.9.3` (vLLM 0.27.1), draft head on, 8 draft tokens per step as the upper limit in the second and third test. The result files do not record its KV cache type, nor the draft setting of the first test. llama.cpp Vulkan with `Qwen3.8-27B` Q4_K_XL, 8-bit KV cache, draft head on. Second test: temperature 0.2, one server start per engine |
| Two hipfire setups | 2026-09-10 | hipfire 0.3.0-beta `800ddf7` on ROCm 7.13 with `qwen3.8:27b-mq4-pro`; llama.cpp Vulkan `6fdd0ac` with `Qwen3.8-27B-UD-Q4_K_XL`, 8-bit KV cache, draft head on |
| ROCm in llama.cpp | 2026-07-13, 2026-07-19, 2026-09-11 | Qwen3.6-27B on a ROCm build that the report calls b9950; `gemma-4-31B-it-qat-UD-Q4_K_XL` with an 8-bit KV cache on the build in the directory `b9949-rocm`; `Qwen3.8-27B-UD-Q4_K_XL` on b10909. My reports give that July directory two different build names, which is an open item in the errata |
| Search for a fast 35B | 2026-11-04 | `keptn/ornith-1.5-35b-a3b-w4a8` on native Radiance |
| Coding-agent benchmark | 2026-07-27 | the sixth model is `ThinkingCap-27B-Q6_K_L` with an 8-bit KV cache, because with a 16-bit one it did not fit the card |

**The count of notes.** I searched the reports, the research notes and the guides for the marker `CORRECTED 2026-11-23`. It stands 85 times in 21 files, 80 of them in 17 finding reports. The file with 23 of them is the coding-agent benchmark, and 14 of those are about the sixth model: 11 name it, and three correct its "fastest" claim. The numbers count markers, not mistakes. Notes with other dates and other words (superseded, open conflict) are not in it.

**Statistics.** The speeds and times of the July test are averages over 15 answers per setup, as the test's summary file prints them. For the two-task story the text and Figure 2 use means, of two requests in the first test and three in the second. The report quotes the first request of each pair for the first test and medians for the second, so the log below has 56.5 and 48.3 tok/s for llama.cpp where the figure has 57.4 and 49.0.

In the first test the second 32K request was served from the prefix cache, which changes the reading. In the third run, at 32K, seven of the eight requests reused the prefix and the first was cold. The means over all eight are 40.3 tok/s for vllm-radiance and 50.9 for llama.cpp. vllm-radiance wrote the review at 32K with 33.9 tok/s in the first test and 43.8 in the second. I cannot say why; the length of the reply was different.

In the second test 111 to 170 of the 256 tokens of each llama.cpp reply were thinking tokens. The vllm-radiance rows have no such count. So the two engines may have written different kinds of text, which matters more for the comparison between them than for the change with prompt size.

**Figure 3.** The bars are medians, as in the report. The report's medians are of three requests. The file for hipfire without the drafter holds six, in two passes of three. The report used the first pass, and each pass and all six together have the same median, 615.3.

**Derived numbers.** I calculated these from the measured values:

- 2.6 and 3.7 times: 120.1 against 46.1 and 32.6 tok/s; 1.6 and 2.2 times: 156.9 and 212.6 against 96.2 s;
- 2.6 and 3.5 times with the small budget: 156.9 and 212.6 against 60.9 s;
- three answers: 3 × 60.9 = 182.7 s and 3 × 96.2 = 288.6 s;
- the prompt sizes of 133K and 84K: total tokens minus thinking and answer tokens;
- the differences and t values of the temperature table, recomputed from the 15 answers per setup: per-task averages, paired over five tasks. The 2.78 is the usual 5% limit for five pairs;
- plus 17% and minus 15% from 8K to 32K: 43.82 against 37.53 and 49.05 against 57.43 tok/s, the means of Figure 2. The 8 tok/s in its footer is the largest spread at one point, 52.80 to 60.82;
- 7%: 1,456 against 1,361 s, and for the two runs of the sixth model 1,456 and 1,554 s;
- 1.4 and 1.7 times: 858.35 against 615.3 and 497.1 tok/s;
- 92 times: 756 against about 8.1 tok/s, the report's own figure (the rounded values give 93). The report of July 19 says that it did not hold.

The thinking tokens are averages from the summary file: 8,541 for the 35B, 3,666 for the 27B Q6_K and 4,095 for the Q4_K_M. The first word of the answer came after 84.5, 170.7 and 128.6 seconds.

**Measured, but without public result rows.** The July speeds on ROCm stand only in the reports. So do the run times of the coding-agent benchmark.

## Sources

- [Recommendation of July](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-recommendation.md): the table, the wrong ratio, the three tries, with their dated corrections. The file name keeps its first time stamp, July 13; the times in it are from the test of July 14 to 15.
- [The July coding test](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md) and [its summary file](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/summary.md) and [scores](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results/scores_typescript.jsonl): Figure 1 and the temperature.
- [Evaluation of vllm-radiance](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md), findings 16 and 19 to 23, with the rows of the first test ([vllm-radiance](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/radiance-real-32k), [llama.cpp](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results/llamacpp-mtp-real)) and [of the second and the third](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-12-1330-depth-curve-mtp/results).
- [First hipfire comparison](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-rocm713-final.md), replaced by [the final analysis](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md), and [the rows](https://github.com/pd-craft/r9700/tree/main/campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results) of Figure 3.
- [The July serving test](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md): the stopped ROCm run.
- [The search for a faster 35B](https://github.com/pd-craft/r9700/blob/main/docs/research/vllm/2026-11-04-1702-qwen35-35b-a3b-radiance-config-alternatives.md), with its correction of the same day.
- [Open errata](https://github.com/pd-craft/r9700/blob/main/docs/ERRATA.md).

## Reproduce

The figures come from committed files:

```bash
python3 bench/core/figures.py check  --spec docs/articles/s1-4-right-table-wrong-sentence/figures.json
python3 bench/core/figures.py render --spec docs/articles/s1-4-right-table-wrong-sentence/figures.json --png
```

The count of notes, from the root of the repository:

```bash
grep -rhoE 'CORRECTED 2026-11-23' docs/findings docs/research docs/guides | wc -l   # 85
grep -rlE  'CORRECTED 2026-11-23' docs/findings docs/research docs/guides | wc -l   # 21
```

## Appendix A: the correction log

This is a selection and not the whole review: the corrections told above, and others where a claim itself changed. Nine of the 19 entries are dated 2026-11-23, like the 85 notes of the November review; one more was narrowed on that date. "Corrected" is the date of the note. A value is measured unless the entry says derived.

The kinds, with their counts:

- **comparison** (6): the two sides did not match the sentence;
- **slip** (4): a rounding, a unit, a swapped name, a ratio that the rows do not support;
- **untested** (3): a cause or an effect written down before it was tried;
- **limit** (3): "cannot" or "none" concluded from the little I had tried;
- **stale** (2): the summary did not follow the table;
- **note** (1): two right values that look like a conflict.

The last column says whether the correction needed a new run: 11 times no, 7 times yes, once in part.

<!-- ledger: 60 -->
| Corrected | What the report said | What it says now | What had gone wrong | Kind | New run |
|---|---|---|---|---|---|
| 2026-07-12 | [64K tokens is the largest window for the 27B with a 16-bit cache](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-12-0006-27b-maxctx-f16.md) | about 240K (derived); a 200K window loaded | the cache was taken as 260 KiB per token and the model needs 64; 64K was only the largest I had tried | limit | yes |
| 2026-07-16 | temperature 0.3 is significantly worse on the 35B (−8.3 points, t = −4.11) | not resolvable (−7.5, t = −2.60) | compared with another model | comparison | no |
| 2026-07-16 | [a presence penalty slows writing because drafts get rejected](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-16-0927-mtp-sampler-tax.md) | a fixed cost of about 2 ms per token on the processor explains a large part; rejected drafts are the smaller one | a cause written before it was tested | untested | yes |
| 2026-07-16 | [the setting `--spec-draft-p-min` has no effect with the built-in draft head](https://github.com/pd-craft/r9700/blob/main/docs/research/llamacpp/2026-07-16-1016-spec-draft-p-min-mtp.md) | it has an effect on my build | read from source code, not tried | untested | yes |
| 2026-07-16, narrowed 2026-11-23 | [draft settings cause endless thinking](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md) | they change speed. Endless thinking appeared only in runs without a cap and with the draft head on, one try each; the one run without a cap and without the draft head, on another model file, had none. The cause is not settled | a cause written before it was tested | untested | in part |
| 2026-07-19, in a later report | ROCm reads about 92 times slower than Vulkan and is unusable for long prompts | the figure did not hold: about 650 tok/s, falling to 200, with another model. The first report has no note on 2026-12-27 | one stopped run, and its first 12K tokens set against a whole 32K prompt | limit | yes |
| 2026-09-12 | vllm-radiance writes more slowly with depth, and llama.cpp does not | withdrawn. One task at 8K and 32K, medians: vllm-radiance 37.8 and 43.8 tok/s, no trend; llama.cpp 56.5 and 48.3 | two tasks compared as one | comparison | yes |
| 2026-09-12 | llama.cpp's writing speed, 30.0 and 28.2 tok/s from a benchmark tool, behind 2K and 32K tokens, beside vLLM with a draft head | with its own draft head 47.1 for code at 8K and 49.1 for a review at 32K (means of two; two tasks, so not a curve) | two setups under one heading | comparison | yes |
| 2026-11-04 | no 35B has a good chance of 200 tok/s here | Ornith 1.5 35B on native Radiance measured 219.8 at 10K tokens | "not found" written as "does not exist" | limit | yes |
| 2026-11-23 | the 35B gets to a full answer 2.6 to 3.7 times as fast | 1.6 to 2.2 times (derived) | writing speed for waiting time | comparison | no |
| 2026-11-23 | three tries of the 35B take less time than one Q6_K answer | 288.6 against 212.6 s, so more (derived) | time from another setup | comparison | no |
| 2026-11-23 | llama.cpp reads 1.4 times as fast as hipfire, and 1.7 times | both, each with its setup named (derived) | two setups under one name | comparison | no |
| 2026-11-23 | [Qwen3.8 never finished the coding task](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md) | it was Qwen3.6 | two names swapped | slip | no |
| 2026-11-23 | Ornith 1.0 varies [about half as much](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-19-0000-ornith-vs-gemma.md) as the 35B | 7.4 against 12.9 points, a factor of 1.7 (derived) | rounded too far | slip | no |
| 2026-11-23 | [peak memory of 18.7 and 20.7 GiB](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md) | 18,718 and 20,652 MiB, which is 18.3 and 20.2 GiB (derived: converted from MiB) | a unit changed by moving the decimal point | slip | no |
| 2026-11-23 | "all five local models" in the coding-agent benchmark | six | a model missing from the summary | stale | no |
| 2026-11-23 | the sixth model has the fastest run, 1,456 s | three runs are faster: 1,361, 1,371 and 1,405 s | a superlative not checked against the table | stale | no |
| 2026-11-23 | [15.8](https://github.com/pd-craft/r9700/blob/main/docs/research/vllm/2026-11-04-1702-qwen35-35b-a3b-radiance-config-alternatives.md) and [14.22 tok/s](https://github.com/pd-craft/r9700/blob/main/docs/research/vllm/2026-11-04-1630-qwen35-35b-a3b-vllm-rocm-decode-gap.md) for the same three requests | both right: mean and median of 19.22, 14.22 and 14.08 | two statistics that look like a conflict, 11% apart (derived) | note | no |
| 2026-12-04 | [Haiku takes 3.9 times as long](https://github.com/pd-craft/r9700/blob/main/docs/findings/workers/2026-11-05-0814-ornith-use-cases.md) as my local model, median of 15 pairs of runs | 3.66 times (derived) | not supported by the rows; the reason is not recorded | slip | no |

## Appendix B: where older articles were behind newer ones

When I wrote this article on 2026-12-27, neither of the two older pages, [27B engines](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/) and [method](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/), had a correction note for these. Both got one the same day. The last column says what each page has now. The table covers these six places; it does not say that nothing else on the two pages is behind.

| Older article | What it said | What the newer source says | Corrected there, with a note? |
|---|---|---|---|
| 27B engines | the July coding test had prompts of 133K tokens | [one of the five tasks had 84K](https://pd-craft.github.io/r9700/articles/thinking-budget-at-133k-tokens/) | yes; it gives both sizes |
| 27B engines | the coding agent's first request killed about 12 of 21 server starts | [with the agent it was 10 of 18](https://pd-craft.github.io/r9700/articles/gpu-fault-bit-44-one-variable/), 9 of them on the first request; the other starts got prepared prompts | yes; it gives the two groups apart |
| 27B engines | the 4-bit format carries the distance from the 8-bit model (marked there as an inference) | [the file as a whole does](https://pd-craft.github.io/r9700/articles/one-engine-two-four-bit-files/); the format was not separated from the rest of it | yes; it says the file as a whole, still as an inference |
| 27B engines | I did not go back to ROCm in llama.cpp | two later runs, on July 19 and September 11 (told above) | yes; it says that I went back, and names the September run |
| 27B engines, method | the address of a GPU fault was a valid one with a single bit cleared | [the two printed addresses do not show that](https://pd-craft.github.io/r9700/articles/gpu-fault-bit-44-one-variable/). This is an open conflict: the main report still states the claim, with a note | yes, on both pages; neither calls the lost bit proven. The conflict in the report stays open |
| Method | a formula put the largest window at 64K tokens | [the formula gave 55K to 59K](https://pd-craft.github.io/r9700/articles/same-answers-two-grades-broken-grader/), and 64K was the largest window of that run. Both articles say that the formula was wrong | yes; it gives 55K to 59K, and 64K as the largest window that run tested |

## Corrections

- **2026-12-27, the two older articles (the short version, the ROCm story, the section on corrections and Appendix B).** The first version of this page said that my 27B article and my method page still contradicted newer articles in six places, had no correction note and were unchanged. That was true when I wrote it. Both pages were corrected the same day, and each now has a dated note for its places. This page now tells it in the past tense, and Appendix B has a column with what each page says now. No measured value changed.

## Disclosure

I bought the card myself and have no affiliation with AMD, the llama.cpp, hipfire, vLLM or Radiance projects, the image maintainers or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports and calculated the numbers listed as derived; I edit it and I own every claim in it. The reports are in the public repository, and so are the result rows, except for those named in How I measured.
