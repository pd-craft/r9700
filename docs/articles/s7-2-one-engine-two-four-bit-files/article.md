<!-- article
id: S7.2
version: 1
updated: 2026-12-27
published: none
-->

# Same engine, two 4-bit files of Qwen3.8-27B: one drifts about 7 times further from 8-bit

**I scored twelve setups against the model's own 8-bit file, to see what moves a compressed model away from it. On one engine, changing only the file moved the average distance from 0.0079 to 0.0575. The "7 times" is derived from these two averages.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

I can run Qwen3.8-27B on my AMD card in at least three 4-bit forms, on three engines. All of them load and answer. So which one is still closest to the model I think I am running?

Speed tests do not answer that, and my coding tests are too coarse for it. So in November I measured something narrower: at the same place in the same text, how different is the next token each version would write from what the 8-bit file would write?

I swapped what I could: the file, the engine version, the KV cache, the drafter. My first suspect was the cache. The largest step came from the file.

This is a measure of closeness, not of quality. A model that is further away is different; whether it is worse is another test.

## The short version

- **The result:** on the Radiance engine, the file in the MXFP4 format sits 0.0575 from the 8-bit model (interval 0.0424 to 0.0745). The one in the engine's own IQ4R format sits at 0.0079 (0.0055 to 0.0107). The ratio is derived; I have no paired test for these two. A second MXFP4 build, from another publisher on a vLLM engine, landed in the same range as the first.
- **In plainer terms:** the MXFP4 file would pick another next token than the 8-bit file at about one place in 22, the IQ4R file at one in 79 (derived).
- **What I could not blame:** on llama.cpp the 8-bit KV cache showed no cost, in a test that also changed the window and the slots. A newer engine version and a loaded drafter made no resolved difference, but their intervals leave room for as much as 0.0088. What a drafter does to the text once it drafts is open.
- **What to do:** if you serve this model on Radiance and closeness matters, take IQ4R over MXFP4. What that costs in speed I have not measured. On llama.cpp the 6-bit UD-Q6_K came out closer than the 4-bit UD-Q4_K_XL.
- **The limit:** mostly TypeScript and Python, prompts of 246 to 4,681 tokens, one card, and Radiance and the vLLM image are community builds.

![Ten rows, one dot each with a 95% interval, on an axis of KL divergence from the 8-bit Q8_0 file. llama.cpp: Q8_0 run again 0.0018, UD-Q6_K 0.0045, UD-Q4_K_XL 0.0164. Radiance: IQ4R-L-V4 0.0079, the Quark MXFP4 file 0.0575 on version 1.17.0 and 0.0598 on 1.11.0. Sly vLLM: the RedHat MXFP4 build 0.0638 on version 1.11.0, 0.0607 without a drafter, 0.0562 with a full-precision output layer, and 0.0662 on version 1.8.1. The six MXFP4 intervals run from 0.0389 to 0.0878 and do not touch the others.](img/F1.svg)

> **Figure 1.** The 8-bit file run again, and nine of the twelve setups. The two rows to compare are IQ4R and MXFP4 Quark on Radiance 1.17. Not drawn: a fine-tune in MXFP4 (0.0887, interval 0.0669 to 0.1129), which is a different model, and the two runs of the KV cache test; Appendix A has all twelve.

## The test asks one thing: would it write the same next token?

Before a model writes a token, it gives every possible token a probability. "`return` 70%, `if` 20%, `for` 5%", for example. A compressed copy should give nearly the same list. KL divergence puts the difference between two such lists into one number. Zero means the same list, and more means further apart. The unit is nats per token.

```mermaid
flowchart TD
  A["Prompt cut off mid-text"] --> B["8-bit file continues it"]
  B --> C["32 places in that text"]
  C --> D["Each build reads the same"]
  D --> E["Its 20 likeliest next tokens"]
  C --> F["The 8-bit file's 20"]
  E --> G["Distance at that place"]
  F --> G
  G --> H["Average over all places"]
```

> **Figure 2.** How one build gets its number. The build never writes its own text, so every build is judged on exactly the same words.

The reference is the 8-bit `Q8_0` file from unsloth, on llama.cpp. Every distance here is a distance from that file, not from the original model, whose 16-bit weights would not fit on this card. The prompts are 90 pieces of TypeScript and Python, 14 of English prose and 24 chat turns about code.

What does the number say when there is nothing to find? I ran the reference against itself and got 0.0018, with an interval from 0.0007 to 0.0033. This is the noise floor on llama.cpp. I compared four builds with it place by place, and all four are further out, UD-Q6_K by the smallest step of 0.0027 (interval 0.0018 to 0.0038).

On the other two engines I restarted the server and scored the same file again. On Radiance the score did not move at all, and on vLLM it moved by 0.000004.

I trust that floor now, because it caught me once. The first version of my scorer put the reference 0.1106 away from itself. It matched tokens by their text, and llama.cpp prints every control token as an empty text, so they overwrote each other. [That story is told elsewhere](https://pd-craft.github.io/r9700/articles/same-answers-two-grades-broken-grader/); the numbers here come from the repaired scorer.

## On Radiance I changed only the file, and the distance went from 0.0079 to 0.0575

Radiance is a native inference engine for AMD cards by the developer StillDeadcode, with its own file type. I ran two such files of Qwen3.8-27B, both in 4 bits. One is made from the MXFP4 weights prepared with Quark, AMD's quantisation tool. The other uses IQ4R, the project's own format, in the variant `IQ4R-L-V4`.

This is the cleanest pair I have. [The recorded start commands](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-11-09-1825-27b-arms-kld/results/forced-20261112-093746) differ in the model file, its folder and the name it is served under, and in nothing else. Same image, same 8-bit KV cache, same window, same drafter setting. How do they compare at the same 4,096 places?

| Compared with the 8-bit file | IQ4R | MXFP4 (Quark) |
|---|---:|---:|
| Average distance, nats per token | 0.0079 | 0.0575 |
| 95% interval | 0.0055 to 0.0107 | 0.0424 to 0.0745 |
| Distance at the middle place (median) | 0.000035 | 0.000394 |
| Distance that 90% of places stay below | 0.0076 | 0.0874 |
| Places where the favourite next token differs (derived) | 52 | 184 |
| File size, GB | 18.70 | 19.38 |

The average is about seven times larger. Take that as a size and not as a precise factor: between the near and the far ends of the two intervals, the ratio runs from about 4 to 13. All these ratios are my own division of the measured rows. A place-by-place test of this pair would be better, but the report does not hold one, and the raw probabilities it needs are not in the repository.

Averages like this one also hang on a few hard places. An audit of the engines' probabilities reports that 47 to 49% of the distance sits in the top 1% of the places; it does not say for which setups. So is the gap only about those few? No. At the middle place, and at the point that nine out of ten places stay below, the MXFP4 file is about 11 times further out (derived).

The fifth row is the easiest to picture; like everything I say about it here, it is derived. The MXFP4 file would have picked a different next token at 184 places, about one in 22. The IQ4R file did so at 52, about one in 79, and even the 8-bit file run again did it at 22. Between the two files that is a factor of 3.5, not seven, because probabilities can drift a long way without changing the winner.

Size does not explain it. The MXFP4 file is the larger of the two. Both carry the drafter inside, so I cannot give the exact bits per weight.

Why is one file so much closer? I did not take the files apart, so I do not know. MXFP4 stores each weight as a very small floating-point number, and a whole block of them [shares one scale](https://pd-craft.github.io/r9700/articles/one-vllm-flag-moe-decode-gap/). A coarse grid like that is a plausible cause, not a tested one. So read "the file" as the whole recipe: the number format, the way it was prepared, and the engine code that runs it.

## Another engine and another publisher landed in the same range

Could Radiance simply be bad at MXFP4? To check that I needed MXFP4 somewhere else. `ghcr.io/slybase/vllm-sly-radiance`, Sly for short, is a community image of vLLM built for this card. It ran RedHat's build of the format, `RedHatAI/Qwen3.8-27B-MXFP4`.

It scored 0.0638 (interval 0.0461 to 0.0839). Six of my seven MXFP4 setups, on both engines, fall between 0.0562 and 0.0662. The seventh is the fine-tune at 0.0887, and there the training may move the model as well. The better test compares two setups place by place, because then a hard prompt is hard for both sides:

![Two rows, each a difference with its 95% interval, against RedHat's MXFP4 build on Sly vLLM. IQ4R on Radiance: −0.0558, interval −0.0746 to −0.0398, far left of zero. Quark's MXFP4 file on Radiance: −0.0063, interval −0.0163 to +0.0040, across zero.](img/F3.svg)

> **Figure 3.** Two Radiance setups, each compared with the same RedHat build on Sly vLLM. For Quark's MXFP4 the interval includes zero, so the test cannot say which of the two builds is closer to the 8-bit file.

IQ4R was closer than the RedHat build on all 128 prompts, although that pair changes file and engine together. Between the two MXFP4 builds nothing is resolved. "Not resolved" is not "equal": the Radiance build could still be as much as 0.0163 closer. Even that is less than a third of the gap to IQ4R (derived).

So I read the file as carrying the distance, in the whole sense from above. [The report](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-11-09-1825-27b-arms-kld.md) names the format, but I did not separate the format from the rest of the file. Both readings are inferences. I never ran one identical file on two engines, so what an engine adds on its own has no number here.

A rough argument limits how large that can be. Both Radiance files were compared with a reference from llama.cpp, so both carry whatever the change of engine adds. The IQ4R total is 0.0079. An effect common to both files has to be small enough to fit in there.

## The 8-bit KV cache showed no cost on llama.cpp, but the window and the slots changed with it

[Unsloth's published distances](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs#divergence-300-32) for their GGUF files, as I read them off a chart, are about half of mine (derived). My two llama.cpp builds ran with an 8-bit KV cache and the reference with a 16-bit one, so the cache was my main suspect. I ran both files again with a 16-bit cache. Those runs also had a smaller window and one slot in place of two, so the test changes more than the cache.

On UD-Q6_K nothing is resolved (−0.00003, interval −0.00031 to +0.00031). On UD-Q4_K_XL the run without the 8-bit cache is the further one, by 0.0009 (0.0002 to 0.0018). So at these lengths the test shows no cost of the 8-bit cache, though the window and the slots could hide a small one. Why Unsloth's values are lower I do not know. They measured other texts, so I compare my numbers only with each other.

I put the other settings through the same comparison:

![Six rows, each a difference in distance from Q8_0 with its 95% interval. Full-precision against 4-bit output layer: −0.00451, interval −0.00578 to −0.00325; window and slot count differ too. 16-bit against 8-bit KV cache on UD-Q4_K_XL: +0.00087, interval +0.00015 to +0.00176, so the 16-bit run is slightly further. The same on UD-Q6_K: −0.00003, interval −0.00031 to +0.00031. Drafter loaded against none: +0.00312, interval −0.00017 to +0.00651. Radiance 1.11 against 1.17: +0.00231, interval −0.00072 to +0.00541. Sly 1.8.1 against 1.11.0: +0.00243, interval −0.00330 to +0.00884. The last four intervals include zero.](img/F4.svg)

> **Figure 4.** Six swaps, on a much finer scale than Figure 1. Only the two engine versions are swaps of a single thing. The other four rows also changed the window, and the first three the number of slots.

**The engine version.** The older releases of Radiance and of Sly both scored slightly further out, and neither difference is resolved. A shift as large as 0.0054 on Radiance or 0.0088 on Sly could still hide in the intervals.

**The output layer.** This last step of the model turns its internal state into token probabilities, and my Sly profile stores it in 4 bits. The run at full precision came 0.0045 closer (interval 0.0032 to 0.0058). It also had a window of 8,192 in place of 110,000 tokens, and one slot in place of two, so I cannot say how much of that belongs to the output layer.

## This test cannot see a drafter at work

A drafter is a small model that guesses several tokens ahead, and the large model keeps the guesses it agrees with. My test asks for one token at a time, so nothing is ever drafted. The drafter row in Figure 4 covers only loading it, on a server that also had a larger window, and there the average is not resolved.

That does not make the two servers the same. At none of the 4,096 places did they return identical probabilities, while a restart of one and the same server repeated 4,083 of them. Measured against each other they are 0.0097 apart, and the cause is unknown.

So I also let the same two servers write freely, always the likeliest token. All 16 texts became different, half of them within about 69 tokens. Is that the drafter? I cannot say: two runs without a drafter may split too, and I did not do that control. Up to the split the two were 0.0059 apart (interval 0.0028 to 0.0144).

## I have not shown that the closer file is better at the job

It is tempting to read Figure 1 as a quality ranking. I have one result of my own that warns against it. In July I gave four GGUF files of the older Qwen3.6-27B, from 4 to 6 bits, [the same five hard TypeScript tasks](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md), three times each. Four of the tasks came with about 133K tokens of context, the fifth with about 84K. That test [has its own article](https://pd-craft.github.io/r9700/articles/thinking-budget-at-133k-tokens/).

The average scores ran from 69.8 to 80.9 out of 100, with intervals that overlap, and no file was significantly better or worse than the plain Q4_K_M. With five tasks the test can only see gaps of about 12 points or more, so it does not show that precision is useless either. I have no distances for these older files, so I cannot lay the two tests over each other.

Whether MXFP4 at 0.06 writes worse code than IQ4R at 0.008 is a question for a coding test, and I have not run that test on these files. What the distance is good for is ruling things out. If a setting does not move the next token on text like yours, look elsewhere for the reason your model got worse.

## What to run

This holds for Qwen3.8-27B on one R9700, with prompts of 246 to 4,681 tokens, mostly code. It is a choice by closeness only, inside the engine you already use:

| Your situation | Choice | Distance | 95% interval | The catch |
|---|---|---:|---:|---|
| llama.cpp, and memory allows it | UD-Q6_K, 8-bit KV | 0.0045 | 0.0030 to 0.0063 | nearly fills the card at a 260,000-token window |
| llama.cpp, smaller file | UD-Q4_K_XL, 8-bit KV | 0.0164 | 0.0095 to 0.0251 | further out than UD-Q6_K on 94% of prompts |
| Radiance | IQ4R-L-V4 over MXFP4 | 0.0079 | 0.0055 to 0.0107 | speed cost not measured here; scored on 1.17.0 with the `fp8` cache, which 2.x refuses |
| Sly vLLM with MXFP4 | full-precision output layer | 0.0562 | 0.0389 to 0.0757 | scored only with an 8,192-token window and one slot, where the 4-bit run had 110,000 and two; 1.76 GiB more weights (derived) |

**Radiance.** I now run 2.3.0, which loads the IQ4R file with an integer 8-bit cache in place of `fp8`. I have not scored that. The model card says that 1.16.0 and older refuse the file; I did not test it.

What does the closer file cost in speed? I have not measured it well enough to print a number here: I have one pilot with two requests per file, usable for decode at a single depth, and that makes no comparison. [The story of my 27B engine tests](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/) shows those pilot rows beside the speeds of the other engines. Read them as a first look; my report keeps them as pilot data and not as a result.

**Sly vLLM.** Whether the full-precision output layer still fits with a window you can work in, and what it costs in speed, I did not measure.

**llama.cpp.** UD-Q6_K took 31,008 of 32,624 MiB once it was loaded with that window, split over two slots. If you do not need a window that long, a shorter one leaves more room.

You will notice that I do not rank IQ4R against the two llama.cpp files, although all three numbers are in the table. They differ in the file, the engine and the KV cache at once, and then I cannot say what a difference means. The report has a paired test for both pairs; I use neither here.

This is the llama.cpp command. [The full start commands](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-11-09-1825-27b-arms-kld/results) of every setup are recorded with the results:

```bash
llama-server -m Qwen3.8-27B-UD-Q6_K.gguf -c 260000 -np 2 -ngl 99 -fa on -ctk q8_0 -ctv q8_0
```

On Radiance the choice is the model file, `qwen3.8-27b-iq4r-l-v4.rad`. On Sly, leave the variables `RADIANCE_LMHEAD_FP8` and `RADIANCE_LMHEAD_INT4` unset to keep the output layer at full precision.

## What I did not measure

- **Long context.** No prompt was longer than 4,681 tokens. An 8-bit KV cache may cost more at 100K, and nothing here speaks for that.
- **Other text.** Two code bases, my own English reports and chat turns about code. No other programming language, no mathematics, no other human language.
- **The original model.** Every distance starts at the 8-bit file. How far that file is from the original weights, I did not measure.
- **What the engine adds.** No identical file ran on two engines. Radiance and Sly are not strangers either. By its README, as [my November report](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-11-04-1746-ornith15-radiance-vs-sly-35b-27b.md) sums it up, Sly is built on `vllm-radiance`, a vLLM with kernels by the Radiance developer. It credits the native engine only for one ported policy. I did not compare the code.
- **The 8-bit float cache of Radiance and Sly.** The cache test above is for llama.cpp only. `fp8` is a different type, its cost is inside the numbers of those two engines, and I cannot separate it.
- **The versions I run today.** Neither Radiance 2.3.0 nor my current Sly image, 1.14.1, has been scored.
- **Stability.** A larger file of the IQ4R family, `IQ5R-S-V4`, crashed once with a GPU memory fault on Radiance 1.17.0 in a long coding session. `HIP_FORCE_DEV_KERNARG=0` was set, so [my workaround for an earlier GPU fault on vLLM](https://pd-craft.github.io/r9700/articles/gpu-fault-bit-44-one-variable/) did not prevent this one. IQ4R has no recorded fault, but I logged no session like that for it.
- **Quality.** Nothing here says which file writes the better code.

## So, to sum up

1. "4-bit" is not one thing. Look at which file you load, not only at the number of bits.
2. What is missing is a place-by-place test of the two Radiance files, and a coding test on the same pair. Until then, IQ4R is the closer of the two. The better one, I do not know.

## How I measured

How I measure in general is on the [method page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/). This is the setup of the fidelity run, 2026-11-12 and 2026-11-13:

| Item | Value |
|---|---|
| Card | AMD Radeon AI PRO R9700, 32 GB (32,624 MiB), `gfx1201`; `HSA_OVERRIDE_GFX_VERSION=12.0.1` |
| Host | Ryzen 5 3600, 31 GB RAM, Ubuntu 24.04, kernel 7.0.0-38, ROCm 10.1, Mesa 26.2.4 |
| Reference | `Qwen3.8-27B-Q8_0.gguf` from unsloth; llama.cpp `b11448-ab09ea4`, Vulkan; 16-bit KV, window 32,768, one slot |
| llama.cpp builds | `Qwen3.8-27B-UD-Q6_K.gguf`, `Qwen3.8-27B-UD-Q4_K_XL.gguf`, file revisions not recorded; same binary; 8-bit KV (`q8_0`), window 260,000, two slots; for the cache test 16-bit KV, window 32,768, one slot |
| Radiance | `stilldeadcode/radiance:1.17.0` and `1.11.0`; 8-bit float KV (`fp8`), window 260,000, two sequences, 7 draft tokens, `--gpu-headroom-mib 596`, `HIP_FORCE_DEV_KERNARG=0` |
| Radiance files | `qwen3.8-27b-iq4r-l-v4.rad` from `StillDeadcode/qwen3.8-27b-iqr-v4` at `e5f1b3ef`; `qwen3.8-27b-mxfp4.rad`, made from the Quark-AWQ-MXFP4 weights, from `StillDeadcode/qwen3.8-27b-mxfp4` at `60bd4139` |
| Sly vLLM | `ghcr.io/slybase/vllm-sly-radiance:1.11.0-rocm10.1` (vLLM 0.32.0) and `1.8.1-rocm10.1`; `fp8` KV; window 260,000 and two sequences with the drafter, 110,000 and two without, 8,192 and one for the full output layer |
| Sly model | `RedHatAI/Qwen3.8-27B-MXFP4` at `16a86728`; drafter `syvai/Qwen3.8-27B-DFlash2-W4A16` at `4d30ec73`, 7 draft tokens |

**The score.** The reference continued each of 128 prompts with its likeliest token, for at most 512 tokens. At 32 evenly spaced places every build got the same text and returned its 20 likeliest next tokens with their probabilities. The distance is computed over the reference's 20, plus one bucket for the rest. This is roughly a lower bound of the full KL divergence. Every build has 4,096 places and no failed prompt.

**The intervals.** They come from a bootstrap that resamples whole prompts, 2,000 times. For a comparison of two builds I take the difference at each place first and then resample. "Resolved" means that the 95% interval of this difference excludes zero.

**The pair in the title has no paired test.** The claim rests on the two separate intervals of the Radiance files, which do not touch, and on the paired test of IQ4R against the RedHat build. The range from 4 to 13 divides the near ends and the far ends of the two intervals; it is not a confidence interval of the ratio.

**The version of the scorer.** All scores here come from the repaired scorer, which matched tokens by their text with all control tokens in one bucket. The tool now matches by token number for new runs. Values from a new run can therefore differ a little.

**Limits of the scorer.** It cuts negative values to zero, which may push the noise floor up a little. Radiance and vLLM had also merged some equal spellings on their own side, which the fix cannot undo: on about 9 to 10% and 3% of the places they return fewer than 20 entries. The report expects a small effect, which is an estimate. vLLM returns its raw scores rounded to `bf16`; that is how the engine works, so it belongs to its distance. Each engine's prompt was checked by its length in tokens, not token by token. The reference was generated token by token while every build read the text as a prompt; the llama.cpp floor contains that difference as well. Of the 90 code prompts, 34 are test files.

**The speed pilot.** The campaign also holds a speed pilot, two requests per file at each of two depths; at the shorter one most replies stopped too early to give a decode speed. The report keeps those rows as pilot data, and I print none of them.

**Measured, but without public result rows.** For these the report or its audit is all there is: the prompt lengths of 246 and 4,681 tokens, the first scorer's 0.1106, the share of the top 1%, the counts of identical places and the 0.0097 between the two Sly servers, and the crash of `IQ5R-S-V4`.

**Not measured by me.** Unsloth's values are read off their chart, from my research notes. That 1.16.0 and older refuse the IQ4R file is the statement of the model card. The host's software versions come from my setup notes. The numbers marked as derived are worked out in Appendix D.

## Sources

Every document this article is written from, in the public repository unless marked:

- [`2026-11-09-1825-27b-arms-kld.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-11-09-1825-27b-arms-kld.md): the main report. Scores (§2, §12.1), paired differences (§12.2), noise floors (§4), drafter (§5), output layer (§6), method and scorer fix (§7), comparison with Unsloth (§7.9), files and memory (§12.4).
- [The campaign's results](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-11-09-1825-27b-arms-kld/results): the score and difference files behind Figures 1, 3 and 4, the speed pilot, and the recorded start commands.
- [The audit of the engines' probabilities](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-11-09-1825-27b-arms-kld/research/ws3-kld-engine-logprob-audit-2026-11-12.md): the first scorer's values, the share of the top places, the two Sly servers and the limits of each engine.
- [`2026-07-14-0000-hardest-tasks-27b-vs-35b.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md): the coding scores of four GGUF files. It gives one prompt length for all five tasks; the fifth was shorter, as the article on that test explains.
- [`2026-11-04-1746-ornith15-radiance-vs-sly-35b-27b.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-11-04-1746-ornith15-radiance-vs-sly-35b-27b.md): what Sly is built on, taken from its README.
- [`UPGRADES.md` of the Radiance setup](https://github.com/pd-craft/r9700/blob/main/stack/serve/radiance/UPGRADES.md): what 2.x refuses and what the model card says; [the version list](https://github.com/pd-craft/r9700/blob/main/docs/guides/vllm/versions.md): what I run today.
- Unsloth, [Dynamic 3.0 GGUFs](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs#divergence-300-32) (external): the published distances.
- Articles on this site: [the broken grader and the first scorer](https://pd-craft.github.io/r9700/articles/same-answers-two-grades-broken-grader/), [the 27B engine journey](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/), [the MXFP4 format in the vLLM flag story](https://pd-craft.github.io/r9700/articles/one-vllm-flag-moe-decode-gap/), [the July coding test](https://pd-craft.github.io/r9700/articles/thinking-budget-at-133k-tokens/), [the GPU fault and the variable](https://pd-craft.github.io/r9700/articles/gpu-fault-bit-44-one-variable/).
- Tools: [`kld_probe.py`](https://github.com/pd-craft/r9700/blob/main/bench/perf/kld_probe.py) (fetch and score), [`kld_calibration.py`](https://github.com/pd-craft/r9700/blob/main/bench/perf/kld_calibration.py) (the prompts), [`run-forced.sh`](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-11-09-1825-27b-arms-kld/run-forced.sh) (the run).

## Reproduce

The scores and the differences are in the repository; the raw probabilities behind them are not. This prints every score and rebuilds the figures:

```bash
R=campaigns/perf/2026-11-09-1825-27b-arms-kld/results
jq -c '[.label, .kl_nats_per_tok, .ci95_nats, .top1_agreement]' $R/forced-*/kld-forced-final.d/kldf2-*.json
jq -c '[.label_a, .label_b, .diff_nats_per_tok, .ci95_nats]' $R/forced-*/kld-diffs.d/diff2-*.json
python3 bench/core/figures.py check --spec docs/articles/s7-2-one-engine-two-four-bit-files/figures.json
```

The labels are my short names; Appendix A gives them. A new run needs the card free, port 8000 unused, a plain terminal and the model files. The paths in the scripts are those of my machine, and the run adds a few short speed probes:

```bash
ARMS="q8 q8f b c" campaigns/perf/2026-11-09-1825-27b-arms-kld/run-forced.sh
```

## Appendix A: every score

Distance from the 8-bit file in nats per token, 128 prompts and 4,096 places in every row, no failed prompt. "Same favourite" is the share of places where both put the same token first. The first column counts the twelve setups; the rows without a number are the reference run again and two server restarts.

<!-- ledger: 60 -->
| Setup | Label | Build | Engine | KV | Distance | 95% interval | Median | 90% point | Same favourite |
|---:|---|---|---|---|---:|---:|---:|---:|---:|
| – | `q8f` | Q8_0, run again | llama.cpp b11448 | f16 | 0.00176 | 0.00072 to 0.00327 | 0.000002 | 0.00055 | 99.5% |
| 1 | `q6k` | UD-Q6_K | llama.cpp b11448 | q8_0 | 0.00448 | 0.00295 to 0.00628 | 0.000014 | 0.00322 | 99.0% |
| 2 | `q6kf16` | UD-Q6_K | llama.cpp b11448 | f16 | 0.00445 | 0.00287 to 0.00627 | 0.000015 | 0.00327 | 99.0% |
| 3 | `q4kxl` | UD-Q4_K_XL | llama.cpp b11448 | q8_0 | 0.01636 | 0.00948 to 0.02505 | 0.000045 | 0.01047 | 98.1% |
| 4 | `q4kxlf16` | UD-Q4_K_XL | llama.cpp b11448 | f16 | 0.01722 | 0.00984 to 0.02657 | 0.000044 | 0.01065 | 98.1% |
| 5 | `c` | IQ4R-L-V4 | Radiance 1.17.0 | fp8 | 0.00794 | 0.00554 to 0.01070 | 0.000035 | 0.00764 | 98.7% |
| 6 | `b` | MXFP4 Quark | Radiance 1.17.0 | fp8 | 0.05752 | 0.04242 to 0.07447 | 0.000394 | 0.08743 | 95.5% |
| – | `bf` | the same, server restarted | Radiance 1.17.0 | fp8 | 0.05752 | 0.04242 to 0.07447 | 0.000394 | 0.08743 | 95.5% |
| 7 | `a` | MXFP4 Quark | Radiance 1.11.0 | fp8 | 0.05982 | 0.04302 to 0.07912 | 0.000404 | 0.08418 | 95.6% |
| 8 | `d` | MXFP4 RedHat, drafter | Sly vLLM 1.11.0 | fp8 | 0.06379 | 0.04614 to 0.08386 | 0.000408 | 0.08380 | 95.4% |
| 9 | `d0` | MXFP4 RedHat, no drafter | Sly vLLM 1.11.0 | fp8 | 0.06066 | 0.04329 to 0.08026 | 0.000386 | 0.08155 | 95.5% |
| – | `d0f` | the same, server restarted | Sly vLLM 1.11.0 | fp8 | 0.06067 | 0.04329 to 0.08026 | 0.000386 | 0.08155 | 95.5% |
| 10 | `dfh` | MXFP4 RedHat, full output layer | Sly vLLM 1.11.0 | fp8 | 0.05615 | 0.03887 to 0.07566 | 0.000296 | 0.06676 | 96.1% |
| 11 | `d181` | MXFP4 RedHat, drafter | Sly vLLM 1.8.1 | fp8 | 0.06622 | 0.04757 to 0.08778 | 0.000466 | 0.08956 | 95.3% |
| 12 | `e` | a fine-tune in MXFP4 | Sly vLLM 1.8.1 | fp8 | 0.08870 | 0.06689 to 0.11294 | 0.000489 | 0.13009 | 94.4% |

The last row is `slybase/Swift-1.5-Qwen3.8-27B-heretic-MXFP4-GPTQ`, a fine-tune of the model with its own quantisation. It sits furthest out, also when the engine version is held equal. A fine-tune is meant to differ from its base, and I cannot separate the training from the quantisation, so the story only names it.

## Appendix B: the paired differences

First build minus second, at the same places. A negative value means that the first is closer to the 8-bit file. Two pairs of the report are left out here, IQ4R against UD-Q6_K and IQ4R against UD-Q4_K_XL, for the reason given under What to run.

<!-- ledger: 61 -->
| First | Second | Difference | 95% interval | Resolved | Prompts where the first is closer |
|---|---|---:|---:|---|---:|
| `q6k` | `q8f` | +0.00272 | +0.00177 to +0.00376 | yes | 6.3% |
| `c` | `q8f` | +0.00619 | +0.00420 to +0.00853 | yes | 2.3% |
| `q4kxl` | `q8f` | +0.01460 | +0.00798 to +0.02324 | yes | 1.6% |
| `d` | `q8f` | +0.06203 | +0.04440 to +0.08182 | yes | 0.0% |
| `q6k` | `q4kxl` | −0.01188 | −0.01975 to −0.00587 | yes | 93.8% |
| `c` | `d` | −0.05584 | −0.07457 to −0.03978 | yes | 100.0% |
| `b` | `d` | −0.00627 | −0.01632 to +0.00404 | no | 55.5% |
| `b` | `d0f` | −0.00315 | −0.01306 to +0.00763 | no | 53.1% |
| `d181` | `b` | +0.00870 | −0.00186 to +0.01936 | no | 45.3% |
| `dfh` | `d0` | −0.00451 | −0.00578 to −0.00325 | yes | 79.7% |
| `q4kxlf16` | `q4kxl` | +0.00087 | +0.00015 to +0.00176 | yes | 49.2% |
| `q6kf16` | `q6k` | −0.00003 | −0.00031 to +0.00031 | no | 46.9% |
| `q4kxlf16` | `q6kf16` | +0.01277 | +0.00612 to +0.02150 | yes | 7.0% |
| `d` | `d0` | +0.00312 | −0.00017 to +0.00651 | no | 39.1% |
| `a` | `b` | +0.00231 | −0.00072 to +0.00541 | no | 50.0% |
| `d181` | `d` | +0.00243 | −0.00330 to +0.00884 | no | 39.1% |
| `e` | `d181` | +0.02248 | +0.00548 to +0.03881 | yes | 22.7% |
| `d0f` | `d0` | +0.000004 | 0.00000 to +0.00001 | no | 5.5% |
| `bf` | `b` | 0.00000 | 0.00000 to 0.00000 | no | 0.0% |

The rows against `q8f` only ask whether a build is further out than the noise floor. In the rows `c` against `d` and `b` against `d`, the engine changes together with the file.

## Appendix C: files and memory

| Build | Size of the file, bytes | Memory in use after loading, MiB |
|---|---:|---:|
| Q8_0, 16-bit KV, window 32,768 | 29,047,086,048 | 29,790 |
| UD-Q6_K, 8-bit KV, window 260,000 | 21,983,677,344 | 31,008 |
| UD-Q4_K_XL, 8-bit KV, window 260,000 | 17,559,178,144 | 26,062 |
| IQ4R-L-V4 on Radiance, drafter in the file | 18,700,496,896 | 31,997 |
| MXFP4 Quark on Radiance, drafter in the file | 19,377,119,232 | 31,982 |

Radiance takes nearly all free memory at the start, so its last column is a reservation and not a need. The memory figures are from the start of the server, not from a run under load.

## Appendix D: derived numbers

I calculated these from the measured values:

- about 7 times: 0.057516 / 0.007944 = 7.2, two averages over the same places;
- about 4 to 13: 0.042422 / 0.0107 = 4.0 and 0.074469 / 0.005538 = 13.4;
- about 11 times: 0.000394 / 0.000035 at the median and 0.087431 / 0.007642 at the 90% point;
- the places with another favourite token: one minus the stored agreement, times 4,096; one in 22 and one in 79 are the same shares turned round, and 3.5 is 184 / 52;
- less than a third: 0.0163 against 0.0558;
- 1.76 GiB: 15.39 minus 13.63 GiB of loaded weights;
- about half of mine: Unsloth's 0.0075 and 0.0025, read off the chart, against 0.0172 and 0.0044 with a 16-bit cache;
- 94% of the prompts: 120 of 128;
- that the 16-bit weights would not fit: the 8-bit file has 29 GB at about 8.5 bits per weight, so 16 bits need about 55 GB.

## Glossary

- **KL divergence** measures how far one probability distribution is from another, here in nats per token. Zero means the same.
- **Noise floor** is the difference an instrument reports when there is nothing to find.
- **KV cache** is the stored attention state of the tokens read so far. `q8_0` is llama.cpp's 8-bit type, `fp8` an 8-bit floating-point type, `f16` the 16-bit one.
- **Drafter** is a small model that proposes several tokens ahead for the large one to check.
- **Output layer**, also called lm head, turns the model's last internal state into token probabilities.
- **Q8_0, UD-Q6_K, UD-Q4_K_XL** are 8, 6 and 4-bit weight formats of llama.cpp; "UD" marks Unsloth's mixed-precision files. **MXFP4** is a 4-bit floating-point format. **IQ4R-L-V4** is Radiance's own 4-bit format, `.rad` its file type.
- **Quark** is AMD's quantisation tool.

## Corrections

None yet.

## Disclosure

I bought the card myself and have no affiliation with AMD, the llama.cpp, vLLM or Radiance projects, the image maintainers or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports; I edit it and I own every claim in it. The reports named above are in the public repository. The score files are too, except for the numbers listed under "Measured, but without public result rows" in How I measured.
