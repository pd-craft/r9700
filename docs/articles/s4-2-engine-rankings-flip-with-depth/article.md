<!-- article
id: S4.2
version: 1
updated: 2026-12-27
published: none
-->

# llama.cpp led decode by 60% at 8K tokens, vllm-radiance by 25% at 98K

**Two servers for the same 27B model on one AMD card: which one is faster depends on how much context you give them and on what you ask them to write. My first test stopped too early to see it. This is what else reversed a ranking, and how I would measure one now.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

One day in September I compared two servers for Qwen3.8-27B on my Radeon AI PRO R9700, a 32 GB card. One was llama.cpp. The other was vllm-radiance, a community build of vLLM with kernels that an independent developer wrote for this GPU family. I measured four context depths. llama.cpp wrote faster at all four, and my report said so: it wins "at every depth from 8k to 32k".

That sentence was true, and it answered the wrong question. A pipeline of mine opens with a prompt of about 75,000 tokens. The same evening I measured both servers again, this time out to 98K, and there the other server was ahead. By my interpolation the lines cross near 38K.

I had already learned not to compare engines at one depth. What I had not learned is that four depths do not help if they end before your work begins.

## The short version

- **The result:** with an 8K prompt llama.cpp decoded at 67 tok/s against 42 for vllm-radiance. With a 98K prompt vllm-radiance led, 44 against 35.
- **What it compares:** two ways of serving the same model, with different 4-bit files, KV cache settings and windows.
- **It is not only decode:** inside one llama.cpp version, ROCm read new tokens faster with 16K already in the cache, and Vulkan did with 31K.
- **A faster rate can lose:** on another model, Qwen3.6-35B-A3B, a draft head (a part of the model that guesses tokens ahead) raised decode by 40% at 193K tokens, and a short reply arrived 17 s later.
- **What to do:** measure at four depths or more, end at the depth you work at, and compare the time of whole requests.

![Line chart of decode speed against prompt size on a log axis. llama.cpp falls from 67.4 tokens per second at 8K to 57.4 at 20K, 49.5 at 40K and 35.4 at 98K. vllm-radiance reads 42.1, 43.4, 50.6 and 44.3 at the same depths. By interpolation the lines cross near 38K, right of a marker at 32K, where my first test had ended.](img/F1.svg)

> **Figure 1.** The evening test, out to 98K tokens. The solid vertical line marks where my first test had ended. The data table behind the figure calls the last point 100K, its nominal size.

Before you read the picture as a verdict on two engines: llama.cpp ran with the larger window and kept 2.2 GiB in host memory, while vllm-radiance stayed on the card. That may be part of llama.cpp's decline. I did not test it.

## My first four depths ended at 32K, and llama.cpp won them all

Decode is the writing half of a request: the tokens per second after the first one has appeared. For the first test I sent the same code-review task at four sizes, three times each. Every prompt was cold, so nothing came from a cache. Both servers used the draft head inside the model, which proposes a few tokens ahead and lets the model check them in one step.

![Line chart of decode speed against prompt size on a log axis, 8K to 32K tokens. llama.cpp: 57.4, 56.1, 49.3 and 49.0 tokens per second at 8K, 12K, 20K and 32K. vllm-radiance: 37.5, 41.2, 35.7 and 43.8. llama.cpp is ahead at every depth, by the least at 32K.](img/F2.svg)

> **Figure 2.** The first test of that day. llama.cpp leads at every depth, and its lead is smallest at the last one.

Four depths, three repeats, one task: by [my own rules](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/) this was a proper curve. [The report](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md) drew the obvious conclusion. The hint was in the last point, where the lead had shrunk from 53% to 12%.

What sent me further was the pipeline. It needs larger windows, so I measured [a second curve](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-09-12-1535-vllm-window-budgets-and-rocm-knobs.md) with them. That is Figure 1.

The two tests are not one long curve, because the settings changed in between. I cut vllm-radiance from at most 8 draft tokens to 3. llama.cpp ran under a launch profile with another name, and on the same 8K task it decoded at 67 tok/s instead of 57. Both names give the same window and the same 8-bit KV cache. What else differed I did not record, so I cannot explain the 17%.

That swing is larger than the 12% lead at the end of the first test. So the crossing near 38K belongs to the evening's settings, and where the first pair would have crossed I do not know. The end of the curve is firmer: at 98K every vllm-radiance request was faster than every llama.cpp one.

## A ratio at one depth hides two different slopes

Why does a lead of 60% disappear? Because the two rates react to depth differently, and a ratio measured at one depth cannot show that.

A useful summary is the slope of the curve when both axes are logarithmic. If a rate follows a power law, one number, the exponent, says how fast it decays. Zero means that depth costs nothing, and at −0.257 each doubling of the context takes about 16% of the speed. R² says how well such a line describes the points at all.

| Decode, 8K to 98K, four depths | at 8K, tok/s | at 98K, tok/s | exponent | R² |
|---|---:|---:|---:|---:|
| llama.cpp | 67.4 | 35.4 | −0.257 | 0.965 |
| vllm-radiance | 42.1 | 44.3 | +0.035 | 0.208 |

The first row is a clean decay. The second has no trend to fit: the means moved between 42 and 51 tok/s with no direction, and "flat within the spread" is the finding.

I do not know why one falls and the other stays level. Weights, KV cache, engine and the use of host memory all differ at once, and [the longer story of this model on this card](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/) leaves the question open too. The pair tells me which deployment to use at which depth. It does not tell me which engine has the better design.

## Reading the prompt reversed as well, inside one llama.cpp version

Is this just what happens when two very different servers meet? There is a cleaner case in my data. When I check a new llama.cpp version, I measure its Vulkan and its ROCm build one after the other, with the same model file and the same settings. Only the backend differs.

![Line chart of prompt-reading speed against context already cached, on a log axis. ROCm: 1,076, 1,036, 951 and 686 tokens per second at 4K, 8K, 16K and 31K. Vulkan: 971, 932, 862 and 766. ROCm leads at the first three depths, Vulkan at the last.](img/F3.svg)

> **Figure 3.** Speed of reading the next 2,048 tokens behind a context that is already cached. The dashed line is the ROCm fit, and it misses its own points.

ROCm reads 10 to 11% faster at the first three depths. At 31K Vulkan is 12% faster. [The version check](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/build-checks/2026-09-11-1537-llamacpp-b10909-build-check.md) prints both rows. It compares the new version with the old one, so it never says that the backends change places.

The fit misleads here in a different way. ROCm loses little on the way to 16K and then a lot in one step, which a single exponent smooths over. Its R² of 0.80 is the warning. I look at the points first and at the exponent second.

I also timed [one whole cold prompt of 32K tokens on each backend](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md). ROCm read it faster. As I see it, that fits: the rate of a cold prompt averages over every depth on the way down, and Figure 3 shows only the last step.

With 2,048 tokens of reply behind it, Vulkan finished first after all, in 110 s against 117 s, because it writes faster. One version, one prompt size, and the winner depends on which number I quote.

## With an 8K prompt and a short reply, a 60% lead in decode bought nothing

Nobody waits for a decode rate. I wait for the prompt to be read and for the reply to be written. Here is the evening test again, as the time of one cold request:

![Stacked horizontal bars for two servers at four prompt sizes, each split into reading the prompt and writing 256 tokens. Whole request, llama.cpp against vllm-radiance: 15.5 and 12.6 seconds at 8K, 28.4 and 30.8 at 20K, 56.7 and 57.2 at 40K, 165.8 and 153.9 at 98K. In every bar writing is the smaller part, and at 98K it is a small end piece.](img/F4.svg)

> **Figure 4.** One cold request, from sending the prompt to a complete reply of 256 tokens. The green part is all that the decode rate decides. In the data table behind the figure 98K is again called 100K, and parts and totals are rounded separately, so they do not always add up.

At 8K the server with the slower decode finished first in all three runs, because it read the prompt faster and the reply was short. The margin is thinner than the bars suggest: its slowest request took 13.0 s, the fastest one on llama.cpp 13.3 s. In the first test the two were level at this size.

The rest of the gap is one llama.cpp request that waited 15.9 s for its first token, where the others waited 9.5 s. By the server's own clock, reading that prompt took about 10 s. Where the other 6 s went I cannot say.

So the reply length belongs in the comparison. With an 8K prompt llama.cpp catches up after a few hundred tokens, between about 330 and 570 depending on whether I count the slow request. That is my estimate from the measured rates. For a reply of several thousand tokens on this task, the same estimate puts it clearly ahead.

At 98K vllm-radiance was ahead in both halves of the request, so a longer reply only widens the gap, as long as the rates hold.

## All of this was cold, and an agent rarely sends a cold prompt

In [three agent sessions I measured](https://pd-craft.github.io/r9700/articles/prefix-reuse-decides-agent-wait/) more than nine tokens in ten came from the cache, and only the new part of each turn was read. So the grey bars at 98K are not an agent's wait. How fast these two servers read the next turn of a cached conversation at that depth, I have not measured.

The two shapes can disagree. In the backend comparison above, ROCm read a whole cold prompt of 32K tokens faster, and Vulkan read the next tokens faster once 31K were in the cache.

A growing conversation also has a slope of its own. I saw it on hipfire, an engine with hand-written kernels for AMD cards that I tested as a beta. At 18K tokens llama.cpp read the new part of the conversation 1.8 times as fast as hipfire, at 73K 2.9 times. In tok/s the deeper point is 424 against 147.

Both used an 8-bit KV cache, and hipfire ran with the two settings that fix its slow path for long prompts. Its 147 is the median of five runs; for llama.cpp [my report](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) does not name the statistic. Appendix B has the settings and every depth.

## A speed-up has a depth too, and it can cost time

The same trap waits when I compare a setting with itself switched off. In October I measured [a drafter](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md), a small second model that proposes seven tokens at a time. It ran on Sly vLLM, a vLLM image for this card from another publisher, which had [crashed once with a GPU memory fault](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md) late in a long conversation. The fault came back the same day, often enough to get [an article of its own](https://pd-craft.github.io/r9700/articles/gpu-fault-bit-44-one-variable/).

The report's headline was a gain of 4.0 times at 8K and 5.6 times at 136K, which sounds like a gain that grows with depth. It is a gain in speed only: I did not measure whether the answers stayed as good.

![Paired horizontal bars for four prompt sizes. Without a drafter: 33.8, 30.9, 27.4 and 17.9 tokens per second at 8K, 20K, 40K and 136K. With the drafter: 136.6, 86.7, 101.8 and 100.5. The gain is between 2.8 and 5.6 times and has no steady trend with depth.](img/F5.svg)

> **Figure 5.** Decode with and without the drafter. The grey bars shrink with depth; the blue ones go up and down. The data table behind the figure says 140K for 136K.

All four depths show something else. The rate without the drafter falls steadily. The rate with it moves with how many proposals the model accepts, 53% in the 8K test and 31% in the 20K test, and that depends on the text; this is my reading of the server's counters. The ratio mixes the two. At 136K it is the largest because the baseline has fallen to about half, while the drafted rate has fallen less.

The text can matter as much as the depth. I have two tasks with 8K prompts on both servers, and they disagree:

| Decode with an 8K prompt, tok/s | llama.cpp | vllm-radiance |
|---|---:|---:|
| writing code, an earlier run, 2 requests | 47.1 | 59.7 |
| reviewing code, the first test (Figure 2), 3 requests | 57.4 | 37.5 |

The two runs also differ in reply length and in launch profile, so I treat them as a hint. It is still enough to stop me from ranking engines on one kind of prompt.

The most expensive version of this mistake is a gain that is real and makes you wait longer. In July I switched on the draft head of Qwen3.6-35B-A3B, on llama.cpp, and went very deep.

![Paired horizontal bars at 124K and 193K tokens of prompt. Decode without and with the draft head: 71.4 and 85.2 tokens per second at 124K, 61.2 and 85.8 at 193K. Whole request with a 256-token reply: 79.9 and 87.2 seconds at 124K, 158.2 and 174.8 seconds at 193K.](img/F6.svg)

> **Figure 6.** Left, the rate. Right, the wait for the complete reply after a cold prompt. The data table behind the figure uses the nominal sizes, 128K and 200K.

At 193K the draft head made decode 40% faster and the request 17 s slower. Reading the prompt was about a tenth slower with it, which [my report](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-11-2200-deep-context-35b.md) puts down to the draft layer's extra work, and at this depth reading is nearly the whole wait.

Long replies change the sum. By my estimate the reply has to reach about 3,400 tokens at 124K, and 3,800 at 193K, before the draft head pays for itself on a cold prompt.

## How to get a ranking you can use

I would not choose a server for today from this page, because I now run newer versions myself. For the versions I measured, on the code-review task, the choice would be:

| Your requests look like | Faster in my September data | Based on |
|---|---|---|
| cold 8K prompt, reply of 256 tokens | vllm-radiance, in all three runs | whole requests |
| cold 8K prompt, reply of thousands of tokens | llama.cpp | my estimate from the rates |
| cold 20K prompt, short reply | llama.cpp | whole requests |
| cold 40K prompt, short reply | level | whole requests |
| cold 98K prompt | vllm-radiance | whole requests, and both rates |
| cached conversation near 98K | vllm-radiance for the writing half | decode after cold prompts; reading the next turn was not measured |

To make such a table for your own pair, start from the work. Write down how deep your sessions get and how long the replies are, and let the last depth be at least that deep. Then:

1. **Build one task at four sizes or more** and send each three times, cold. I at least double the size each time. Near a crossing three repeats are too few: at 40K my requests spread wider than the gap. From a clone of [the repository](https://github.com/pd-craft/r9700), with your own sizes and reply length in the first two lines:

```bash
DEPTHS="8000 20000 40000 100000"   # the last one: at least as deep as your work
REPLY=<your-reply-tokens>          # the server's window must hold prompt + reply
mkdir -p bench/workloads/tmp
for n in $DEPTHS; do
  python3 bench/workloads/build_prompt.py --task bench/workloads/tasks/codereview-large.task.md \
    --src bench/workloads/corpus/ts-agentic-code-runner --src bench/workloads/corpus/py-rich \
    --target-tokens $n --out bench/workloads/tmp/codereview-$n.txt
  python3 bench/core/capture_engine.py probe --url http://127.0.0.1:8081/v1 --model <served-name> \
    --api chat --prompt-file bench/workloads/tmp/codereview-$n.txt --prefix-mode unique \
    --warmup 1 --reps 3 --max-tokens $REPLY --temperature 0.2 --label d$n >> rows.jsonl
done
```

2. **Compare whole requests first,** then the rates that explain them:

```bash
python3 bench/core/rowstat.py rows.jsonl --field total_s --where kind=request --group label
python3 bench/core/rowstat.py rows.jsonl --field decode_tok_s --where kind=request --group label
```

3. **Plot the points before you fit.** A step or a low R² means the exponent describes nothing. A high R² does not clear it: a hipfire fit in Appendix B reaches 0.961 and runs straight through a step. And if the gap is shrinking at your last depth, you have not finished.
4. **Repeat with a second kind of text and with a conversation that grows.** The [article on prefix reuse](https://pd-craft.github.io/r9700/articles/prefix-reuse-decides-agent-wait/) has the command for the conversation.
5. **Save the full launch command with the rows.** I kept a profile name, and it was not enough to explain my own 17%.

When you read a benchmark by someone else, these are the questions I would put to it:

| Ask | Because on this page |
|---|---|
| How deep was the deepest prompt? | my first test ended at 32K, and at 98K the order was reversed |
| Which launch settings, exactly? | llama.cpp ran the same task at 57 and at 67 tok/s under two profiles |
| Was the prompt cold, or part of a conversation? | ROCm read a cold 32K prompt faster, Vulkan the next tokens behind 31K of cached ones |
| How long were the replies? | with an 8K prompt, the faster decode did not finish a short reply sooner |
| Is it the rate or the waiting time? | a draft head improved one and worsened the other |
| What was the model asked to write? | two tasks hinted at two winners at the same depth |

## What I did not measure

- **Today's engines, side by side on one day.** [The campaign is prepared](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-11-13-1143-27b-arms-speed/README.md), with llama.cpp, Sly vLLM and native Radiance (a separate engine by the developer of the vllm-radiance kernels) on the same model, and it has not run yet. Until then this page is about method, and its rankings belong to September.
- **A cached conversation at 98K on the September pair.** If your agent reads mostly from the cache, the whole-request times here are not yours.
- **Matched servers.** Figure 1 compares two deployments. If your weights, KV cache, window or launch settings differ from mine, the crossing will sit somewhere else.
- **Anything between 40K and 98K, or beyond 98K, for that pair.** I give no projection, and you should not draw one from the fits.
- **Decode over long replies.** The rates in the figures come from replies of 256 tokens, so every statement about thousands of tokens is an estimate.
- **One power setting for everything.** The October runs had a 210 W cap and a −100 mV voltage offset, the hipfire tests a 210 W cap. For the other runs I did not find the cap recorded beside the results, so do not compare absolute speeds between sections.

## What I take from it

1. **The depth of the last point is a decision about the workload.** A curve that ends too early looks much more respectable than a benchmark at one depth, and it misled me just the same.
2. **A ranking needs its question and its settings printed beside it.** Which depth, which kind of request, how long a reply, which text, which launch command. Several of the reversals on this page were already in the tables of my own reports.

What is still missing is the comparison this method is for: the engines I run now, one model, one day.

## How I measured

Everything here was measured on one card between July and October 2026, unless the text calls it derived, estimated or my reading. This page adds no new measurement.

| Used in | Model and file | Server | KV cache, window | Drafting |
|---|---|---|---|---|
| Figures 1 and 4 | Qwen3.8-27B, `UD-Q4_K_XL` GGUF | llama.cpp b10909, Vulkan | `q8_0`, 200,000 | draft head |
| Figures 1 and 4 | Qwen3.8-27B, `RedHatAI/Qwen3.8-27B-INT4` at `bf08f3db` | `stilldeadcode/vllm-radiance:0.9.3`, vLLM 0.27.1 | `auto`, 114,688 | draft head, 3 tokens |
| Figure 2 | the same two files | llama.cpp on Vulkan, build not recorded with the test; vllm-radiance 0.9.3 | llama.cpp `q8_0`, 200,000; the other not recorded with the test | draft head; at most 8 tokens on vllm-radiance |
| Figure 3 | Qwen3.8-27B, `UD-Q4_K_XL` GGUF | llama.cpp b10909, `llama-bench`, Vulkan and ROCm | `q8_0` | none |
| writing code, 8K | the files of Figure 1 | llama.cpp on Vulkan, build not recorded with the test; vllm-radiance 0.9.3 | llama.cpp `q8_0`, about 220,000; the other not recorded with the test | draft head; at most 8 tokens on vllm-radiance |
| hipfire, Appendix B | hipfire `qwen3.8-27b.mq4-pro`; llama.cpp `Q4_K_XL` | hipfire 0.3.0-beta on ROCm 10.0.0; llama.cpp on Vulkan, build not recorded with the figures | see the table there | not recorded with the figures |
| Figure 5 | `amd/Qwen3.8-27B-Quark-AWQ-MXFP4` at `5233554c` | `ghcr.io/slybase/vllm-sly-radiance:1.6.0-rocm10.1` | `fp8`, 150,000 | none, or `syvai/Qwen3.8-27B-DFlash2-W4A16`, 7 tokens |
| Figure 6 | `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` | llama.cpp b9950, Vulkan | `f16`, 262,144 | none, or draft head |

Hardware: one AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`, 32 GB), a Ryzen 5 3600 and 31 GB of RAM.

- **Requests.** Figures 1, 2, 4, 5 and 6 use a code-review task padded to size, with a random line at the front so that nothing comes from a cache, one request at a time, 256 tokens of reply. The code-writing requests were also sent one at a time, with replies of 150 tokens. Prompt sizes in the text are rounded; Appendix A has the real ones.
- **Reasoning.** The 256 tokens include the model's reasoning: by the probe's count 111 to 175 of them for llama.cpp in the evening test, and 124 to 160 in the runs with the drafter.
- **Statistics.** The rates and times in the figures and in Appendix A are means of their requests: three in Figures 1, 2 and 4, two in Figures 5 and 6, three runs in Figure 3. The hipfire values are the report's own, see Appendix B.
- **Why my reports print other percentages.** They use a middle or lower value instead of the mean. For the draft head at 193K the report compares the slower request of each pair, 82.4 against 61.0 tok/s, and gets 35%; the means are 85.8 against 61.2, which gives the 40% here. The report of the first test uses medians and divides by the faster server's rate, so its lead for llama.cpp reads 9 to 33%.
- **Fits.** An exponent is the slope of a straight-line fit of log rate against log depth over four depths. Those of Figure 1 are the report's, on real token counts from 8.2K to 98K. The one of Figure 3 covers 4,096 to 30,720 tokens.
- **Memory.** In the evening test llama.cpp peaked at 28,101 MiB of VRAM and 2,283 MiB of host memory, vllm-radiance at 30,534 MiB and 271 MiB. The report gives about 77 MiB of host memory as the idle baseline.
- **The drafter of Figure 5** ran with the image's default rule for accepting proposals: [the launch profile](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-10-22-1406-vllm-sly-mxfp4-dflash/inputs/qwen38-mxfp4-dflash.env) leaves `RADIANCE_CACTUS_DELTA` alone. It also notes a bug report, open at the time, that this rule may get stuck in repetition on long outputs. The report was closed on December 4 for lack of activity. On later versions of the image, [my own agent sessions](https://pd-craft.github.io/r9700/articles/faster-tokens-slower-agent-task/) with this rule did fall into loops. The image also drafts by looking up repeated text, and the two were not separated.

**Derived on this page:** all ratios and percentages; the crossing near 38K, read between the 20K and 40K points; the writing time in Figure 4, total time minus time to the first token; the reply lengths at which one setting overtakes the other, from the difference in time to the first token divided by the difference in time per token, at the rates measured over 256 tokens; the unexplained 6 s, from the time to the first token minus prompt tokens divided by the server's reading rate.

**Measured, but without public result rows:** the conversation rates of hipfire and llama.cpp are printed in the report only.

## Sources

| Used for | Report | Rows |
|---|---|---|
| Figures 1 and 4, exponents, memory, the pipeline's prompt size | [window budgets](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-09-12-1535-vllm-window-budgets-and-rocm-knobs.md), §2d | [evening test](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-12-1844-vllm-window-budgets/results/2026-09-12-1943-vllm-bigwindow-depthcurve) |
| Figure 2, the two tasks at 8K | [vllm-radiance evaluation](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md), findings 19, 21 and 22 | [first test](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-12-1330-depth-curve-mtp/results), [writing code](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results) |
| Figure 3 | [version check](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/build-checks/2026-09-11-1537-llamacpp-b10909-build-check.md) | [both backends](https://github.com/pd-craft/r9700/tree/main/campaigns/build-check/2026-09-11-1537-llamacpp-b10909/results) |
| the whole 32K prompts | [second version check](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md) | in the report |
| hipfire | [final analysis](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md), §3.1, §3.2 and §4; [campaign notes](https://github.com/pd-craft/r9700/blob/main/campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/README.md) | [cold prompt](https://github.com/pd-craft/r9700/tree/main/campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/results) |
| Figure 5 | [without the drafter](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md), [with it](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md) | [without](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-10-22-1324-vllm-sly-mxfp4-depth/results), [with](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-10-22-1406-vllm-sly-mxfp4-dflash/results) |
| Figure 6 | [deep context on the 35B](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-11-2200-deep-context-35b.md) | [July runs](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-07-11-2200-deep-context/results) |

The vllm-radiance evaluation has three [open errata](https://github.com/pd-craft/r9700/blob/main/docs/ERRATA.md). Two concern a warm-cache comparison and an older claim about depth, which I do not use. The third is about host memory: the report says in one place that nothing spilled, while its tables show 1.9 to 2.2 GB for llama.cpp. The 2.2 GiB on this page come from the other report, on window budgets.

## Reproduce

The commands under "How to get a ranking you can use" are the shape of the evening test, which used the four sizes shown and replies of 256 tokens. Figure 3 comes from a depth sweep of an earlier version of my build-check tool. The current version measures other request shapes, so I have no command that repeats the sweep. Its rows are linked under Sources.

The figures rebuild from committed rows. The option `--png` needs Chrome and Pillow:

```bash
python3 bench/core/figures.py check  --spec docs/articles/s4-2-engine-rankings-flip-with-depth/figures.json
python3 bench/core/figures.py render --spec docs/articles/s4-2-engine-rankings-flip-with-depth/figures.json --png
```

## Appendix A: every depth

Rates and times are means of the requests in the row. Prefill is prompt tokens divided by the time to the first token, except on the llama.cpp rows of September (A1 and A2), which report the server's own prompt timing. That timing is about 3% faster than the ratio at 98K (636.6 against 618.6) and 25% faster at 8K in the evening test (890.0 against 711), where the slow request counts. So compare the two servers by the time to the first token.

**A1. The evening test (Figures 1 and 4), September 12.**

<!-- ledger: 101 -->
| Server and size | prompt tokens | requests | prefill, tok/s | decode, tok/s | decode, range | first token, s | whole request, s |
|---|---:|---:|---:|---:|---:|---:|---:|
| llama.cpp, 8K | 8,296 to 8,298 | 3 | 890.0 | 67.4 | 67.1 to 67.9 | 11.67 | 15.47 |
| llama.cpp, 20K | 20,235 to 20,237 | 3 | 882.4 | 57.4 | 54.2 to 62.7 | 23.96 | 28.42 |
| llama.cpp, 40K | 40,136 to 40,137 | 3 | 804.8 | 49.5 | 46.3 to 52.9 | 51.56 | 56.73 |
| llama.cpp, 98K | 98,104 to 98,105 | 3 | 636.6 | 35.4 | 34.2 to 36.1 | 158.60 | 165.81 |
| vllm-radiance, 8K | 8,180 to 8,183 | 3 | 1,242.2 | 42.1 | 41.5 to 42.6 | 6.59 | 12.65 |
| vllm-radiance, 20K | 20,122 to 20,124 | 3 | 807.4 | 43.4 | 39.6 to 45.9 | 24.92 | 30.82 |
| vllm-radiance, 40K | 40,022 to 40,024 | 3 | 768.0 | 50.6 | 48.6 to 52.7 | 52.12 | 57.17 |
| vllm-radiance, 98K | 97,989 to 97,993 | 3 | 661.8 | 44.3 | 40.1 to 48.5 | 148.07 | 153.86 |

The first token of one llama.cpp request at 8K came after 15.9 s and is included in the means. The 12.65 s of vllm-radiance at 8K is 12.649 before rounding, so Figure 4 prints 12.6.

**A2. The first test (Figure 2), September 12.**

<!-- ledger: 102 -->
| Server and size | prompt tokens | requests | prefill, tok/s | decode, tok/s | decode, range | first token, s | whole request, s |
|---|---:|---:|---:|---:|---:|---:|---:|
| llama.cpp, 8K | 8,295 | 3 | 907.0 | 57.4 | 56.0 to 59.8 | 9.50 | 13.95 |
| llama.cpp, 12K | 12,210 to 12,211 | 3 | 885.9 | 56.1 | 52.8 to 60.8 | 14.33 | 18.89 |
| llama.cpp, 20K | 20,235 to 20,236 | 3 | 864.1 | 49.3 | 46.0 to 52.8 | 24.23 | 29.42 |
| llama.cpp, 32K | 32,427 to 32,429 | 3 | 819.9 | 49.0 | 48.0 to 50.9 | 40.81 | 46.02 |
| vllm-radiance, 8K | 8,183 to 8,184 | 3 | 1,171.0 | 37.5 | 35.4 to 39.4 | 7.00 | 13.80 |
| vllm-radiance, 12K | 12,095 to 12,096 | 3 | 805.0 | 41.2 | 39.8 to 43.4 | 15.03 | 21.23 |
| vllm-radiance, 20K | 20,120 to 20,124 | 3 | 811.3 | 35.7 | 32.6 to 38.5 | 24.80 | 31.97 |
| vllm-radiance, 32K | 32,313 to 32,317 | 3 | 736.8 | 43.8 | 43.4 to 44.3 | 43.86 | 49.68 |

**A3. Two backends of llama.cpp b10909 (Figure 3), September 11, tok/s, mean of three runs ± standard deviation.** Reading is the speed of 2,048 new tokens; decode is without a draft head.

<!-- ledger: 103 -->
| Context already cached | ROCm, reading | Vulkan, reading | ROCm, decode | Vulkan, decode |
|---|---:|---:|---:|---:|
| 4,096 | 1,075.6 ± 38.7 | 970.7 ± 0.2 | 27.7 ± 0.4 | 30.0 ± 0.0 |
| 8,192 | 1,036.3 ± 35.6 | 931.6 ± 1.6 | 27.4 ± 0.3 | 29.8 ± 0.0 |
| 16,384 | 951.4 ± 30.7 | 862.1 ± 1.9 | 26.6 ± 0.3 | 29.3 ± 0.0 |
| 30,720 | 686.2 ± 18.1 | 765.7 ± 0.8 | 25.3 ± 0.3 | 28.4 ± 0.0 |

The whole cold prompt of 32,768 tokens, one run each: ROCm read it at 952.1 tok/s, Vulkan at 872.4. With 2,048 tokens of reply the request took 117.1 s on ROCm and 110.2 s on Vulkan.

**A4. With and without the drafter (Figure 5), October 22.**

<!-- ledger: 104 -->
| Server and size | prompt tokens | requests | prefill, tok/s | decode, tok/s | decode, range | first token, s | whole request, s |
|---|---:|---:|---:|---:|---:|---:|---:|
| no drafter, 8K | 8,141 to 8,142 | 2 | 2,857.7 | 33.8 | 33.8 to 33.8 | 2.85 | 10.39 |
| no drafter, 20K | 20,080 | 2 | 2,221.6 | 30.9 | 30.9 to 31.0 | 9.27 | 17.51 |
| no drafter, 40K | 39,981 to 39,982 | 2 | 2,138.9 | 27.4 | 27.4 to 27.5 | 18.79 | 28.08 |
| no drafter, 136K | 135,689 to 135,690 | 2 | 1,501.8 | 17.9 | 17.9 to 17.9 | 90.35 | 104.57 |
| drafter, 8K | 8,139 to 8,141 | 2 | 2,644.8 | 136.6 | 135.7 to 137.6 | 3.09 | 4.95 |
| drafter, 20K | 20,081 to 20,082 | 2 | 2,639.7 | 86.7 | 85.1 to 88.3 | 7.61 | 10.55 |
| drafter, 40K | 39,981 to 39,982 | 2 | 2,356.0 | 101.8 | 90.1 to 113.4 | 16.97 | 19.51 |
| drafter, 136K | 135,691 to 135,692 | 2 | 1,499.2 | 100.5 | 92.2 to 108.8 | 90.51 | 93.07 |

Share of proposals the model accepted, warm-up request included: 52.9% at 8K, 30.6% at 20K, 38.9% at 40K and 44.9% at 136K.

**A5. With and without the draft head (Figure 6), Qwen3.6-35B-A3B, July 11.** The replies at 8K were shorter than 256 tokens and of unequal length, which is why that depth is not in the figure.

<!-- ledger: 105 -->
| Setting and size | prompt tokens | requests | reply tokens | prefill, tok/s | decode, tok/s | decode, range | first token, s | whole request, s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| no draft head, 8K | 8,129 to 8,133 | 2 | 119 to 190 | 3,078.5 | 104.2 | 104.2 to 104.3 | 2.64 | 4.11 |
| no draft head, 124K | 124,060 to 124,062 | 2 | 256 | 1,624.8 | 71.4 | 71.3 to 71.5 | 76.36 | 79.93 |
| no draft head, 193K | 193,347 to 193,350 | 2 | 256 | 1,254.9 | 61.2 | 61.0 to 61.5 | 154.07 | 158.24 |
| draft head, 8K | 8,130 | 2 | 43 to 140 | 2,792.3 | 122.5 | 119.3 to 125.8 | 2.91 | 3.66 |
| draft head, 124K | 124,061 to 124,062 | 2 | 256 | 1,474.0 | 85.2 | 85.1 to 85.3 | 84.17 | 87.16 |
| draft head, 193K | 193,346 to 193,349 | 2 | 256 | 1,125.4 | 85.8 | 82.4 to 89.1 | 171.82 | 174.79 |

## Appendix B: the hipfire figures in full

Reading speed in tok/s, as [the report](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) prints them. It gives four depths for hipfire and two for llama.cpp.

<!-- ledger: 106 -->
| Growing conversation | KV cache | 18K | 37K | 55K | 73K |
|---|---|---:|---:|---:|---:|
| hipfire with the fix | 8-bit | 468.6 | 326.4 | 231.6 | 146.7 |
| hipfire at its defaults, before the fix | 8-bit | 469.0 | 260.5 | 108.7 | 80.5 |
| llama.cpp | 8-bit | 853 | | | 424 |
| llama.cpp | 16-bit | 901 | | | 594 |

With 8-bit KV on both sides llama.cpp read 1.8 times as fast at 18K and 2.9 times as fast at 73K. hipfire has no 16-bit KV option.

The fix is two settings, `developer.flash_prefill 1` and `developer.flash_prefill_min_ctx 1000000`. Without them hipfire's fast kernel for reading prompts stops at 32,768 tokens and hands over to a slower one. With the fix, the figure at 73K is the median of five runs, and the report says that reading at this depth repeats only to within ±27%. For the row at the defaults and for llama.cpp it does not name the statistic. In the same evaluation the server hung on 7 of 19 starts without its drafter.

Over its four depths, 18K to 73K, the report fits an exponent of −0.797 (R² 0.939) with the fix and −1.324 (R² 0.961) at the defaults. The second fit runs through the step between two kernels, so it says nothing outside that range.

One result does not fit this table. On a cold prompt of 55,150 tokens, sent twice, hipfire read at 550 tok/s before the fix, with its drafter off, while its conversation at the defaults had fallen to 108.7 tok/s at that depth. The rows report no cached tokens and do not name the KV type. [The campaign notes](https://github.com/pd-craft/r9700/blob/main/campaigns/investigation/2026-09-10-0100-hipfire-engine-evaluation/README.md) call the two results unreconciled. I cannot explain the difference either, so I draw no ranking from the cold run.

## Corrections

None yet.

## Disclosure

I bought the card myself and have no affiliation with AMD, the llama.cpp, hipfire, vLLM or Radiance projects, the image maintainers or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports and calculated the numbers listed as derived; I edit it and I own every claim in it. The reports are in the public repository, and so are the result rows, except for the hipfire conversation named under "Measured, but without public result rows" in How I measured.
