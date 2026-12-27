<!-- article
id: S1.2
version: 1
updated: 2026-12-27
published: none
-->

# The same 120 answers averaged 24–33 points, then 67–79: my grader was broken

**Seven times my own way of measuring gave me a wrong result, and most of the time nothing looked broken. Each story below ends with the check that would have shown it, or says that I still have none.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

In July I gave two local 27B models, Qwen3.6-27B and a fine-tune of it, six hard TypeScript tasks in ten configurations. An automatic grader scored the answers from 0 to 100. The best configuration averaged 33 points. My report said the local model was far behind the cloud models I used as a reference, explained why, and recommended settings.

Then I graded the same saved answers again, without touching a model. The best configuration averaged 79.

The step that runs the tests had never worked in the first pass. It did not crash the grader. It wrote a zero for every answer, and I explained those zeros as if the model had earned them.

![Ten horizontal dumbbells on one 0 to 100 scale, each joining the score from the broken grader to the score from the repaired grader for the same 12 saved answers. Qwen at 64K context: 26 to 68 with a thinking budget of 1,024 tokens, 28 to 75 with 2,048, 33 to 79 with 4,096. Qwen at 128K: 24 to 68, 30 to 73, 26 to 73, and with an 8-bit KV cache 28 to 71. Qwopus: 27 to 72 at 64K, 25 to 67 at 128K, and 28 to 67 at 128K with an 8-bit KV cache.](img/F1.svg)

> **Figure 1.** Each row is one configuration and the same 12 saved answers, graded twice. The distance between the dots is the grader's fault; no model ran again.

That was the largest of seven such faults I found between July and November. Each time the mistake was in how I measured, not in the model or the engine.

## The short version

- **The result:** a grader whose test step never ran gave my ten configurations averages of 24 to 33 points. The repaired grader gave the same answers 67 to 79.
- **The pattern:** six of the seven faults raised no error. They gave a number or a green light that looked normal enough to explain. Only a prompt that was too long for its window failed where I could see it.
- **The cost:** a wrong report in July, a ranking of compressed models that had to be scored again in November, a speed test thrown away in September, and one depth that is still unmeasured.
- **What to do:** save every raw answer, and give every instrument a question whose answer you already know, right before the real run.
- **What it does not do:** these checks catch the faults I have met. They did not make my later reports free of corrections.

## There was a fault at every step between the prompt and the conclusion

My runs on this card, one AMD Radeon AI PRO R9700, all have the same shape. A prompt is sized for the context window. The engine answers. A script writes a row, a grader scores it, and I compare the rows. It is easy to see the first two steps as the experiment and the rest as bookkeeping.

```mermaid
flowchart TD
  P["Prompt sized for window"] --> E["Engine answers"]
  E --> R["Script writes a row"]
  R --> G["Grader scores it"]
  G --> C["Runs are compared"]
  P -.- sizefault["Size calculated, never tried"]
  E -.- cachefault["Cache answered instead"]
  R -.- flagfault["Flag missed empty answers"]
  G -.- testfault["Tests never ran"]
  G -.- spellfault["Tokens matched by spelling"]
  G -.- gatefault["Gates missed overwritten text"]
  C -.- blockfault["One block, no repeat"]
```

> **Figure 2.** The path of a measurement, with the fault I found at each step. The sections below start at the grader, where the damage was largest, and then follow the others.

My [method page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/) covers the opposite problem: conditions that spoil a good instrument, such as a second process on the card or a single context depth. This article is about the instrument.

## The test step never ran, and the grader wrote a zero for all 120 answers

The grader runs three real tools on every answer. The TypeScript compiler checks types, ESLint checks style, and vitest runs two sets of tests: the ones the model wrote and a hidden set of mine. The two test results carry nearly half of the score.

In [the July run](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md) vitest failed to execute. The script looked for a test summary in its output, found none, and recorded that no test had passed. "No tests ran" and "all tests failed" became the same zero.

What should have stopped me was in the columns:

| Part of the score | Zeros, broken grader | Zeros, repaired grader | Full marks, repaired grader |
|---|---:|---:|---:|
| the model's own tests | 120 of 120 | 6 of 120 | 81 of 120 |
| my hidden tests | 120 of 120 | 3 of 120 | 110 of 120 |
| type check | 82 of 120 | 82 of 120 | 38 of 120 |
| style check | 85 of 120 | 85 of 120 | 35 of 120 |

The checks that ran show ordinary variation, and they come out the same both times. The two that depend on vitest show none at all in the first pass. Ten configurations and six tasks rarely fail in perfect unison.

A constant column is no proof by itself. One small part of the score, a ban on an old test library, was perfect on every answer in both passes, and rightly so. But it is a reason to look at the instrument before the model.

It was easy to miss because the total still looked alive. Types, style and naming kept moving the averages between 24 and 33, so the configurations had an order, and the best one was even the right one. A broken grader that ranks things is much harder to doubt than one that prints zero everywhere.

There was a second hint. A language model had judged the same answers without seeing the scores, and gave the configurations averages of 3.8 to 4.3 out of 5 for design and 3.9 to 4.6 for clarity. Two instruments disagreed about the same code. I wrote that down as a finding about strict tools, when it was a reason to check one of them.

Worse, I explained the noise. [The first report](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth.md) said that at 128K tokens of context a larger thinking budget hurts, because the score fell from 30 to 26. It offered a reason: longer reasoning drifts at depth. On the repaired grader both budgets score 73. I had found a mechanism for an effect that was not there.

The claim about the cloud models went the same way. Their answers had been graded while the tests still ran, so I had compared one working grader with one broken grader. After the repair, the best local configuration lands inside their range and no longer far below it. I would not read more into that, because the cloud models answered without the long context around each task.

The corrected report is dated the same day as the wrong one. Neither says which hint made me grade again. The repair cost about 15 minutes of CPU time and no GPU time, for one reason: every raw answer had been saved. Without them I would have had to run the whole campaign again.

I do not know for certain why vitest failed. It starts several worker processes, and the loaded models had pushed up to about 2 GiB into the machine's own memory. Memory pressure is my suspicion, but the trigger was never logged.

### A test that only checks the order would have passed

The grader already had a self-test in July. It grades three stored solutions, a good one, a mediocre one and a bad one, and [the campaign's README](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-07-13-1657-27b-quality-at-depth/README.md) records that it told them apart. The run script did not call it before the real grading, on the machine and in the state where the grading happened.

Would it have caught this fault? I have no record of anyone running it with the test step disabled, so I worked it out for the July grader, from its recorded self-test scores and its weights:

| Stored solution | Tests running, points | Test step dead, points (calculated) | What the self-test demands |
|---|---:|---:|---|
| good | 100 | 57 | above 90, and every required check perfect |
| mediocre | 36 | 14 | between 30 and 80, not every check perfect |
| bad | 0 | 0 | below 20, not every check perfect |

With the test step dead, the good solution still beats the mediocre one and the mediocre one still beats the bad one. The self-test also asks for that order, and the order alone would have waved the broken grader through. What fails is the level: a solution I know is right gets 57 points. (Today's grader gives partial credit for types and style, so its mediocre score can differ. I have not run it.)

The grader now has three guards. It runs the test files one at a time. When it finds no test summary, it tries once more and then records a grading error, which is not a score. And the run script calls the self-test first and stops if it fails:

```bash
python3 bench/quality/score_typescript.py selftest
# exits with an error unless
#   good:     score above 0.9 and every required check perfect
#   mediocre: score between 0.3 and 0.8, at least one required check not perfect
#   bad:      score below 0.2, at least one required check not perfect
#   and good > mediocre > bad
```

With today's code the July fault would stop the self-test even before it compares points, because a missing test summary is now an error. The self-test covers the start of the grading, and the grading error covers a tool that dies later. In [the next campaign](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md) none of the 210 answers came back with a grading error. That shows a quiet guard, not a working one. I still owe it a run with vitest switched off.

If you build one of these, grade a solution you know is right and one you know is wrong, on the same machine, right before the real run. Then check the level each one gets, and not only which one wins.

## The scorer compared tokens by their spelling, and a model looked far away from itself

In November I wanted to know how much each compressed version of Qwen3.8-27B differs from the 8-bit version. The usual measure is KL divergence. You feed both models the same text and compare the probabilities they give to the next token. Zero means identical, and more means further apart.

I also scored the 8-bit model against a second run of itself. The weights and the engine are the same, so that distance should be almost zero. It is the noise floor: a difference smaller than this means nothing.

[The first scoring](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-11-09-1825-27b-arms-kld.md) and the corrected one read the same saved outputs:

| Scorer | The 8-bit model against its own second run | A 4-bit version (MXFP4) against the 8-bit model |
|---|---:|---:|
| first | 0.1106 | 0.167 |
| corrected | 0.00176 | 0.0638 |

By the first scorer, a model compared with itself gave a distance of the same order as a version with half the bits. The model was fine. The scorer matched tokens by their text, and text is not unique. Among the twenty most likely tokens at one position, llama.cpp prints every control token as an empty string. My script stored them in a dictionary keyed by that string, so they overwrote each other and their probability disappeared.

Between two engines it got worse. vLLM writes the end-of-turn token out as `<|im_end|>` and llama.cpp prints nothing, so the same token looked like a complete disagreement each time a reply ended.

The fix puts all control tokens into one bucket and adds up entries that share a spelling. The floor fell about 60 times. That factor is loose, because the corrected floor has a wide interval of its own, from 0.00072 to 0.00327.

Is the corrected floor low enough? For the 4-bit version, yes: it is about 3% of the distance. The closest version I tested, a 6-bit GGUF, is only 0.0045 away, and there the floor is about 40% of the reading. The report still separates the two, because it compares them position by position and not only by their averages. The first scorer never saw this version, but a floor of 0.1106 would have drowned a distance that small.

The fault was visible only because the batch included that second run of the reference. When you compare models, spend one slot on comparing a model with itself. Since then my script also asks the engines for token ids, which do not depend on spelling. The numbers above are from before that change. The corrected distances of all the versions are in [my article on two 4-bit files](https://pd-craft.github.io/r9700/articles/one-engine-two-four-bit-files/).

## The cache answered in the engine's place, and the speed it reported was too low

You would expect a cache to make a benchmark look too fast. In September mine made it look about 45 times too slow.

I was measuring how fast llama.cpp reads a prompt, with [a small harness](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md) that sent the same prompt of about 6,400 tokens several times. llama.cpp keeps the computed state of the prompt it has just read. On a repeat it had almost everything already and processed only about four tokens.

| Prompt | Tokens actually read | Time to read them, s | Whole request, s | Reported reading speed, tok/s |
|---|---:|---:|---:|---:|
| the same prompt, repeated | about 4 | not recorded | 0.53 | 18.5 |
| unique first line, Qwen3.6-27B | 6,431 | 7.62 | 8.70 | 843 |
| unique first line, Qwen3.8-27B | 6,432 | 7.98 | 8.91 | 806 |

The speed is the number of newly read tokens divided by the server's own reading time, so the rest of the request does not count. With four tokens, fixed costs are all that is left to measure. The request finished in half a second and the report called it slow. Those two facts cannot both describe reading 6,400 tokens, and that contradiction is the thing to look for.

The error can also point the other way. [A July report](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-11-1844-campaign-combo35b.md) records that identical prompts read 2.4 times too fast from the second request on. A formula that counts the whole prompt would do that, though I have not checked that this was the reason.

I threw the September sweep away and put a random id at the start of every prompt. A prefix cache matches from the first token, so a new first line forces a full read. The server also reports how many tokens came from its cache, and that count was zero on every run I kept.

```bash
python3 bench/core/capture_engine.py probe --url http://127.0.0.1:8080/v1 \
  --prompt-file prompt.txt --prefix-mode unique --reps 3   # a new id at the start of each prompt
```

My campaign generator sets this by default. The prober on its own does not, so check yours. And if you want to measure the cache, which matters more for agents, do it on purpose with a conversation that grows. The method page shows how, and [my article on prefix reuse](https://pd-craft.github.io/r9700/articles/prefix-reuse-decides-agent-wait/) has the results.

## A flag and six checks read green because each looked at something else

A signal with a good name is easy to trust. Two of mine answered a narrower question than their name promised.

The first is a flag in my own capture script, `truncated_thinking`. A reasoning model can spend its whole token budget thinking and never answer, and the flag was there to catch that. In [a July comparison of fine-tunes](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md) three replies ran to the 8,192-token limit with an empty answer. The flag said false for all three.

It fired only when the model was still inside its thinking block at the limit. These models had closed the block with their last tokens, so the thinking counted as complete. That the answer was missing was nobody's question.

It mattered for the ranking. Two of the three empty replies belonged to one fine-tune, on easy tasks. Its score said it reasoned badly. The empty replies say it talked too long, and that has a different remedy.

That run sampled at temperature 1.0, which [a later report](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md) calls a mistake, so it does not show how often these models do this. The flag's blind spot is the same at any temperature.

The second is bigger. My coding-agent runner gives a task to a local model and accepts the result only when six checks pass: types, tests, lint, decomposition, functional style and format. In [another July benchmark](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-27-0000-runner-benchmark-unified.md) one task was to add a few keys to an English and a Hungarian translation file.

One model, a fine-tune called ThinkingCap, replaced four working Hungarian translations with English text while it was there. It did this in four of five runs, and all six checks passed.

| Signal | What it reported | What had happened | What it really checked |
|---|---|---|---|
| truncation flag, three replies | not truncated | 8,192 tokens used, no answer | was the thinking block still open? |
| six code checks, four of five runs | all passed | four translations overwritten | does the code compile, pass its tests and follow the style? |

No check looks at existing values. The English file has a declared type and the Hungarian one does not, so the compiler has no reason to compare them, and no test says what a translation should contain.

My written rules ask for a check on missing or renamed keys, but it was never built, and overwritten text would need one more: fail when a value changes that the task did not name. The report names no such check, so this gap is still open.

On paper this model looked strong: few attempts and low token use. Only reading the diff separated it from the others.

For the flag there is a fix. My summary script now counts a reply as a runaway when the engine stopped it at the limit and the answer is empty, whatever the flag says. For checks in general, the useful question is what would have to break for this one to turn red. Then break it once and watch. A gate that has never been red is untested code, and that includes mine.

## Two sizes came from a calculation, and I never tried one that should have failed

This fault sits at the very start, where I decide how large a prompt or a window to try. It happened twice in two days.

In July I calculated how much context Qwen3.6-27B could hold on this card. I assumed that every layer keeps a cache that grows with each token. In this model only 16 of 65 blocks do, and most of the others keep a state of fixed size. The method page tells [that part of the story](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/). Here I care about why the run did not catch it.

[The run](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-12-0006-27b-maxctx-f16.md) recorded four windows with a 16-bit cache, from 48K to 64K tokens, right around the limit the formula gave. All four loaded. The largest was already above what the formula allowed, and that should have been the end of the formula. I decided that my memory budget had been a little cautious, and called 64K the ceiling.

Two much larger windows were meant to run as well. A naming mistake left no usable record of them, and I wrote the conclusion anyway.

| What I calculated | What it said | What happened |
|---|---|---|
| largest window, 16-bit cache | 55K to 59K tokens | 200K loaded, in 31 s |
| test prompt for a 64K window | about 65,019 tokens, fits 65,536 | no answer in all eight configurations |

The 200K window loaded later the same day. The formula was too low by a factor of about 3.4 to 3.6. The load proves that the window can be allocated. It says nothing about memory use or speed at that depth, because neither was recorded.

The second row is from [the day before](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-11-1844-campaign-combo35b.md). I wanted a point at 64K, so I built a prompt of about 65,000 tokens for a server with a window of 65,536. That left around 500 tokens for everything else. No request returned a token, on either backend, in any configuration.

The likely cause is a full window, though the report infers that from the sizes. The report first called it a finding. It was a prompt I had cut wrong, and the 64K point of that test is still missing.

The second case has a guard now: the campaign generator refuses a plan where the prompt plus the longest answer does not fit the window. The first one needs a habit. When you look for a limit, start with a value that should fail. If it loads, the formula is wrong, and you know it after one attempt.

## One block of three runs made it look as if my change saved 41% of the time

The last fault has no bug in it. The instrument was a block of three runs and its average.

In that same runner benchmark I had simplified the harness and wanted to know if this changed the time. One model, a Qwen3.6-27B fine-tune, did the same coding task in blocks of three runs. Between blocks the model was loaded again. Within a harness version, code and settings stayed the same.

Between the versions, one setting moved with the code. The old harness raised the sampling temperature from 0.6 to 0.8 from the third attempt on, and the new one keeps it at 0.6. So I was comparing two ways to retry as well.

| Block | Run 1, s | Run 2, s | Run 3, s | Mean, s |
|---|---:|---:|---:|---:|
| old harness | 363.0 | 505.0 | 758.2 | 542.1 |
| new harness, first block | 224.3 | 485.2 | 245.3 | 318.3 |
| new harness, second block | 252.7 | 699.4 | failed | none, one run failed |

Had I stopped after the first new block, the headline would have been ready: the simpler harness takes 41% less time. Then the same code ran a second block. One run failed, and one of the two that finished took 699 seconds, longer than any run of the first block. A mean without the failed run would flatter the new harness, so I give none.

Another model, Qwen3.6-35B-A3B, shows the same thing with no failure in the way. Nothing changed between its two blocks and all six runs finished, yet the second block took 28% less time than the first. The first block needed two attempts per run on average, and the second passed every run on the first attempt. A block can move that far on its own.

The report pools every finished run of my task, five for each version. On the old side that includes two runs it calls salvaged and does not describe; on the new side the failed run is left out. The difference is 102 seconds with a standard error of 128, so the data cannot tell the two versions apart. The report estimates about 61 runs per version to resolve a gap of that size.

Much of the spread is probably luck with retries. The model samples its answers at random, and the runner lets it try again after a failed check. In the old harness's block all three runs finished, but at least one passed at the first attempt and the slowest needed four. Three runs in one sitting are three draws from a wide distribution.

A cheaper way out is to remove the randomness. With the seed fixed, two runs gave byte-identical output, so two versions that send the same requests can be compared pair by pair. If the change alters the requests, only more runs help. I want at least a second block after a fresh load before I believe a difference in time.

## What to check before you trust your own harness

Every check here has a known right answer. That is the whole idea.

| Instrument | Ask it something you know | Bad sign |
|---|---|---|
| Grader | one correct and one wrong solution, right before the run | the correct one gets less than full marks, or a tool did not start |
| Score columns | the spread of each part, not just the total | the same value on every answer |
| Similarity scorer | the reference against itself | a floor close to your real differences |
| Speed probe | tokens served from the cache | anything above zero on a cold test |
| Flags and gates | one case broken on purpose | it stays green |
| Size formula | one value it says is impossible | it loads |
| Before and after | a second block, or fixed seeds | the blocks differ about as much as the versions |

If you do not have time for all of it, this is my order:

1. Save every raw answer. It is not a check, but it turns a broken grader into minutes of work instead of a lost campaign.
2. Grade a known right and a known wrong solution before each run.
3. Look at one column of your results that should vary, and see if it does.

## What I did not measure

- **How often such faults happen.** These are the seven I found and wrote down. I have no count of the ones I missed.
- **Whether the self-test goes red.** The points with a dead test step are my calculation for the July grader. I have no record of a run with vitest switched off.
- **The July answers under today's grader.** The repaired scores come from the July version, which marked types and style as pass or fail. The grader has given partial credit there since the next campaign, and the ranking could look different.
- **The discarded speed sweep.** Its rows are not in the repository, and the report does not say which model gave the 18.5 tok/s. The cold runs are there.
- **Other graders and engines.** The token-spelling problem needs an engine that prints control tokens as empty text. Look at a raw response from yours before you assume it is safe or broken.

## So, to sum up

1. The dangerous fault is the one that gives a believable number. A crash you notice.
2. I was good at explaining results and slow at doubting them. The moment I start writing a reason for a surprising number is the moment to test the instrument.
3. The guards cover what already went wrong. Later reports still needed corrections, and a coming article collects those. I expect the eighth fault to sit in a tool I trust today.

## How I measured

This article reports no new measurement. Its numbers come from the public reports and result rows of earlier runs on one card, or are derived from them as listed below. Figure 1 is recomputed from the rows. How I measure in general, with the machine and its current software, is on the [method page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/).

| Story | Date | Models and software |
|---|---|---|
| Grader | 2026-07-13, graded again 2026-07-14 | `Qwen3.6-27B-MTP-Q4_K_M` with its draft head, `Qwopus3.6-27B-v1-preview-Q4_K_M` without; llama.cpp Vulkan b9950; 6 tasks, 2 runs each, 10 configurations |
| Scorer | 2026-11-12, 6-bit version 2026-11-13 | Qwen3.8-27B: Q8_0 reference and UD-Q6_K on llama.cpp b11448; `RedHatAI/Qwen3.8-27B-MXFP4` on Sly vLLM 1.11.0; 128 prompts, 32 positions each |
| Cache | 2026-09-10 | `Qwen3.6-27B-Q4_K_M` and `Qwen3.8-27B-UD-Q4_K_XL`; llama.cpp Vulkan build 6fdd0ac; 16-bit KV cache and a 128K window for the first, 8-bit and 130K for the second; 3 runs after a warm-up |
| Flag | 2026-07-12 | four Qwen3.6-27B fine-tunes, five configurations; llama.cpp Vulkan b9950; temperature 1.0; 1 run each, 12 tasks |
| Code checks | 2026-07-27 | `bartowski/bottlecapai_ThinkingCap-Qwen3.6-27B-Q6_K_L.gguf`; 8-bit KV cache in three runs, 16-bit in two; the overwriting happened with both; temperature 0.6 |
| Blocks | 2026-07-27 | `Brian6145/Qwen3.6-27B-Claude-Opus-DeepSeek-Distilled-Imatrix-MTP-GGUF-Q4_K_M.gguf`; in Appendix C also `mradermacher/Qwen3.6-27B-A3B-Coder.Q5_K_M.gguf` and `unsloth/Qwen3.6-35B-A3B-UD-Q5_K_M.gguf`, which is also the other model of the story; temperature 0.6, on the old harness 0.8 from the third attempt |
| Window formula | 2026-07-12 | `Qwen3.6-27B-Q4_K_S.gguf`; llama.cpp Vulkan, b9950 by the campaign plan, not confirmed by the server |
| Prompt size | 2026-07-11 | `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf`; llama.cpp b9950, ROCm and Vulkan |

**Which grader gave the repaired scores.** The July version. It marked types and style as clean or not clean, and the two test parts as the share of tests passed. The code in the repository today gives partial credit for types and style as well, added for the next campaign.

**Derived numbers (INFERRED).** I calculated these from measured values:

- the 39 to 47 points in the title of Figure 1: the smallest and largest difference between the two averages of a configuration;
- the self-test points with a dead test step, for the July grader, which scored types and style as clean or not: it gave the three stored solutions 1.0, 0.36 and 0.0, and the two test parts carry 3 of the 7 weights. The good solution loses both parts, the mediocre one loses its own tests, the bad one has nothing to lose;
- in the scorer story, the 60 times (0.1106 against 0.00176; about 34 to 150 times across the interval), the 3% and the 40%;
- in the cache story, the 45 times: about 44 and 46 times for the two models, reading speed against reading speed;
- the factor of 3.4 to 3.6: 200K against 58.8K and 54.9K tokens;
- in the block story, the 41% (318.3 against 542.1 s) and the 28% (201.7 against 281.2 s), both from blocks where every run finished; the pooled difference and its standard error are the report's calculation.

The formula's 54.9K to 58.8K tokens are a calculation with a wrong layer count. The size of the 64K test prompt is an estimate from its character count. That memory pressure stopped vitest is a suspicion; the 785 to 2,049 MiB of host memory in use, depending on the configuration, are measured.

**Measured, but without public result rows.** For these the report's statement is all there is:

- 18.5 tok/s, the 0.53 s request and the four tokens, from the discarded sweep, and the 2.4 times in the July report;
- the 200K load in 31 s, from the correction note at the top of the report;
- the scorer's first values, 0.1106 and 0.167, from an audit written during the campaign;
- the three empty replies and the overwritten translations;
- the whole block story with Appendix C: every time and attempt count, because that benchmark has no committed rows;
- the self-test scores of the three stored solutions, and the 15 minutes of the second grading.

**Limits of the scorer's floor.** The scorer cuts negative values to zero, which may push the floor up a little. It was measured before the script used token ids. vLLM had also merged some equal spellings on its own side, which the fix cannot undo; that touches the MXFP4 distance, not the llama.cpp floor. The absolute values depend on my prompts and my script, so compare them with each other and not with other published tables.

**Statistics.** Scores in Figure 1 are means of 12 answers. In the cache table each column is its own median of three runs, so tokens divided by time can differ from the printed speed by one. The interval of the scorer's floor is a 95% bootstrap interval over the 128 prompts. In the block story, a mean is given only for a block where all three runs finished. The pooled comparison uses finished runs only: 483.5 s on the old side, with the two salvaged runs, and 381.4 s on the new side. The 61 runs are for 80% power. One run on each version went to a fourth attempt: the old harness finished it, the new one failed. The report calls that one case against one, and no evidence of a regression.

## Sources

Every document this article is written from, in the public repository:

- [`2026-07-13-1657-27b-quality-at-depth-detailed.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md): the voided grade, the second grading and the likely trigger (§1), the grading of the cloud references (§2) and the pass-or-fail style check (§8).
- [`2026-07-13-1657-27b-quality-at-depth.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth.md): the first report, written on the broken grade and marked superseded; the thinking-budget explanation.
- [The grader campaign's result rows](https://github.com/pd-craft/r9700/tree/main/campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results): `scores_typescript.orig.jsonl` (broken) and `scores_typescript_regraded.jsonl` (repaired), the data of Figure 1; `judge_scores.jsonl` and `gpu_peaks.json`, the judge's averages and the host memory. Its [README](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-07-13-1657-27b-quality-at-depth/README.md) (§3) has the self-test's three scores.
- [`2026-07-14-0000-hardest-tasks-27b-vs-35b.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md) and [its campaign README](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/README.md): the three grader guards, the partial credit for types and style, and the 210 answers without a grading error.
- [`2026-11-09-1825-27b-arms-kld.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-11-09-1825-27b-arms-kld.md): the scorer fix (§7.5), the noise floors (§4), the distances (§1, §2) and the limits of the method (§7.3); and [the audit](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-11-09-1825-27b-arms-kld/research/ws3-kld-engine-logprob-audit-2026-11-12.md) that holds the first values.
- [`2026-09-10-0100-hipfire-bench-baseline.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md): the discarded sweep and the cold runs; the rows are in [the campaign's results](https://github.com/pd-craft/r9700/tree/main/campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results).
- [`2026-07-12-1736-27b-finetune-quality.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md): the three empty replies and the flag.
- [`2026-07-13-1138-27b-quality-tuning.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md): the note that temperature 1.0 was a mistake.
- [`2026-07-27-0000-runner-benchmark-unified.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-27-0000-runner-benchmark-unified.md): the overwritten translations (§4.2, §4.5), the harness change (§2.2), the blocks (§3.2, §3.4, §3.5), the fixed seed (§5) and the pruned model (§8.2).
- [`2026-07-12-0006-27b-maxctx-f16.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-12-0006-27b-maxctx-f16.md): the window formula, the four windows and the correction banner.
- [`2026-07-11-1844-campaign-combo35b.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-11-1844-campaign-combo35b.md): the prompt that filled its window, and the 2.4-times inflation.
- Tools: [`score_typescript.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/score_typescript.py) and [`run_capture.sh`](https://github.com/pd-craft/r9700/blob/main/bench/quality/run_capture.sh) (grader and self-test), [`aggregate.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/aggregate.py) (runaway count), [`capture.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/capture.py) (the flag), [`kld_probe.py`](https://github.com/pd-craft/r9700/blob/main/bench/perf/kld_probe.py) (scorer), [`capture_engine.py`](https://github.com/pd-craft/r9700/blob/main/bench/core/capture_engine.py) (prober), [`gen_campaign.py`](https://github.com/pd-craft/r9700/blob/main/bench/core/gen_campaign.py) (window check, unique prefix).

## Reproduce

The repository is [pd-craft/r9700](https://github.com/pd-craft/r9700). The raw model answers of the July campaign are not committed, so the grading itself cannot be repeated from the public files. The two sets of scores can be compared, and the figure rebuilt. The scores print on a scale of 0 to 1; times 100 they are the points of Figure 1:

```bash
D=campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results
python3 bench/core/rowstat.py $D/scores_typescript.orig.jsonl     --field score --group config   # broken grader
python3 bench/core/rowstat.py $D/scores_typescript_regraded.jsonl --field score --group config   # repaired, July version
python3 bench/core/figures.py check --spec docs/articles/s1-2-same-answers-two-grades-broken-grader/figures.json
```

Careful with the default names in that folder. `scores_typescript.jsonl` is a copy of the broken grade, and `summary.md` was made from it and prints the broken scores without a warning. Use `scores_typescript_regraded.jsonl`.

The grader's self-test needs Node.js; it installs its packages on the first run:

```bash
python3 bench/quality/score_typescript.py selftest
```

## Appendix A: the seven faults, with date, provenance and guard

"Automatic" means the check runs without me. "Habit" means I have to remember it.

| Fault | Date | Wrong reading | Corrected reading | Provenance | Guard, and where it lives |
|---|---|---|---|---|---|
| Grader | 2026-07-13 | averages of 24–33, no answer passes every check | averages of 67–79, 15 of 120 pass every check | MEASURED, result rows | automatic: self-test, one retry, then a grading error; `score_typescript.py`, `run_capture.sh` |
| Scorer | 2026-11-12 | floor 0.1106, MXFP4 0.167 | floor 0.00176, MXFP4 0.0638 | MEASURED; the first pair from the audit, the second from score files | automatic: control tokens in one bucket, token ids for new runs; `kld_probe.py`. Habit: a second run of the reference |
| Cache | 2026-09-10 | 18.5 tok/s | 806 and 843 tok/s, two models | MEASURED; the wrong value from the report only | automatic in campaigns made by `gen_campaign.py`: random id at the start of each prompt. Habit: reading the cached count |
| Flag | 2026-07-12 | no truncated reply | three replies without an answer | MEASURED, report | automatic: limit reached and no answer; `aggregate.py` |
| Code checks | 2026-07-27 | six of six passed | four translations overwritten in 4 of 5 runs | MEASURED, report | none; reading the diff is a habit |
| Sizes | 2026-07-11, 2026-07-12 | a ceiling of 64K; a prompt that fits | 200K loads; no reply in eight configurations | MEASURED; the 200K load from the report only; the full window as cause is INFERRED | automatic for prompts: prompt plus answer must fit the window; `gen_campaign.py`. Habit for windows |
| One block | 2026-07-27 | 41% less time | no difference that can be resolved | INFERRED from measured times in the report | habit: a second block after a fresh load; fixed seeds |

## Appendix B: every configuration under both graders

Mean of 12 answers per row, repaired scores from the July version of the grader. "Passes everything" counts the answers that were perfect on types, style, both test sets and, for the two tasks that ask for it, reuse of the existing helper. The 71.5 below is 71.49 before rounding, which is why Figure 1 prints 71.

<!-- ledger: 70 -->
| Configuration | Row label | Broken grader | Repaired grader | Passes everything, broken | Passes everything, repaired |
|---|---|---:|---:|---:|---:|
| Qwen 64K, thinking 1,024 | `un-d64-f16-rb1024` | 26.0 | 67.8 | 0 | 2 |
| Qwen 64K, thinking 2,048 | `un-d64-f16-rb2048` | 27.7 | 74.8 | 0 | 2 |
| Qwen 64K, thinking 4,096 | `un-d64-f16-rb4096` | 32.6 | 79.4 | 0 | 2 |
| Qwen 128K, thinking 1,024 | `un-d128-f16-rb1024` | 24.0 | 68.1 | 0 | 1 |
| Qwen 128K, thinking 2,048 | `un-d128-f16-rb2048` | 30.0 | 73.4 | 0 | 2 |
| Qwen 128K, thinking 4,096 | `un-d128-f16-rb4096` | 25.9 | 72.8 | 0 | 0 |
| Qwen 128K, 8-bit KV, thinking 2,048 | `un-d128-q8-rb2048` | 27.7 | 71.5 | 0 | 2 |
| Qwopus 64K, thinking 2,048 | `jr-d64-f16-rb2048` | 27.3 | 72.3 | 0 | 1 |
| Qwopus 128K, thinking 2,048 | `jr-d128-f16-rb2048` | 25.0 | 66.6 | 0 | 0 |
| Qwopus 128K, 8-bit KV, thinking 2,048 | `jr-d128-q8-rb2048` | 27.9 | 66.7 | 0 | 3 |

One of the 12 answers behind the 73.4 was cut off at its limit of 8,192 tokens, and I count it here with the score it got. [My article on thinking budgets](https://pd-craft.github.io/r9700/articles/thinking-budget-at-133k-tokens/) leaves it out and prints 74.0 for the same configuration: the other 11 answers, averaged per task first and then over the tasks.

## Appendix C: two more models with two blocks on the same coding task

All blocks here ran on the new harness, three runs each, and every run finished. The spread is the population standard deviation. The model of the story is not in this table: its second block had a failed run, so I compute no shift for it, and the shift the report prints for it includes that run.

<!-- ledger: 71 -->
| Model | Block | Succeeded | Mean, s | Spread, s | Shift between blocks |
|---|---|---:|---:|---:|---:|
| `Qwen3.6-27B-A3B-Coder.Q5_K_M.gguf`, a pruned 35B-A3B mixture-of-experts model | 1 | 3 of 3 | 213.4 | 47.8 | |
| `Qwen3.6-27B-A3B-Coder.Q5_K_M.gguf`, a pruned 35B-A3B mixture-of-experts model | 2 | 3 of 3 | 237.1 | 79.3 | +11% |
| unsloth 35B-A3B, `UD-Q5_K_M` | 1 | 3 of 3 | 281.2 | 80.7 | |
| unsloth 35B-A3B, `UD-Q5_K_M` | 2 | 3 of 3 | 201.7 | 36.0 | −28% |

## Appendix D: what a repeat reads on three engines

Each engine in the November batch had one repeat, read here with the corrected scorer:

| Engine | What was repeated | Noise, nats per token |
|---|---|---:|
| llama.cpp | the 8-bit reference, run again | 0.00176 (0.00072 to 0.00327) |
| vLLM, in the Sly container image | the same 4-bit model after a restart, difference between the two distances | 0.000004 |
| Radiance, another inference engine | the same 4-bit model after a restart, difference between the two distances | 0.0 |

The llama.cpp floor is larger partly because the reference was generated token by token while the re-run read the text as a prompt. The report infers that, and that every model in the ranking carries the same difference. A floor between two engines was not measured: no model in the batch ran with the same weights on two of them. So the distance of the MXFP4 build, which ran on vLLM against a llama.cpp reference, includes an unknown share from the engine.

## Glossary

- **KV cache** is the stored attention state of the tokens read so far. A **prefix cache** reuses it when a new request starts with the same tokens.
- **Thinking budget** is the most tokens a reasoning model may spend before it has to answer.
- **KL divergence** measures how far one probability distribution is from another, here in nats per token. Zero means the same.
- **Noise floor** is the difference an instrument reports when there is nothing to find.
- **Q8_0, Q6_K, Q4_K_M** are 8, 6 and 4-bit weight formats of llama.cpp; **MXFP4** is a 4-bit format used with vLLM and Radiance. **GGUF** is llama.cpp's model file format.
- **vitest** and **ESLint** are the common test runner and style checker for TypeScript.

## Corrections

None yet.

## Disclosure

I bought the card myself and have no affiliation with AMD, the llama.cpp, vLLM or Radiance projects, the image maintainers or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports; I edit it and I own every claim in it. The reports named above are in the public repository. The result rows are too, except for the numbers listed under "Measured, but without public result rows" in How I measured.
