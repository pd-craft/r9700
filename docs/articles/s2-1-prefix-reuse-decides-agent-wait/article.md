<!-- article
id: S2.1
version: 1
updated: 2026-12-27
published: none
-->

# With its prefix cached, a 32K-token prompt gets its first token in 3.1 s instead of 42.7 s

**For a coding agent on a local card, check first whether the server reuses the last request; how fast it reads comes second. This is what reuse saves, what it leaves, and how to check that you have it.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

In July my first test of a 27B model on my AMD R9700 said that it read prompts at about 200 tok/s. An agent that carries 30,000 tokens of code and history would then sit for minutes before every answer.

Both halves of that picture were wrong. The 200 was a fixed wait per request, divided into prompts of 51 to 99 tokens; at real sizes the same server read three to four times faster. And an agent hardly ever sends a cold prompt. It sends the conversation it sent a moment ago, plus a little more, and a server that kept its work only reads the little more.

So the number I now look at first is the wait on a prompt the server has mostly seen. That number can be excellent, and the reuse behind it can be missing without any error.

## The short version

- **The result:** on llama.cpp, a 32K-token prompt waited 42.7 s for its first token when cold and 3.1 s when its prefix was cached.
- **It holds when the ending changes:** a new closing question on the same text waited as briefly as an exact repeat.
- **What you still pay for:** the new tokens, and they get slower to read as the history grows. On a vLLM server, a turn late in a conversation waited 14 s, almost twice as long as an early one that added slightly more text.
- **Where it fails:** one engine, hipfire, kept the cache of a single conversation, so with two agents taking turns every message cost a full cold read.
- **What to do:** keep the start of the prompt byte-stable, and test your server with a conversation that grows.

![Time to first token for three prompt sizes on llama.cpp. A cold prompt of 8K tokens waited 9.79 seconds, a cold prompt of 32K tokens 42.66 seconds and a cold prompt of 64K tokens 93.63 seconds. Sent again with its prefix cached, the 32K prompt waited 3.12 seconds. The 8K and 64K prompts were measured cold only.](img/F1.svg)

> **Figure 1.** The wait for the first token, cold at three prompt sizes and cached at one. The cached point is the same prompt sent again; the next sections test what happens when it is not the same.

## My "200 tok/s" was a fixed wait divided into a tiny prompt

The slow figure came from [a July comparison of fine-tuned models](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md), whose task prompts were 51 to 99 tokens long. It printed a prompt speed of about 200 tok/s beside every model, and I read it as the speed of the card.

Prompt speed is usually computed as prompt tokens divided by the time to the first token. That time contains a part that has nothing to do with the prompt's length: setting up the GPU work, building the graph, launching the first batch. [My report the next day](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md) puts it at a quarter to two thirds of a second. On a long prompt it disappears. On a tiny one it is nearly the whole measurement.

![Paired horizontal bars for four prompt sizes on one llama.cpp server. Apparent prompt-reading speed: 358 tokens per second on a 238-token prompt, 831 at 8K tokens, 756 at 32K and 666 at 64K. Time to first token: 0.66 seconds on the tiny prompt, then 9.79, 42.66 and 93.63 seconds.](img/F2.svg)

> **Figure 2.** The shortest prompt has the shortest wait and the worst speed, because the fixed part dominates it. The grey row is a different probe, a thinking prompt through the chat API; the other three are code reviews through the completions API.

The prompts behind my 200 tok/s were shorter still than the one in the figure, so they looked even slower. The real curve starts at 831 tok/s and sags with size. My reading is that every new token attends to everything before it, so deeper prompts carry more work per token.

A cold 64K prompt therefore waits a minute and a half on this setup. That is a real cost, and an agent pays it on the first turn. The question is what it pays on the second.

## A new question on the same text waits as briefly as an exact repeat

The 3.1 s in Figure 1 came from sending one prompt again, byte for byte. That is the easiest case a cache can get, and I did not trust it. An agent rarely sends the same request twice. It keeps the text and changes the end.

In September I tested that. I took one shared text of about 32K tokens and put four different questions of about 25 tokens after it. Then I sent all four in a row, and the same four again.

![Eight horizontal bars, one per request, for the time to first token on llama.cpp with a shared text of about 32K tokens. Request 1, cold, waited 38.17 seconds. Requests 2 to 4, each with a new closing question, waited 3.33, 3.36 and 3.32 seconds. Requests 5 to 8, which repeat requests 1 to 4 exactly, waited 3.37, 3.33, 3.38 and 3.35 seconds.](img/F3.svg)

> **Figure 3.** Only the first request pays. The three with a new question and the four exact repeats cannot be told apart.

The same test on a second engine, vllm-radiance (a vLLM image with kernels for this GPU family), gave the same pattern:

| Time to first token, s | cold, 1 request | new question, mean of 3 (range) | exact repeat, mean of 4 (range) |
|---|---:|---:|---:|
| llama.cpp | 38.17 | 3.34 (3.32 to 3.36) | 3.36 (3.33 to 3.38) |
| vllm-radiance | 44.31 | 2.53 (2.41 to 2.76) | 2.43 (2.41 to 2.44) |

Please do not read the two rows as a race. The engines ran different weights, and [the report behind them](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md) contradicts itself on which one is faster with a warm cache. What both rows support is the pattern: when the start matches, the wait falls by an order of magnitude, and a changed ending does not spoil it.

The test has a limit. It changed 25 tokens, and an agent that reads a file adds thousands. I have not measured that case on llama.cpp; the growing conversation further down ran on vLLM.

## The seconds that remain are most likely the last piece, read again

If everything is cached, why does it still take 3 s? I first suspected that some of the prefix was not being reused, so I turned on llama.cpp's explicit flags for it, `--cache-reuse 256 --cache-ram 8192`. Nothing moved: 3.11 s with them, 3.12 s without. The built-in cache was already doing the job.

The server's own counters point to the rest. In the September test, every one of the seven cached requests read about 2,090 tokens again, as I derive it from the speed and the wait that were logged. llama.cpp works through a prompt in pieces, 2,048 tokens each in my July setup (`-ub 2048`), and one such piece fits the count.

[A long benchmark](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md) on prompts four times as long read almost the same number again. So I take it as the usual case on llama.cpp, and no sign of a broken cache. What that benchmark found is in [my article on copying at 131K tokens](https://pd-craft.github.io/r9700/articles/copies-right-counts-wrong-at-131k/).

Why would a server throw away the last piece of a perfect match? My reading, which I did not trace in the code: this model is a hybrid, most of its layers keep a running state instead of a record per token, and [such a state cannot be wound back](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) to an arbitrary point. The server has to restart from a state it saved earlier.

An identical prompt sent straight after the first can do better, and Appendix A has two such cases. An agent's ending always changes, so I plan with the slower figure.

## In a growing conversation the wait follows the new tokens, and slowly the depth

An agent's turn adds more than a question. It adds the file it just opened, the output of a command, its own last answer. In October I measured that shape on Sly, another vLLM image for this card: a conversation that starts at 10K tokens and takes in about 15K of new material per turn, until it reaches 131K. Reasoning effort was set to low and every answer was capped at 256 tokens.

![Paired horizontal bars for the nine turns of one growing conversation: thousands of tokens read new, and time to first token. Turn 1 at 10K tokens read 10.4 and waited 3.7 seconds; turn 2 at 26K read 17.6, waited 7.4; turn 3 at 41K 16.8 and 8.2; turn 4 at 56K 15.4 and 8.5; turn 5 at 71K 16.8 and 11.0; turn 6 at 87K 16.8 and 13.2; turn 7 at 102K 15.6 and 13.4; turn 8 at 116K 15.9 and 14.0; turn 9 at 131K 15.7 and 14.3 seconds. A cold prompt of about 136K tokens, not drawn, waited 90.5 seconds.](img/F4.svg)

> **Figure 4.** The left bars stay level after the first turn, because each turn reads only what is new. The right bars keep growing, because a similar amount of new text takes longer to read behind a longer history.

By the ninth turn the server took most of the 131K tokens from its cache, and its first token came after 14.3 s. A cold prompt of about that size waited 90.5 s on the same server. Over the whole conversation the server read less than a quarter of what the agent sent.

The right-hand bars also show what the cache does not remove. The second turn and the ninth read a similar amount, 17.6K and 15.7K tokens, yet the ninth waited almost twice as long. So the wait does not depend on the new tokens alone. As I read it, they still have to attend to all the cached ones, and a deep conversation makes every added file more expensive.

With the cache working, what is left to tune? I ran [the same conversation without](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md) and [with a drafter](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md), a small model that speeds up the writing part. It ran under the image's default rule for keeping drafted tokens, a relaxed one that accepts them more readily than the stock rule. The image also drafts by looking up repeated text. No run has separated the two, so the gain may come from either or both:

| Nine turns to 131K tokens, first run of each | waiting for first tokens, s | writing, s | total, s |
|---|---:|---:|---:|
| without a drafter | 92.9 | 91.9 | 184.8 |
| with the drafter and the lookup | 93.6 | 14.7 | 108.3 |

Drafting cut the writing time to about a sixth and left the waiting where it was. In this test 86% of the time was then prompt reading. That share belongs to the shape of the test, about 15K new tokens per turn and answers of at most 256. An agent that adds less or writes more gets a different split, as the next section shows.

For turns of this shape two levers remain. The drafter report names faster reading at depth, through the power cap, the chunk size or the attention kernel. My own advice is a smaller turn: fewer files opened, shorter command output. Both come after reuse, because without it every turn is a cold prompt.

## In three real sessions on one task, more than nine tokens in ten came from the cache

A synthetic conversation can be kinder than real work, so I also looked at three real sessions. In October I let Claude Code run against the local model on [one task, reviewing and fixing a written brief](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md), with two builds of the model and two versions of the Sly image. All three rows cover the same brief. For heretic it was the last of three in one longer session, and the row counts only that part.

| Session | requests | median context | tokens sent | tokens read | from the cache |
|---|---:|---:|---:|---:|---:|
| heretic (Swift-1.5), Sly 1.8.1 | 43 | 104K | 4.2M | 0.19M | 95.5% |
| RedHat, Sly 1.8.1, stock acceptance | 208 | 90K | 19.0M | 1.23M | 93.5% |
| RedHat, Sly 1.9.1 | 174 | 88K | 15.0M | 1.21M | 91.9% |

The table leaves out a fourth run. Under relaxed acceptance, the default of Sly 1.8.1, the same RedHat build fell into loops and finished none of its three briefs in three hours. For the second row I had set `RADIANCE_CACTUS_DELTA` to 0, which is stock acceptance, to stop that. [My article on the two rules](https://pd-craft.github.io/r9700/articles/faster-tokens-slower-agent-task/) has the full story.

The other two sessions ran their image's default, which is the relaxed rule, with added limits on Sly 1.9.1. The one on Sly 1.9.1 still looped three times, once up to the output limit, and its averages include that.

The median request brought between 2,300 and 4,400 new tokens, depending on the session, on top of a context more than twenty times as long. A cold prompt of 90K tokens should be rare in such work: even after the agent had condensed its history, it went on from 14K to 29K tokens.

These sessions also turn the split of the drafter test around. On average the agent wrote between 1,500 and 2,900 tokens per request, reasoning included. By my estimate that is 14 to 26 s of writing against 3.5 to 5.5 s of reading; the arithmetic is under How I measured. So once the cache works, an agent that thinks this much waits mostly for the writing.

The last column is less of a score than it looks. 93.5% and 91.9% look alike, yet the third session read about 7,000 tokens per request on average and the second about 5,900. One reason is its chat template, which drops old reasoning from the history, so the match breaks at that point.

The same template also kept the history shorter, and over the whole task the two sessions read about the same. I would watch the tokens read, per request and in total, more than the hit rate.

## A lost cache looks like a slow model, and a test with one agent can miss it

A server without a working cache returns correct answers. It is only slow, and it looks like a slow model. The rule for reuse is simple: at best, the match runs from the first token to the first difference.

```mermaid
flowchart TD
  A["Agent sends the whole conversation"] --> B{"Same start as something cached?"}
  B -->|"yes"| C["Reuse up to first difference"]
  C --> D["Read only the rest"]
  B -->|"no, or changed at the front"| E["Read everything again"]
  D --> F["First token"]
  E --> F
```

> **Figure 5.** Everything after the first changed token is read again, so a change at the very front costs the whole prompt. On llama.cpp the last piece was usually read again too, even when everything matched.

I ran into four ways to lose it.

**The front of the prompt changes.** This is how I make a prompt cold on purpose: my prober writes one line with a random id at the very top. Every cold figure on this page was made that way or came first on its text. A timestamp at the head of your system prompt does the same thing to you.

**The engine keeps only one conversation.** hipfire, an engine with hand-written kernels for AMD cards, has a setting named `memory.prompt_cache_capacity`. It caches something else, and the engine reuses only the conversation it served last. I found out with two agents that shared a system prompt and took turns, each with 18K tokens of history:

| Request | new text, characters | whole request, s |
|---|---:|---:|
| agent A, first turn | 70,000 | 53.4 |
| agent B, first turn | 70,000 | 52.2 |
| agent A, second turn | 400 | 52.4 |
| agent B, second turn | 400 | 52.3 |

Four hundred characters cost as much as seventy thousand. With a single conversation the same engine reused its history correctly, so a test with one agent would have passed. This was version 0.3.0-beta, and [the report](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) found no setting that changes it.

**The switch is off for your model.** On hybrid models vLLM's prefix caching can be off although the engine's default looks on; that is what the vllm-radiance documentation says, and my launcher behaved that way. On that image it took two flags together, `--enable-prefix-caching` and `--mamba-cache-mode align`. With both flags on, the first 32K request took 43.9 s to its first token and an identical repeat 2.5 s.

**The history is rewritten.** When an agent condenses a long conversation into a summary, everything after its system prompt is new. A chat template that edits old turns does it on a smaller scale.

In the October conversation the match ended shortly before the end of the previous prompt on every turn, so the model's own last answer was always read again. That answer goes back without its reasoning, which changes its text. The server may also be able to restart only from points it saved while reading a prompt. My data does not separate the two; Appendix B has the counts.

## A benchmark has to say which prompt it sent

The cache also ruins measurements in the other direction. In September I repeated one 6K-token prompt to time llama.cpp's reading. The server found it in its cache, processed about four tokens and reported 18.5 tok/s. With a random line at the front, [two llama.cpp runs at that size](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md) read at 806 and 843 tok/s. The case is told in full in [my article on broken measurements](https://pd-craft.github.io/r9700/articles/same-answers-two-grades-broken-grader/).

The speed an engine reports for a cached prompt does not help either. Some divide the whole prompt by the wait, others count only the tokens they read again, and neither is the speed of the card. With a cache in play I compare the time to the first token and nothing else.

My prober has four kinds of prompt, and each answers a different question:

| Prompt | What it measures | What it stands for |
|---|---|---|
| random line at the front | reading speed with no cache | the first turn, or a rewritten history |
| exact repeat | the best the cache can do | almost nothing an agent sends |
| same text, new ending | whether a partial match counts | another question on the same files |
| growing conversation | the wait an agent sees | a working session |

The test runs I set up now include the first and the last. My [page on how I measure](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/) has the rule and the incident behind it.

## What to run

1. **Build two long prompts** from the code in the repository:

```bash
git clone https://github.com/pd-craft/r9700 && cd r9700 && mkdir -p bench/workloads/tmp
for n in 32000 150000; do
  python3 bench/workloads/build_prompt.py --task bench/workloads/tasks/codereview-large.task.md \
    --src bench/workloads/corpus/ts-agentic-code-runner --src bench/workloads/corpus/py-rich \
    --target-tokens $n --out bench/workloads/tmp/codereview-$n.txt
done
```

2. **Check that the cache is there.** Start a fresh server and send one long text with changing endings:

```bash
python3 bench/core/capture_engine.py probe --url http://127.0.0.1:8081/v1 --model <served-name> \
  --api chat --prompt-file bench/workloads/tmp/codereview-32000.txt --prefix-mode tail \
  --warmup 0 --reps 8 --max-tokens 256 \
  --tail "List the three riskiest functions." --tail "Which file would you split first?"
```

Every request prints one row, and a summary follows. Read `ttft_s`, the wait for the first token: high in the first row, low in all others. These are the first two rows of my September test, trimmed:

```text
{"rep": 0, "prompt_tokens": 32426, "ttft_s": 38.1669}
{"rep": 1, "prompt_tokens": 32425, "ttft_s": 3.3346}
```

3. **Then run a conversation that grows,** to the depth your agent reaches. Keep `--max-depth` below your server's window. On a server that reports its cached tokens, `new_tokens` should stay near the size of the step while the context climbs. If a request hangs here, read the server log: one of my runs lost its engine at this depth (Appendix B).

```bash
python3 bench/core/capture_engine.py conversation --url http://127.0.0.1:8000/v1 --model <served-name> \
  --prompt-file bench/workloads/tmp/codereview-150000.txt --start-tokens 10000 --step-tokens 15000 \
  --max-depth 145000 --max-tokens 256 --reps 2 --chat-template-kwargs '{"reasoning_effort": "low"}'
```

4. **If you run two agents on one server, test two conversations.** Take two different long texts, A and B. Send A, then B, then A's conversation again with one short message added, then B's the same way. If the last two requests start in a small fraction of the time of the first two, both conversations are cached. If all four take equally long, you have the hipfire case.
5. **Keep the front still.** System prompt first, then tools, then files, and anything that changes per request at the end.
6. **On vLLM, make the server count.** `--enable-prompt-tokens-details` puts the cached tokens into every reply's usage block, and `new_tokens` above depends on it.

| If you see | Then |
|---|---|
| later requests as slow as the first | the front changes, or caching is off for this model |
| one agent fast, two agents slow | the engine keeps one conversation; run one agent at a time on it, or test another engine |
| llama.cpp reads about 2,000 tokens again after a tiny change (3 s on this card) | expected with 2,048-token pieces |
| waits that grow with depth on turns of equal size | expected; make the turns smaller or condense earlier |

On llama.cpp I set nothing extra for this. The cache is on by default, and the two explicit flags changed nothing in my test.

## What I did not measure

- **Large additions on llama.cpp.** Its controlled tests changed nothing or about 25 tokens. The growing conversation ran on vLLM only, so the wait after adding a 15K-token file on llama.cpp is unknown here. One real agent session on a newer llama.cpp build read about 2,100 tokens per tool call. That is consistent with reuse working there, but the report does not measure it, and I have no waits from it. Its vLLM sessions read about twice as much per call.
- **Two agents on llama.cpp or vLLM.** Only hipfire got that test. Do not assume that the others pass it.
- **Whether drafting changes the text.** The drafter test logged times, not the replies, and no reply was longer than 256 tokens. Its report asks for a check with long answers before long unattended work.
- **Other builds and models.** The 3.1 s belongs to Qwen3.6-27B on llama.cpp b9950, the build I ran in July. The September and October runs used Qwen3.8-27B. The size of the gain will differ on yours.
- **A smaller piece size.** If my reading of the 3 s is right, a lower `-ub` would shorten it and slow down cold reading. I have not tried.
- **Which engine is best with a warm cache.** My own records disagree, and the rows on this page come from different weights, builds and prompts.

## What I take from it

I had asked how fast the card reads, and an agent mostly asks how much it has to read again. The same server gave me both answers, and only one of them describes a working day.

What is still missing is the unglamorous half: two conversations on one llama.cpp server, and a file-sized addition to a cached prefix. Those decide whether one card can carry two agents.

Next in this series is the other half of the turn, the writing, and a sampler setting that slows it down.

## How I measured

Every number is measured on one card unless the text calls it derived, or gives it as my reading or as someone else's statement. The page draws on runs from July to October 2026 and adds no new measurement. Time to first token is taken at the client, from sending the request to the first streamed token. "Cold" means that nothing of the prompt was in the cache; "cached" means that the text before the changed part was.

| Layer | July, llama.cpp | September, llama.cpp | September, vllm-radiance | October, Sly vLLM |
|---|---|---|---|---|
| Used in | Figures 1 and 2 | Figure 3 | the two-engine table | Figure 4, the drafter table |
| Model | Qwen3.6-27B, `Qwen3.6-27B-MTP-Q4_K_M.gguf` | Qwen3.8-27B, `UD-Q4_K_XL` GGUF | `RedHatAI/Qwen3.8-27B-INT4` at `bf08f3db` | `amd/Qwen3.8-27B-Quark-AWQ-MXFP4` at `5233554c` |
| Engine | b9950-961e4b26a, Vulkan | Vulkan, my production profile of the time | `stilldeadcode/vllm-radiance:0.9.3`, vLLM 0.27.1 | `ghcr.io/slybase/vllm-sly-radiance:1.6.0-rocm10.1`, vLLM 0.31.0 |
| KV cache | `f16` | `q8_0` | not printed beside this test | `fp8` |
| Window | 65,536 | 200,000 | not printed beside this test | 150,000 |
| Speculation | draft head off | draft head on | draft head, 8 tokens | off, or `syvai/Qwen3.8-27B-DFlash2-W4A16`, 7 tokens, relaxed acceptance |
| Batching | `-ub 2048 -b 4096 -fa on`, one slot | not printed beside this test | not printed beside this test | one sequence |
| Requests | 3 cold, 4 cached, after one untimed warm-up | 8 in a row | 8 in a row | 2 conversations of 9 turns and 2 cold, each with and without the drafter; one without it stopped in turn 9 |

Hardware in all of them: one AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`, 32 GB), a Ryzen 5 3600 and 31 GB of RAM. The October runs in the table had a 210 W power cap, a −100 mV voltage offset and a −21 MHz clock offset. For the September llama.cpp run, the KV type and window are part of the model name logged in its rows. The build and the piece size were not recorded beside the test.

- **Figures.** They show means of the request rows. Figure 3 shows single requests. The repeated 32K requests behind Figure 1 landed within 0.2 s of each other, cold and cached alike.
- **The long benchmark.** MRCR v2 with 8 needles ran on `Qwen3.8-27B-UD-Q6_K.gguf`, llama.cpp master `6fdd0ac` on Vulkan, `q8_0` KV, a 204,800-token window and `-ub 2048`. The report notes that no build number was recorded.
- **The real sessions.** The models were `slybase/Swift-1.5-Qwen3.8-27B-heretic-MXFP4-GPTQ` and `RedHatAI/Qwen3.8-27B-MXFP4`, both with the 7-token DFlash2 drafter and `fp8` KV. Token counts come from the usage blocks in the session transcripts. The brief was the same in all three rows. The heretic session ran three briefs, and the row holds the 43 of its 149 requests that belong to the last one; by then it had read the instructions. Both RedHat sessions ran that brief alone. The sessions were not otherwise controlled: they differ in model build, server image, chat template, the setting for accepting drafts, length, and in the third one also the written instructions.
- **How drafts were accepted.** `RADIANCE_CACTUS_DELTA` at 0 is stock acceptance, above 0 it is relaxed. The drafter run of Figure 4 left it at the image's default of 0.5. It was 0.5 in the heretic session, 0 in the first RedHat session, and 0.5 with the fade and cap of Sly 1.9.1 in the second. The RedHat run at 0.5 on Sly 1.8.1 was stopped at its 3-hour limit with none of three briefs finished, and is not counted here.
- **hipfire.** Version 0.3.0-beta with Qwen3.8-27B, one run of four requests.

**Derived on this page:** the ratios in Appendix A; the tokens read again in the September tests, from logged speed times wait; the MRCR gain without the model load, (551.3 − 70) / 39.5, where the 70 s is itself the report's estimate; the share the server read over nine turns, from the sums of the first run; "almost twice", "about a sixth" and the 86%; "more than twenty times"; the shares from the cache and the averages per request in the real sessions; the reading speeds and the gaps in Appendix B.

**Estimated:** writing and reading time per request in the real sessions. Writing is the average output per request in the transcripts divided by the server's writing speed over the whole session, loops included (101.8, 75.3 and 110.4 tok/s). It leaves out the summaries written when the agent condensed its history; the server's own token counts include them and give 16.5 to 31.3 s. Reading is the average new tokens per request divided by 1,279 tok/s. That is the speed of one 16.8K-token turn in Figure 4 (turn six, first run), on another model build and an older image. At half that speed, reading would still be the shorter part in all three sessions.

## Sources

Every document this page is written from, in the public repository:

- [`docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md) and [its campaign](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-07-13-0733-27b-serving-substrate): cold and cached waits, the prompt sizes of Figure 2, the fixed wait, the two flags that changed nothing.
- [`docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md): the prompt speeds of 190 to 222 tok/s on tiny prompts.
- [`docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md): the changed-ending test (finding 23), the two flags for hybrid models (findings 9 and 17), the reported speeds on a cache hit (finding 24), the 0.43 s repeat (finding 19). Rows: [changed endings](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-12-1330-depth-curve-mtp/results) and [exact repeats](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-09-11-2047-vllm-qwen38-27b-int4/results).
- [`docs/ERRATA.md`](https://github.com/pd-craft/r9700/blob/main/docs/ERRATA.md): the open disagreement between findings 19 and 23.
- [`docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md) and [its result file](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/results/results_128k_medium.csv): the long benchmark (§3, Throughput).
- [`docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md) and [`docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md): the growing conversation without and with the drafter, the cache steps of 64 and 880 tokens. Rows: [without](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-10-22-1324-vllm-sly-mxfp4-depth) and [with](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-10-22-1406-vllm-sly-mxfp4-dflash).
- [`docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md), [`template_tokens.json`](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/template_tokens.json) and [`slowness.json`](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/slowness.json): the three real sessions, their token counts and writing speeds, the run that looped, and the effect of the chat template.
- [`docs/findings/agentic/2026-10-31-1640-agentic-thinking-volume-and-levers.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-1640-agentic-thinking-volume-and-levers.md): tokens read per tool call, llama.cpp b11448 against vLLM (finding 9).
- [`docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md): the two-agent test and the state that cannot be wound back (§3.6), reuse within one conversation (§9b).
- [`docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md): the discarded sweep that timed the cache.
- [`docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md): the GPU memory fault mentioned in Appendix B, and the setting it credits with ending it.
- [`bench/core/capture_engine.py`](https://github.com/pd-craft/r9700/blob/main/bench/core/capture_engine.py): the prober and its prompt modes.

## Reproduce

The repository is [pd-craft/r9700](https://github.com/pd-craft/r9700). The July server, from the report:

```bash
MODEL=/path/to/Qwen3.6-27B-MTP-Q4_K_M.gguf BACKEND=vulkan PORT=8081 \
  CTX=65536 NP=1 KV=f16 MTP=0 UB=2048 B=4096 FA=on \
  bash stack/serve/llamacpp/serve_llamacpp.sh start
```

The cold and the cached probe of Figure 1 differ in one word, `--prefix-mode unique` against `--prefix-mode shared`. The two probes under What to run are the shapes of Figures 3 and 4; the closing questions there are examples, not the ones I used.

The figures rebuild from committed rows:

```bash
python3 bench/core/figures.py check  --spec docs/articles/s2-1-prefix-reuse-decides-agent-wait/figures.json
python3 bench/core/figures.py render --spec docs/articles/s2-1-prefix-reuse-decides-agent-wait/figures.json --png
```

## Appendix A: every cold and cached pair

The rows are separate experiments. They differ in model, build, prompt and what was cached, so the ratios do not rank anything. Prompt sizes and waits are means of the requests in the row.

<!-- ledger: 60 -->
| Engine and date | prompt tokens, cold / cached | what changed | cold, s | cached, s | ratio (derived) | cached requests |
|---|---:|---|---:|---:|---:|---:|
| llama.cpp b9950, July | 32,264 / 32,242 | nothing | 42.66 | 3.12 | 13.7 | 4 |
| llama.cpp b9950 with the two flags, July | 32,263 / 32,242 | nothing | 42.67 | 3.11 | 13.7 | 4 |
| llama.cpp, September | 32,426 / 32,426 | last 25 tokens or so | 38.17 | 3.34 | 11.4 | 3 |
| llama.cpp, September | 32,426 / 32,426 | nothing, other questions in between | 38.17 | 3.36 | 11.4 | 4 |
| llama.cpp, September, other run, 220K window | 32,407 / 32,407 | nothing, sent straight after | 39.26 | 0.43 | none, open conflict | 1 |
| vllm-radiance 0.9.3, September | 32,313 / 32,313 | last 25 tokens or so | 44.31 | 2.53 | 17.5 | 3 |
| vllm-radiance 0.9.3, September | 32,313 / 32,313 | nothing, other questions in between | 44.31 | 2.43 | 18.2 | 4 |
| vllm-radiance 0.9.3, September, other run, both flags | 32,294 / 32,294 | nothing | 43.93 | 2.53 | 17.4 | 1 |

The cold prompts of July carry one extra line with a random id, which is why they are some 20 tokens longer.

**The last piece at 133K tokens.** MRCR asks many questions about one long transcript; [the article on that run](https://pd-craft.github.io/r9700/articles/copies-right-counts-wrong-at-131k/) has the scores. The report's row for the later questions shows what is read again:

| MRCR, one question at 133K tokens | first question | each later question |
|---|---:|---:|
| tokens from the cache | 0 | 130,945 |
| tokens read | 132,997 | 2,052 |
| time per question, s | 551.3 | 39.5 (median) |

The 2,052 tokens are one piece plus four. The time covers the whole question, answer included. By the report's estimate the first one also carries about 70 s of loading the model; without that the gain is roughly 12 times. The first read ran at 294 tok/s, far below the 813 tok/s the report quotes for moderate contexts.

**The repeats that were faster.** Twice in September an exact repeat did not read the last piece again. The 0.43 s in the fifth row belongs to a repeat sent straight after the first request, and its counters suggest that it read about five tokens. The repeated 6K prompt that reported 18.5 tok/s processed about four. In Figure 3 the exact repeats had other questions in between, and each read about 2,090 tokens. That would fit a second saved state at the very end of a prompt, usable only when the next prompt is the same. But July's exact repeats also came in a row, and they waited 3.1 s each. The builds differ, I have not tested it, and the question stays open.

**Reported speed on a cache hit.** For the cached requests of the September test, vllm-radiance logged 11,706 to 13,429 tok/s and llama.cpp 618 to 627. The first divides the whole prompt by the wait, the second counts only what it read again. The July llama.cpp rows show about 10,300 tok/s for the cached prompt, again the whole prompt divided by the wait.

## Appendix B: the growing conversation, turn by turn

Both runs of the server with the drafter, and the first run without it. The second run without the drafter lost its ninth turn to a GPU memory fault: the request hung for more than six minutes, then the engine was dead. So only the first run is complete. All these runs predate the setting that [a later report](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md) credits with ending those faults, on the evidence of three clean boots on one kernel. [My article on the fault](https://pd-craft.github.io/r9700/articles/gpu-fault-bit-44-one-variable/) tells how I got there.

<!-- ledger: 61 -->
| Turn | context | from the cache | read new | wait with drafter, s, run 1 | run 2 | wait without drafter, s, run 1 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10,408 | 0 | 10,408 | 3.70 | 3.80 | 4.74 |
| 2 | 26,366 | 8,800 | 17,566 | 7.36 | 7.36 | 7.14 |
| 3 | 41,426 | 24,640 | 16,786 | 8.23 | 8.25 | 7.93 |
| 4 | 55,837 | 40,480 | 15,357 | 8.52 | 8.53 | 9.13 |
| 5 | 71,402 | 54,560 | 16,842 | 10.96 | 11.11 | 10.46 |
| 6 | 87,198 | 70,400 | 16,798 | 13.14 | 13.21 | 13.26 |
| 7 | 101,881 | 86,240 | 15,641 | 13.39 | 13.35 | 12.66 |
| 8 | 116,221 | 100,320 | 15,901 | 14.00 | 13.98 | 12.54 |
| 9 | 131,017 | 115,280 | 15,737 | 14.32 | 14.22 | 15.06 |

Context and cache columns are from run 1 with the drafter. Without it the ninth turn had 130,732 tokens, 115,648 of them cached, and read 15,084 new; cold prompts of about 135,690 tokens on that server waited 90.2 and 90.5 s. The speed at which new tokens were read fell from 2,386 tok/s on the second turn to 1,099 on the ninth, in run 1 with the drafter.

**Where the match ended.** The cached part stopped before the end of the previous prompt on every turn: 941 to 1,729 tokens before it with the drafter, 97 to 687 without. One cause is visible in the numbers. With the drafter the server matches in steps of 880 tokens, without it in steps of 64. The step alone does not explain the whole gap, and I do not know what does.

## Glossary

- **Time to first token** is the wait from sending a request to the first generated token. On a long prompt it is mostly prompt reading (prefill).
- **Prefix cache** is stored work from earlier requests that a server reuses when a new prompt starts with the same tokens.
- **KV cache** is the stored attention state of the tokens read so far; the prefix cache keeps it between requests.
- **Hybrid model** here means that most layers keep a fixed-size running state and only some keep a record per token.
- **Drafter, draft head** propose a few tokens ahead for the big model to check in one step (speculative decoding).
- **Piece** in this text is llama.cpp's micro-batch (`-ub`), the number of prompt tokens it processes in one pass.

## Corrections

None yet.

## Disclosure

I bought the card myself and have no affiliation with AMD, the llama.cpp, hipfire, vLLM or Radiance projects, the image maintainers or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports; I edit it and I own every claim in it. The data and the reports are in the public repository linked under Reproduce.
