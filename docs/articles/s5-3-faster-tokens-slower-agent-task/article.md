<!-- article
id: S5.3
version: 1
updated: 2026-12-27
published: none
-->

# One agent task, one run per draft setting: 65% faster decode, but 2.4 times as long

**On my community vLLM build for AMD cards, a relaxed draft setting raised tokens per second while my coding agent repeated itself. It is a case study of single sessions, and a reason to time the whole task before you keep such a setting.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

In October my coding agent worked for three hours on my R9700 and finished nothing. The speed meter looked great the whole time: about 150 tokens per second from a 27B model on a 32 GB card. Part of that was the same few lines, written again and again. Nine replies ran away like this, and they hold at most 36% of all the tokens.

My main suspect is one number. It decides how strictly the big model checks the tokens that a small drafter proposes, and my vLLM image sets it to a relaxed value by default, because that is faster.

So I ran one review task twice, once relaxed and once with the stock rule. The relaxed session wrote 65% faster and needed 2.4 times as long.

One session per setting proves little on its own. But the reason can be worked out from the code, and it tells you when to expect the trap.

## The short version

- **The result:** on the same task and image, the relaxed session decoded at 92.0 tok/s against 55.8, and needed 89 minutes against 36.
- **Where the time went:** it wrote four times as many tokens, and half of them sat in replies that had fallen into a loop. As I read the code, the relaxed rule takes away much of the chance to turn down a repeated token.
- **The condition to check first:** both sessions sent all of the agent's old reasoning back to the model. With the relaxed rule, the image's maintainer saw 20 and 15 of 32 runs loop that way in two rounds, and 3 of 32 with only the newest reasoning.
- **What the stock rule costs:** speed. On the older image it decoded about 29 to 38% slower than the relaxed rule does outside its loops. It is no guarantee against loops either.
- **What to do:** for long agent work on Sly 1.8.1 or 1.9.1, go back to the stock rule, check what your chat template sends, and compare settings by minutes per task. Newer versions have changed the rule, and I have not compared the two there.

![Two pairs of horizontal bars for one review task, one agent session per setting. Decode speed: 55.8 tokens per second with stock draft acceptance, 92.0 with relaxed acceptance. Time to write the review: 36 minutes with stock acceptance, 89 minutes with relaxed acceptance.](img/F1.svg)

> **Figure 1.** The same two sessions, measured two ways. The left panel is the number a benchmark reports, the right one is what I waited for.

I run vLLM from a community container image, `ghcr.io/slybase/vllm-sly-radiance`, Sly for short; the relaxed rule is an addition of that image.

The chat template, the text pattern that turns a conversation into a prompt, decides whether the agent's old reasoning goes back to the model with every request. In both sessions of this comparison all of it did; the newer image's own template sends only the newest part.

## A short speed test cannot show a loop

A drafter is a small model that proposes the next few tokens, seven in my setup. The 27B model checks them in one step, keeps the first ones it accepts and adds one of its own. The more tokens it keeps, the faster the text comes.

The stock rule accepts a drafted token in a way that leaves the big model's own choices unchanged. You get the same distribution of answers, only sooner. The relaxed rule accepts more often than that. Sly calls it Cactus, and `RADIANCE_CACTUS_DELTA` sets how far it may go: 0 is the stock rule, 0.5 is the default of the images I used.

[My short benchmark on the newer image](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md) shows what the relaxed rule buys:

![Paired horizontal bars for prompts of about 10K, 50K and 100K tokens: mean tokens per checking step. Stock acceptance: 3.69, 2.87 and 3.98. Relaxed acceptance: 4.76, 3.75 and 3.69. Relaxed is higher at the first two depths and lower at the third.](img/F2.svg)

> **Figure 2.** About 30% more tokens per step at the first two prompt sizes and 7% fewer at the third. With two requests per bar, I would not read much into any single pair.

By my derivation from the logged rates, a step takes about the same time under both rules, so more tokens per step means more speed. From this chart I would have kept the relaxed rule.

What the test cannot show is a loop. Every reply in it stopped after 256 tokens. Of the nine loops you will see in Figure 5, eight began further into a reply than that.

## The first agent session ran for three hours and finished nothing

The task was real work. Claude Code, driven by the local model, had to review and fix three written briefs, the instructions for a coding job. The model was RedHat's 4-bit build of Qwen3.8-27B, `RedHatAI/Qwen3.8-27B-MXFP4`, on Sly 1.8.1 with the relaxed default.

[I stopped it at my three-hour limit](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md) with none of the three briefs done. Its transcript reads like this:

```text
Let me reconsider. Let me verify the max-lines-per-function by other means.
Let me reconsider. Let me verify the max-lines-per-function by other means.
Let me reconsider. Let me verify the max-lines-per-function by other means.
```

That line appears 1,012 times in one reply. In another reply the model wrote "OK, I'm going in circles. Let me just do the probes" 263 times. It could describe the loop, and it could not leave it.

The loops then broke something else. When an agent's history gets long, the agent asks the model to condense it into a summary. Here the same looping model had to write that summary, and 15 attempts failed.

Afterwards I set the rule to stock and gave the same model one of the other briefs. It finished, in three parts with two restarts between them:

| Sly 1.8.1, full review and fix | relaxed, three briefs | stock, one brief |
|---|---:|---:|
| Result | cut at 3 h, none finished | finished |
| Time, min | 180 | about 111 |
| Replies with over 100,000 characters of reasoning | 9 | 0 |
| Replies cut at the output limit of 64,000 tokens | 8 | 0 |
| Failed attempts to condense the history | 15 | 0 |
| Log intervals with nearly every draft accepted | 72.8% | 1.1% |
| Decode over the whole session, tok/s | 149.9 | 75.3 |

Please do not read this as a fair comparison. The relaxed session got stuck on a contradiction in its first brief, and the stock session never saw that brief.

Look at the last row, though. The session that finished nothing was twice as fast by the usual measure. Outside the loops the relaxed session decoded at 113.2 tok/s. The loops lifted the average, because nothing is easier to draft than a sentence that has just been written.

The setting does not trap every session either. A finetune of the same base model, called heretic, ran all three briefs with the same relaxed rule in 41 minutes. It had one loop, hit the output limit once, and recovered. Its log still had nearly every draft accepted in 15.5% of the intervals.

## On the same image and task, the relaxed session wrote four times as much

By then a newer image was out. Sly 1.9.1 keeps the relaxed rule but limits it, which I come back to below. That gave me the chance for [a cleaner test](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-0000-redhat191-sharp-w208-blind.md): same image, weights, drafter, chat template, brief and instructions, all in one afternoon, with a fresh server for each session. Only the rule changed.

The task was the first step of the job. The agent writes its own review of one brief, and only then opens a reference review by a much larger model to compare the two. My script ended each session at the moment it opened the reference. Both sessions had written their review by then, so both count as finished.

![Horizontal bars for three agent sessions on the same review task, in thousands of tokens. Stock acceptance on Sly 1.8.1 wrote 144 in total and 0 in replies with a loop. Stock on Sly 1.9.1 wrote 120 and 0. Relaxed on Sly 1.9.1 wrote 492 in total, 240 of them in replies with a loop.](img/F3.svg)

> **Figure 3.** The fair pair is the second bar against the third. The first bar is a stock session on the older image, so it is not a repeat of the second.

Seven replies of the relaxed session fell into a loop. The worst one repeated a single line 1,464 times, up to the output limit:

```text
Actually, let me reconsider. Let me check if [a project tool] is registered in the eslint config.
```

*Do the loops explain the lost time?*

A good part of it, as far as I can derive. The gap between the two sessions is 53 minutes, and the looped replies took somewhere between 27 and 43. The high end assumes the session's median speed. Loops run faster than that, so the low end assumes the 150 tok/s of my failed session. I did not measure their speed.

They do not explain all the extra writing. Without the looped replies, the relaxed session still wrote about twice as much as the stock one. It also made 131 tool calls against 81. I don't know why, and with one session each it can be chance.

*Was the longer review at least better?*

I see no sign of it. One blind grader, itself a language model, gave the relaxed review 16 of 38 points and the stock one 21. Before the test I had set five points as the smallest difference that counts. This one just reaches the line, with one review per setting, so for me the question is open.

*How large is chance here?*

I can't give you a spread, because I never repeated a session unchanged.

What I have is six stock sessions on this review task. Four of them ran on the same 1.9.1 image: they took 21, 36 and 40 minutes, and one was cut at its one-hour limit without a review. They differ in the chat template, and [two of them](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-11-01-0000-redhat191-dp-sharp-w208-blind.md) also in the power state.

The two on the older image took 43 and 47. The relaxed session's 89 is the longest finished one I have, but nobody knows how long the cut session would have needed.

The cut session is a warning of its own: [the stock rule does not guarantee a finished task](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-0000-redhat191-sharpsly2-w208-blind.md). Its template sent back only the newest reasoning. My 40-line loop detector found no loop in it, but a second check, by a small language model, found the same reasoning worked out again in two to six of its largest replies. It was interrupted, so I don't count it as a result for either side.

## Once the model is half sure, the relaxed rule of Sly 1.8.1 accepts every drafted token

Why would a looser check end in repetition? [I read the rule in the image's code](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-1745-reasoning-replay-sharp-template-cactus-loops.md) and worked out what it does to a repeated sentence. The rule itself is in the code; the chain from there to the loop is my reasoning.

Say the model has just written a sentence for the third time. The drafter proposes the same words again and is certain about them. The big model is less certain: it gives the next word of the copy 60%, for example.

The stock rule turns that word down 40% of the time, and each rejection is a chance to write something else. The relaxed rule of Sly 1.8.1, the image of the failed session, never does. The review pair ran on 1.9.1, which has a weaker version: a cap always leaves half of the stock chance to turn a token down, or more, and a fade switches the rule off in the course of a long reply.

| Model's own probability for the repeated token | stock | relaxed, Sly 1.8.1 | relaxed, Sly 1.9.1 |
|---|---:|---:|---:|
| 20% | 80% | 40% | 40% |
| 50% | 50% | 0% | 25% |
| 60% | 40% | 0% | 20% |
| 90% | 10% | 0% | 5% |

The columns give the chance that the drafted token is turned down, computed from the formula for a drafter that is certain. The last column holds for the start of a reply, before the fade.

Is 5% instead of 10% enough to matter? Over a whole line it adds up. As an illustration, take a line of 20 tokens where the model gives each one 90%. The stock rule lets the full copy through 12% of the time, the relaxed rule of 1.9.1 about 36%.

Then it feeds itself. [Research on repetition](https://arxiv.org/abs/2206.02369) found that a model gives a sentence more probability the more often it has already been repeated. More probability means more accepted copies, and more copies mean more probability.

```mermaid
flowchart TD
  A["A sentence repeats"] --> B["Drafter proposes the copy"]
  B --> C["Model finds copy more likely"]
  C --> D{"Drafted token turned down?"}
  D -->|"stock: more often"| E["Another word, a way out"]
  D -->|"relaxed: less often, or never"| F["Copy is written"]
  F --> A
```

> **Figure 4.** The loop as I understand it. The relaxed rule does not start the repetition, it narrows the way out.

One exit stays open even on the older image: after a fully accepted draft the model adds one token of its own by its normal rule.

## The newer image lets loops end, but late

The fade of Sly 1.9.1 starts at 4,096 tokens into a reply and is complete at 16,384. From there on, the stock rule applies. Did it end my loops? I looked at the failed session on the older image and at two relaxed sessions on the newer one: the review, and a full job of review and fix.

![Nine horizontal lines, one per looping reply, from the estimated start of the loop to the end of the reply, in thousands of tokens. Sly 1.8.1: 5.2 to 64.0, 1.2 to 64.0 and 0.0 to 64.0. Sly 1.9.1, the review task: 0.6 to 46.7, 3.2 to 64.0 and 8.1 to 39.1. Sly 1.9.1, the full job: 12.8 to 21.5, 1.1 to 14.0 and 1.5 to 64.0.](img/F4.svg)

> **Figure 5.** The three most repetitive replies of each session, not all of its loops. On Sly 1.9.1 four of the six ended by themselves, but five of the six were still running when the fade was complete.

Cap and fade help. On the older image, all three loops shown ran into the output limit; on the newer one, two of six did. But four of the six began within the first 4,096 tokens, while the rule was at full strength.

And a loop does not end when the rule does. In the review session all three loops shown went on after the fade, for another 23,000, 30,000 and 48,000 tokens, and the output limit had to cut the last one. By then, I think, the model itself expects the next copy, and no acceptance rule can help.

[The full job](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md) does not fit my headline. It finished in 87 minutes, where the stock session on the older image had needed about 111. Its review step took only 14 minutes, but that review found 1 of the reference's 19 points, against 9 in the older stock session. It had another image, another template and tighter instructions, so I can't credit the rule with the speed or blame it for the review.

## In the maintainer's tests, sending all old reasoning back makes loops far more likely

I was not the first to see this. [A user had reported it](https://github.com/SlyBase/vllm-sly-radiance/issues/164) on October 19 for version 1.5.1, and by that report the same task finished with the stock rule. The maintainer then ran such requests many times over, which I have not done. These are the maintainer's counts with the heretic build, as I read them on December 27:

| The request, and the rule | Old reasoning in the prompt | Runs with a loop | Runs without a result |
|---|---|---:|---:|
| One user message: relaxed, as in 1.8.1 | none | 11 of 32 | not given |
| One user message: stock | none | 2 of 16 | not given |
| One user message: relaxed, with cap and fade | none | 1 of 16 | not given |
| Agent, 189 messages: relaxed, 1.9.0 with its default cap and fade | all of it | 20 of 32 | 22 of 32 |
| The same, second run | all of it | 15 of 32 | 19 of 32 |
| The same | only the newest | 3 of 32 | 3 of 32 |
| A second agent request, same rule | all of it | not given | 13 of 32 |
| The same | only the newest | not given | 3 of 32 |

The first three rows come from [the release notes of 1.9.0](https://github.com/SlyBase/vllm-sly-radiance/releases/tag/v1.9.0), the others from [those of 1.9.1](https://github.com/SlyBase/vllm-sly-radiance/releases/tag/v1.9.1). The maintainer has another definition of a loop than I do and tested at medium reasoning effort, while my agent asks for high. So compare the rows with each other and not with my sessions.

From the first half the maintainer concludes that cap and fade bring the loops down to the level of the stock rule, at 12% more speed, and [keeps the relaxed rule as the default](https://github.com/SlyBase/vllm-sly-radiance/blob/v1.13.4/docs/CACUS-STABILITY-DEFAULT.md).

That test had a single user message and no history. The second half has the length of a real agent session, and there about half of the runs looped even on 1.9.0, where cap and fade are on by default. Of all these tests it comes closest to my review pair.

A run without a result looped or used up its token budget. Over both agent requests the maintainer counts 35 of 64 such runs with all the reasoning in the prompt, and 6 of 64 with only the newest. That adds the second request to the first run of the first one; it is not the sum of the two loop counts above it.

*So is the template the better lever?*

By these counts it is a strong one. It has a price: in the maintainer's quality test the model found the expected answers less likely without the old reasoning. A blind judge of 12 real agent sessions saw no systematic difference, though.

The new template was not enough for me: my full job ran with it and the relaxed rule, and still looped three times. The agent test has no row with the stock rule, so I can't say which of the two helps more.

The rule has changed since. From version 1.13.4, [the maintainer writes](https://github.com/SlyBase/vllm-sly-radiance/issues/164), the fade counts the prompt as well. An agent whose context is past about 16,000 tokens then gets the stock rule from the first token.

In the maintainer's check with an agent turn of about 105,000 tokens, none of 16 runs looped, but only 10 of the 16 were usable. And the maintainer points out that the stock rule itself still repeats, in 2 of 16 runs in the table above. I run 1.14.1 today, still with 0.

## Minutes and tokens per task show what tokens per second hide

What would have warned me? Not the speed. These numbers would, from the fair pair on Sly 1.9.1:

| One review, one session each | stock | relaxed |
|---|---:|---:|
| Decode, tok/s | 55.8 | 92.0 |
| Time for the review, min | 36 | 89 |
| Tokens written, thousands | 120 | 492 |
| Longest reply, tokens | 15,320 | 64,000 |
| Replies over 16,384 tokens | 0 | 8 |
| Replies with a loop | 0 | 7 |

The first row is the only one where the relaxed rule wins. The longest reply is the cheapest alarm of all: a reply that ends exactly at your output limit was cut, and it is worth opening.

The server log has a second alarm. vLLM prints how many tokens it gets per step, and with seven drafted tokens the ceiling is 8. In the failed session on the older image, 72.8% of the log intervals were at 7 or above. In its stock follow-up it was 1.1%, and those were moments of copying code.

This alarm is weaker on the newer image: my full job looped three times and had 11.3%. I did not count the intervals of the review pair.

*So what does the safe setting cost?*

Real speed. On the review pair, stock decoded 39% slower. On the older image it ran at 70.4 to 80.1 tok/s, against 113.2 for the relaxed rule outside its loops, with different text at different depths. If your work is short replies, that is a price you would notice, and a loop has little room in them.

## What to run

This applies to what I tested: Qwen3.8-27B with a seven-token drafter on Sly 1.8.1 and 1.9.1, one agent at a time. In the issue, a user saw loops sooner with several contexts in use.

1. **Check what your server uses.** No output means that the image's own default is active:

```bash
docker exec <container> sh -c 'env | grep RADIANCE_CACTUS'
```

2. **For agent work, start the container with the stock rule:**

```bash
docker run -e RADIANCE_CACTUS_DELTA=0 <your usual options> ghcr.io/slybase/vllm-sly-radiance:1.9.1-rocm10.1 <your usual arguments>
```

3. **If you keep the relaxed rule, don't send all old reasoning back.** This prints the name of the image's own template; one that ends in `sly2` sends only the newest part. A file you pass with `--chat-template` replaces it, and a client that sets `preserve_thinking` overrides it:

```bash
docker exec <container> head -1 /opt/qwen-fixed.jinja
```

4. **Watch the tokens per step** while the agent works. Values near 8 that stay there for minutes are worth a look at the transcript:

```bash
docker logs <container> 2>&1 | grep -o "Mean acceptance length: [0-9.]*" | tail -30
```

5. **Time one real task per setting**, and write down the minutes, the tokens and the longest reply. Repeat it if you can; I had one session per setting.

| Your situation | What I would do |
|---|---|
| Sly 1.8.1, long reasoning or an agent | use 0 |
| Sly 1.9.1, long reasoning or an agent | use 0; both of my sessions with the relaxed default looped, one with each kind of template |
| Sly 1.13.4 or later | by the maintainer's description long contexts get the stock rule anyway; I keep 0 and have not compared |
| Short replies of a few hundred tokens | measure both on your own prompts; in my short test the relaxed rule was ahead at two of three sizes |
| A value in between, such as 0.3 | I have no finished session with one, and by the formula it is hardly safer (Appendix C) |
| Another engine with a relaxed or "lossy" acceptance option | time a full task before you turn it on |

## What I did not measure

- **How often it happens.** I have one session per setting on this task. A second relaxed session might finish without a loop, and then "2.4 times" becomes "sometimes".
- **The rule as the only cause.** The mechanism is worked out from code and transcripts. I did not replay a looping moment under both rules; the one request I did replay looped under neither.
- **Stronger brakes.** You can make the fade start earlier; a user in the issue got fewer loops that way, but not zero. In 1.12.0 the maintainer added `RADIANCE_CACTUS_ESCAPE`, off by default, which mixes the stock rule back in. I have tried neither, nor a lower output limit.

## What I take from it

I had been tuning the wrong number. Tokens per second tells me how fast the server writes, and an agent can write very fast and get nowhere. Since then I judge a setup by one real task on the clock.

The second lesson is about defaults. "Faster" was true, and it was measured on short replies. If a setting changes what the model is allowed to say, a speed test can't clear it.

What is missing is repetition: the same pair three or four times, on the current image. Until then this stays a case study, and my server stays at 0.

## How I measured

Every number is measured on my card unless the text calls it derived, estimated, my reading, or someone else's statement. The page draws on runs of October 30 to November 2, 2026, and adds no new measurement.

| Layer | First session and its follow-up, October 30 | Full job on the newer image, October 30 | The review pair, October 31 |
|---|---|---|---|
| Used in | the table of the three-hour session, Figure 5 | Figure 5 | Figures 1, 3 and 5, the table of minutes and tokens |
| Image | `ghcr.io/slybase/vllm-sly-radiance:1.8.1-rocm10.1` | `ghcr.io/slybase/vllm-sly-radiance:1.9.1-rocm10.1` | the same 1.9.1 image, `sha256:9744caf3…` |
| vLLM version it reports | 0.32.0 | 0.32.0 | 0.32.0 |
| `RADIANCE_CACTUS_DELTA` | 0.5, then 0 | 0.5 with cap and fade | 0 and 0.5, with cap and fade |
| Chat template | froggeric v22.5, sends all old reasoning back | v22.5-sly2, newest reasoning only | v22.5 with a request to be brief, sends all old reasoning back |
| Task | three briefs, then one | one brief, tighter instructions | the review step of that brief |
| Limit per session | 3 h; the follow-up ran in parts of 4.5, 60 and 47 min | 3 h | 2.5 h, not reached |

The same in all of them: `RedHatAI/Qwen3.8-27B-MXFP4` at `16a86728`, the drafter `syvai/Qwen3.8-27B-DFlash2-W4A16` at `4d30ec73` with 7 tokens per step, the MXFP4 format (4-bit weights), an `fp8` KV cache, a window of 262,000 tokens, one sequence, temperature 1.0, top-p 0.95 and top-k 20. The client was Claude Code 2.1.312 with an output limit of 64,000 tokens per reply. The hardware is one AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`, 32 GB) with a Ryzen 5 3600 and 31 GB of RAM.

- **Power state.** The review sessions ran with a 210 W limit in the `POWER_SAVING` profile. In both, the memory clock's median was 875 MHz, against 1,258 MHz in the short tests, so 55.8 and 92.0 tok/s compare with each other and not with other pages. A snapshot of the evening before shows a voltage offset of −80 mV. The sessions' own records do not have the offset, and the report on the first session does not give a power state.
- **Time.** From the first event of the transcript to the moment the agent opened the reference review.
- **Decode speed.** For the review sessions it is the median of the server's 10-second log intervals without prompt reading. For the first session and its follow-up it is the rate over the whole session from `slowness.json`; the rates "outside the loops" are means over the intervals below 7 tokens per step.
- **Loop.** In the review sessions, a reply counts as looping when 80% of the lines in some stretch of 40 lines had already appeared in the same reply. Figure 5 uses the same rule to find the start. The start in tokens is an estimate from the position in characters. For the first session the table counts replies with more than 100,000 characters of reasoning. The two counts do not compare. The maintainer's count uses the compression ratio of the last 4,000 characters and other output limits than mine.
- **Tokens in looped replies.** The whole reply is counted, with the part before the loop.
- **Figure 2.** Two requests of 256 tokens per depth, prompts of about 10,158, 49,327 and 97,953 tokens. The stock run had a window of 262,000 tokens and the relaxed one 110,000. The report puts the difference in step time between the two at 0.8 to 1.6%, derived from the logged rates.
- **Statements by others.** The loop counts and the quality test of the maintainer, the choice of default, the change in 1.13.4 and the user's report are theirs. I read them on 2026-12-27. The issue was closed on December 4 for lack of activity.

**Derived, on this page unless a report is named:**

- 65%, 2.4 times, four times, the half, and stock 39% slower: from the rows of the review pair.
- At most 36% in the opening: nine replies of at most 64,000 tokens, of 1,599,249. It is an upper bound for these nine; the failed summaries are not in it.
- 53 minutes: 5,337 minus 2,182 s. 27 to 43 minutes: 239,521 tokens at 149.9 and at 92.0 tok/s.
- "About twice as much" without the looped replies: 252,404 against 120,001 tokens.
- 29 to 38%: 80.1 and 70.4 against 113.2 tok/s.
- 0.8 to 1.6% between the steps per second of the two rules: derived in the report on the short test.
- About 30% and 7% in Figure 2, and the 23,000, 30,000 and 48,000 tokens after the fade.
- The table of rejection chances, and the 12% and 36% for a line of 20 tokens (0.90 and 0.95 to the power of 20). The illustration leaves out that the model adds every eighth token itself.

**Without a public row:** the rates outside the loops come from server logs that are not published; the report and its grading files print them. The transcripts are not published either, only the counts taken from them.

## Sources

Every document this page is written from:

- [`2026-10-31-0000-redhat191-sharp-w208-blind.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-0000-redhat191-sharp-w208-blind.md): the review pair, the session at 0.3 and the grading. Rows: [the session table](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-31-0000-redhat191-sharp-w208-blind/results/appendix.md).
- [`2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-30-1552-dpf-brief-fix-heretic-vs-redhat.md): the failed session, its stock follow-up, the full job on Sly 1.9.1 and the heretic session. Rows: [`slowness.json`](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/slowness.json), [the failed session's counts](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/redhat/metrics.json) and [the notes on its loops](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-30-0947-dpf-brief-ab/results/redhat-loop-research.md).
- [`2026-10-31-1745-reasoning-replay-sharp-template-cactus-loops.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-1745-reasoning-replay-sharp-template-cactus-loops.md): the rule in the code, the acceptance table and where the loops start (section 5). Rows: [`loop_onset.jsonl`](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-31-0000-agentic-thinking-volume/results/loop_onset.jsonl).
- [`2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md): the short test and the power state. Rows: [stock](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth/results) and [relaxed](https://github.com/pd-craft/r9700/tree/main/campaigns/perf/2026-10-30-1951-vllm-redhat-sly191-dflash-depth/results).
- [`2026-10-31-0000-redhat191-sharpsly2-w208-blind.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-0000-redhat191-sharpsly2-w208-blind.md), [`2026-10-31-0000-redhat-sharp-w208-blind.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-10-31-0000-redhat-sharp-w208-blind.md) and [`2026-11-01-0000-redhat191-dp-sharp-w208-blind.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/agentic/2026-11-01-0000-redhat191-dp-sharp-w208-blind.md): the other stock sessions of Appendix A.
- [`settings.md`](https://github.com/pd-craft/r9700/blob/main/docs/guides/vllm/settings.md): the settings for the rule, the cap and the fade.
- Upstream: [the issue with the user's report](https://github.com/SlyBase/vllm-sly-radiance/issues/164), the release notes of [1.9.0](https://github.com/SlyBase/vllm-sly-radiance/releases/tag/v1.9.0) and [1.9.1](https://github.com/SlyBase/vllm-sly-radiance/releases/tag/v1.9.1), and [the maintainer's decision on the default](https://github.com/SlyBase/vllm-sly-radiance/blob/v1.13.4/docs/CACUS-STABILITY-DEFAULT.md).
- Xu et al., [*Learning to Break the Loop*](https://arxiv.org/abs/2206.02369), 2022: repetition makes itself more likely. I cite it as my report does.

The failed session and three others of that day also appear in [my page on prefix reuse](https://pd-craft.github.io/r9700/articles/prefix-reuse-decides-agent-wait/), which looks at how much of each prompt came from the cache. The review pair is also in [the story of the 27B](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/). How I measure in general is on [the rules page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/).

## Reproduce

The repository is [pd-craft/r9700](https://github.com/pd-craft/r9700). The server of the review pair, once per value:

```bash
PROFILE=sly-redhat/redhat-mxfp4-dflash CACTUS_DELTA=0 PORT=8000 \
  IMAGE=ghcr.io/slybase/vllm-sly-radiance:1.9.1-rocm10.1 MAXLEN=262000 MAXSEQS=1 KV_DTYPE=fp8 GPU_UTIL=0.93 \
  CHAT_TEMPLATE=$PWD/campaigns/agentic/2026-10-31-0000-redhat191-sharp-w208-blind/sharp-chat_template.jinja \
  bash stack/serve/vllm/serve_vllm.sh start
```

The [campaign folder](https://github.com/pd-craft/r9700/tree/main/campaigns/agentic/2026-10-31-0000-redhat191-sharp-w208-blind) has the exact prompt, the limits and the script that ran the sessions. The project under review is private, so you cannot repeat my task; use one of your own. The loop detector is [`loop_onset.py`](https://github.com/pd-craft/r9700/blob/main/campaigns/agentic/2026-10-31-0000-agentic-thinking-volume/loop_onset.py) and reads Claude Code transcripts.

The figures rebuild from committed rows:

```bash
python3 bench/core/figures.py check  --spec docs/articles/s5-3-faster-tokens-slower-agent-task/figures.json
python3 bench/core/figures.py render --spec docs/articles/s5-3-faster-tokens-slower-agent-task/figures.json --png
```

## Appendix A: the vLLM sessions behind this page

All with the seven-token drafter. "Written" is the server's own token count, except in the row of 2,556 s, where a part is estimated.

**The whole job, review and fix.** The last column counts replies with over 100,000 characters of reasoning. In the third row only one of the two is a loop; the report counts three loops there by reading, two of them shorter.

<!-- ledger: 60 -->
| Image, model build | rule | briefs | result | time | written | very long replies |
|---|---|---:|---|---:|---:|---:|
| 1.8.1, RedHat | relaxed | 3 | cut at the limit, none finished | 180 min | 1,599,249 | 9 |
| 1.8.1, RedHat | stock | 1 | finished | about 111 min | 489,768 | 0 |
| 1.9.1, RedHat | relaxed, cap and fade | 1 | finished | 87 min | 567,488 | 2 |
| 1.8.1, heretic | relaxed | 3 | finished | 41 min | 276,818 | 1 |

**The review step of one brief,** RedHat build except in the last row. Loops here are replies found by the 40-line rule.

<!-- ledger: 61 -->
| Image | rule | what else differs | result | time, s | written | loops |
|---|---|---|---|---:|---:|---:|
| 1.8.1 | stock | older image | review written | 2,819 | 144,380 | 0 |
| 1.8.1 | stock | older image and template; first step of the full job in the table above | review written | 2,556 (model time) | about 200,000, partly estimated | 0 |
| 1.9.1 | stock | the fair pair | review written | 2,182 | 120,001 | 0 |
| 1.9.1 | relaxed, 0.5 | the fair pair | review written | 5,337 | 491,925 | 7 |
| 1.9.1 | relaxed, 0.3 | 0.3 instead of 0.5 | opened the reference first, no review | 514 | 38,570 | 0 |
| 1.9.1 | stock | template with only the newest reasoning | cut at 1 h, no review | 3,601 | 167,814 | 0; circling in 2 to 6 replies |
| 1.9.1 | stock | another request to be brief, another clock and power setting | review written | 1,242 | not logged | 0 |
| 1.9.1 | stock | the same, but asked for more step-by-step checking | review written | 2,384 | not logged | not checked |
| 1.8.1 | relaxed, 0.5 | heretic build, last brief of its three-brief session | review written | 348 (model time) | not counted separately | not checked |

Six stock sessions: five wrote their review, all in less time than the relaxed one of the pair, and one was cut. The two of 1,242 and 2,384 s ran at another clock and power setting, so their times do not belong in a comparison of settings. The circling in the cut session was found by a small language model that looked for repeated reasoning, not for repeated lines. The heretic review found 4 of the 19 reference points.

The full job on 1.9.1 with the relaxed rule also began with this review. That step took 842 s of model time, with tighter instructions, and its review found 1 of the 19 reference points.

**The fair pair in full:**

<!-- ledger: 62 -->
| Session on Sly 1.9.1 | stock | relaxed |
|---|---:|---:|
| Tokens per step, of at most 8 | 3.38 | 5.72 |
| Share of drafted tokens accepted | 34% | 67.5% |
| Prompt tokens read | 313,201 | 725,012 |
| Tool calls | 81 | 131 |
| Characters of reasoning | 291,269 | 1,424,431 |
| Tokens in replies with a loop | 0 | 239,521 |
| Mean power, W | 136.5 | 138.3 |
| Memory clock, median, MHz | 875 | 875 |
| Peak card memory, MiB | 32,285 | 32,296 |

## Appendix B: the nine loops of Figure 5

The three most repetitive replies of three relaxed sessions. "Starts" is an estimate, and it can be a few lines early.

<!-- ledger: 63 -->
| Session | starts at token | reply ends at token | how it ended | its most repeated line | times |
|---|---:|---:|---|---|---:|
| Sly 1.8.1, a | 5,169 | 64,000 | output limit | "openInEditor(path, env, tty)" | 50 |
| Sly 1.8.1, b | 1,155 | 64,000 | output limit | "Actually, I think the "## Probes" section is for …" | 535 |
| Sly 1.8.1, c | 35 | 64,000 | output limit | "Let me reconsider. Let me verify the max-lines-per-function by other means." | 1,012 |
| 1.9.1 review, a | 571 | 46,682 | tool call | "But the D2 code block references …" | 103 |
| 1.9.1 review, b | 3,247 | 64,000 | output limit | "Actually, let me reconsider. Let me check if …" | 1,464 |
| 1.9.1 review, c | 8,066 | 39,071 | tool call | "So the severity is MED …" | 93 |
| 1.9.1 full job, a | 12,792 | 21,487 | tool call | "Let me create the compare table." | 84 |
| 1.9.1 full job, b | 1,065 | 14,005 | tool call | "Let me create the compare table." | 139 |
| 1.9.1 full job, c | 1,527 | 64,000 | output limit | "Let me reconsider. The "fixed" count is …" | 595 |

The second loop of the full job started one reply after the first and with the same sentence. My report found this in 3 of 15 looped replies, counted with a stricter rule than the one here (at least 40,000 characters and one line 50 times): the line came over from the reply just before.

## Appendix C: the acceptance rule

`p` is the big model's own probability for the drafted token. With a drafter that is certain, the stock rule accepts with probability `p`. The relaxed rule accepts with `h`:

```text
h = min(1, p + sqrt(2 · delta · p · (1 − p)))      Sly 1.8.1
h = min(h, 1 − 0.5 · (1 − p))                      the cap added in Sly 1.9.x
delta falls linearly from 0.5 at 4,096 to 0 at 16,384 tokens of the reply (Sly 1.9.x)
```

At `delta` 0.5 the first line reaches 1 at `p` = 0.5. The chance that the token is turned down is 1 − h. For a drafter that is less than certain, every rule accepts more often than shown, in the same order.

<!-- ledger: 64 -->
| p | stock | 1.8.1 at 0.5 | 1.9.1 at 0.5 | 1.9.1 at 0.3 |
|---:|---:|---:|---:|---:|
| 0.05 | 0.95 | 0.73 | 0.73 | 0.78 |
| 0.2 | 0.80 | 0.40 | 0.40 | 0.49 |
| 0.5 | 0.50 | 0 | 0.25 | 0.25 |
| 0.6 | 0.40 | 0 | 0.20 | 0.20 |
| 0.9 | 0.10 | 0 | 0.05 | 0.05 |

**A value in between.** I tried 0.3 once. That session decoded at 84.2 tok/s and then opened the reference before it had written its own review, so it has no result. By the formula, on 1.9.1 the values 0.3 and 0.5 treat every token above about 29% probability the same, and repeated text lives there. I would not expect a middle value to be safer.

## Corrections

None yet.

## Disclosure

I bought the card myself and have no affiliation with AMD, the vLLM or Radiance projects, the maintainer of the Sly image or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports; I edit it and I own every claim in it. The reports and the rows named above are in the public repository; the server logs and transcripts behind them are not, and How I measured lists what depends on them.
