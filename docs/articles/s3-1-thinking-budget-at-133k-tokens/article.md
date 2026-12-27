<!-- article
id: S3.1
version: 1
updated: 2026-12-27
published: none
-->

# At 133K tokens, four times the thinking budget gave my 27B 0.3 points

**On long prompts, the setting I had tuned most made no measurable difference on one model and a small one on the other. The sampling recipe, tested on the second model only, and two more tries moved the score more.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

In July I measured how long a reasoning model should be allowed to think before it has to answer. On short questions, a cap of 1,024 tokens cost me no correct answer. I wanted that cap everywhere.

Then I gave the same model real work: read a TypeScript application, about 133K tokens in four of five tasks and 84K in the fifth, then write strict, tested code. Now a cap had to hurt, I thought. I had even written down that cut-off thinking was a likely cause of my untidy results.

So I gave Qwen3.6-27B four times the budget, and it used more of it. The score moved from 78.3 to 78.6 out of 100, and the average answer took about a minute longer.

The larger differences were elsewhere, and less exciting: in which of the vendor's sampling recipes I copied for a second model, the 35B, and in simply running a task again.

![Paired bars for two models in three weight files, at a thinking budget of 4,096 and of 16,384 tokens. Score: Qwen3.6-27B in Q4_K_M format 78.3 and 78.6; the same model in Q5_K_M 74.3 and 77.5; Qwen3.6-35B-A3B 73.3 and 77.5. Time to a complete answer in seconds: 156.9 and 216.7; 157.0 and 230.8; 60.9 and 96.2.](img/F1.svg)

> **Figure 1.** The same tasks with a small and a large thinking budget. The time grows in every row. Only the 35B's gain in score showed on all five tasks; from unrounded averages it is 4.3 points.

## The short version

- **The result:** on the 27B, a thinking budget of 16,384 tokens instead of 4,096 changed the score by 0.3 points and cost 60 seconds per answer.
- **The exception:** the 35B, a mixture-of-experts model, gained 4.3 points, a little on each of the five tasks.
- **Tuning on short prompts:** I would not carry it over. The cap that was free on short questions scored 11.6 points below a larger one at 64K tokens, which is just under what I trust as a difference, so take it as a warning and not as proof.
- **The sampling recipe:** the 35B scored 15 points lower with its vendor's settings for general tasks than with the ones for coding. That is a strong hint, and I did not test it on the 27B.
- **Two more tries:** the best of three scored 2.5 to 17.5 points above the average, picked with checks you also have. It takes three times as long.

All of this rests on five tasks, two Qwen3.6 models and one llama.cpp build from July. I run newer models today and have not repeated it on them.

## On short questions the cap was free, on long prompts I would not count on it

[My first test](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md) had 14 hard tasks with prompts of 50 to 100 tokens, each run once. With a cap of 1,024 tokens, and with every other cap I tried, the model solved all 11 tasks that a script can grade. A language model judged the other three. There only the smallest cap, 512 tokens, fell behind, and the others were too close to separate.

Without a cap, three of four configurations lost one task of the 14. The model thought until it reached the output limit and never answered. The fourth configuration was fine, but it was a different fine-tune and ran without the draft head, the part that speeds up writing. So I cannot say what made the difference.

I took 1,024 as the setting for short prompts and guessed 2,048 for long ones. Then I tested long ones:

![Two lines of the average score against a thinking budget of 1,024, 2,048 and 4,096 tokens. With about 64K tokens of context the score rises from 67.8 to 74.8 to 79.4. With about 128K tokens it goes from 68.1 to 74.0 and is 72.8 at the largest budget.](img/F2.svg)

> **Figure 2.** The first test with long prompts, on the 27B. The cap that was free on short questions is the lowest point on both lines.

At 64K tokens of context, the 1,024 cap scored 11.6 points below 4,096, and five of the six tasks moved that way. At 128K it was about six below 2,048, and beyond that the line is flat. (These scores come from an older grader, so compare them only with each other. That grader has [a story of its own](https://pd-craft.github.io/r9700/articles/same-answers-two-grades-broken-grader/).)

So does the tuning from short prompts carry over? I would not rely on it, and I no longer use the 1,024 cap for long prompts. But this is a warning sign, not a measurement. There were only two tries per task, and the tasks were different too, so part of the gap may come from the kind of work.

The flat part bothered me more. [In that test](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md) the model had used up its budget almost every time, and Qwen's own advice is to allow 32,768 tokens of output. Had I found the limit of the model, or was even 4,096 far too little?

## The next test can only see large differences

[The second long test](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md) has five tasks: a rate limiter, a cache with expiry, an async memoizer, an expression parser and a pricing change across several files. The prompt is my own application's code, then the rules, then the task. A script scores each answer from 0 to 100 with the TypeScript compiler, ESLint, the tests the model wrote and a hidden set of mine. One ESLint finding costs about three points, one compiler error about five.

Two models ran in 14 configurations, with three tries per task. That is 210 replies, and 209 of them count here. One was cut off before it finished, and so was one reply in the earlier long test. I left both out of every average, figure and test in this article.

Two things limit what the numbers can say:

- **It is a coarse instrument.** The same configuration on the same task swings by about 10 points from try to try, and the tasks differ even more. The report estimates that a difference below about 12 points usually disappears in this. A smaller one shows only when all five tasks move together.
- **One prompt is shorter.** The fifth task has about 84K tokens, so that long thinking would fit in the window behind it. Without that task the 27B's 0.3 points turn into −0.3, which is the same nothing.

## The 27B thought longer and mostly got the same score

With a budget of 4,096, the 27B was stopped in the middle of its thinking on every single answer. With 16,384 it always finished by itself. So the small cap really did cut something off. What was it worth?

| Model and thinking budget | Thinking stopped by the cap | Average thinking, tokens | Score | Complete answer, s |
|---|---:|---:|---:|---:|
| 27B Q4_K_M, 4,096 | 15 of 15 | 4,095 | 78.3 | 156.9 |
| 27B Q4_K_M, 16,384 | 0 of 15 | 6,834 | 78.6 | 216.7 |
| 35B, 4,096 | 14 of 15 | 4,063 | 73.3 | 60.9 |
| 35B, 16,384 | 1 of 15 | 8,541 | 77.5 | 96.2 |

For the 27B, nothing I can measure. In 10 of the 15 answers every part of the score came out exactly the same as with the small budget, although the model had thought longer each time. Of the other five, three went up and two went down.

A second weight format of the same model, Q5_K_M, gained 3.2 points for 74 more seconds, some of them from extra server starts. That does not pass the usual test, but it is close, so for this file the question stays more open.

This also ended [my own theory](https://github.com/pd-craft/r9700/blob/main/docs/research/models-sampling/2026-07-15-1000-qwen36-sampling-thinking-budget-variance.md) that cut-off thinking explains the type and style errors. With its thinking complete, the 27B made nearly as many as before.

### The 35B gained a little on every task

Qwen3.6-35B-A3B is a mixture-of-experts model: only about 3B of its 35B parameters work on each token, which is why it is so much faster. It gained 4.3 points for 35 more seconds. Why do I take that seriously, when 12 points is the usual limit? Because of the direction:

| Task | 27B Q4_K_M, change in points | 35B, change in points |
|---|---:|---:|
| Rate limiter | 0.0 | +2.1 |
| Cache with expiry | −2.2 | +4.4 |
| Async memoizer | 0.0 | +2.9 |
| Expression parser | +1.1 | +6.3 |
| Pricing change | +2.5 | +5.6 |

The usual test for paired results calls the 35B's gain clear. But my report makes 13 such comparisons, and one of them can look good by luck. After correcting for that, it is borderline. For a single try on the 35B I would take the larger budget, and I would not be shocked if a bigger test shrank the gain.

Why does one model gain and the other not? I do not know. Both were stopped by the small cap almost every time, so the cap alone does not explain it.

### Without a cap, 14 replies scored the same and one never ended

Without a cap, 14 of the 35B's 15 replies matched the ones at 16,384 in thinking length and in every part of the score. The last one thought for 31,093 tokens, until the window was full, and never wrote an answer. It is the reply I left out. With the cap, the same try scored 77.

One reply says little about how often this happens. But there was nothing to win either: whenever the model stopped by itself, it stopped well before 16,384.

## The recipe for general tasks scored fifteen points lower on the 35B

Qwen's page for the 35B lists [one set of sampling values for precise coding and another for general tasks](https://huggingface.co/Qwen/Qwen3.6-35B-A3B). It is easy to copy the wrong one. The general recipe raises the temperature from 0.6 to 1.0 and adds a presence penalty of 1.5, which pushes the model away from words it has already used.

I had used the coding recipe everywhere so far. On the 35B I ran the general one too, and three variations:

![Average score of five sampling settings on Qwen3.6-35B-A3B, with the average of each of three tries. Coding recipe at temperature 0.6: 77.5, tries from 73.5 to 81.5. Temperature 0.3: 70.0, tries from 61.8 to 78.5. Temperature 1.0: 68.4, tries from 65.9 to 71.2. General recipe, temperature 1.0 with presence penalty 1.5: 62.1, tries from 59.4 to 65.6. Unsloth's reasoning preset: 63.0, tries from 53.0 to 68.5.](img/F3.svg)

> **Figure 3.** Five sampling settings on the 35B, with one dot for each try. Of the gaps to the coding recipe, only the general recipe's passes the usual test. Unsloth's card lists its preset for use without thinking, and I ran it with thinking on.

The general recipe scored 62.1 against 77.5, and it was lower on all five tasks. It passes the usual test alone, but not after correcting for the 13 comparisons in my report, so call it a strong hint.

Is it the temperature or the penalty? I cannot separate them, because each step alone is too small for this test. So I take the coding recipe whole and do not mix.

The penalty also costs speed. At the same temperature, the 35B wrote 78 tokens per second with it and 116 without. [A separate probe](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-16-0927-mtp-sampler-tax.md) on this machine explains about half of that: switching any penalty on adds about 2 ms of processor work to every token. A faster processor would lose less.

### A lower temperature did not make the 35B steadier

Many people lower the temperature for code, to get the same good answer every time. At 0.3 the 35B's answers swung as much from try to try as at 0.6, about 11 points. The average was 70.0, lower than with the recipe, but not by enough to be sure.

My first analysis said that 0.3 was significantly worse. I had compared the 35B at 0.3 with the 27B at 0.6, so two things had changed and I blamed one. Compared with itself, the 35B does not support that claim, and I withdrew it.

## A larger weight format bought nothing I could see

A model file with more bits per weight is closer to the original, so I expected at least a small step up with each size. All rows here are the 27B with a budget of 4,096:

| Weight format | KV cache | Score | Complete answer, s | Writing speed, tok/s |
|---|---|---:|---:|---:|
| Q4_K_M | 16-bit | 78.3 | 156.9 | 46.1 |
| UD-Q4_K_XL | 16-bit | 69.8 | 156.7 | 45.4 |
| Q5_K_M | 16-bit | 74.3 | 157.0 | 43.1 |
| Q5_K_M | 8-bit | 76.5 | 189.3 | 35.4 |
| Q6_K | 8-bit | 80.9 | 212.6 | 32.6 |

None of these scores stands out from the noise. This is not proof that the formats are equal: if the largest one is five points better, my five tasks would not show it.

The price is easier to see. A Q6_K answer took 36% longer than a Q4_K_M one, but it also ran with the 8-bit KV cache. On Q5_K_M that cache alone added 21%. It saves memory, and I would check it on your own work first. In the earlier long test, the cache task fell from 78 to 47 with it, and in this test the same task went the other way.

## Half of the answers passed both sets of tests, and five of 209 were clean

The 27B Q4_K_M with the small budget passed all of my hidden tests in all 15 answers, and still scored 78. So where do the points go? This is the picture over all 209 answers:

| Part of the score | Average credit, of 100 | Answers with full credit |
|---|---:|---:|
| my hidden tests | 87 | 171 |
| the model's own tests | 85 | 105 |
| types (TypeScript compiler) | 47 | 53 |
| style (ESLint) | 35 | 12 |

(Three smaller parts are not in the table: the reuse of a given helper, the names of the tests, and a ban on an old test library.)

In 103 answers both sets of tests passed completely. In 96 of these, ESLint still found something. Of these four parts, types and style were the weakest in all 14 configurations. The 35B earned a little more credit for both with the larger budget, but they stayed its weakest parts.

Only five answers were clean, with full marks for types, style, both sets of tests and the helper where the task had one. All five solved the same task, the async memoizer.

What are these errors? In [the earlier long test](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md) the repeat offenders were unnamed numbers, functions over 20 lines, conditions that are always true, and array reads that ignore a possible `undefined`. The prompt names the line limit in every task and the unnamed numbers in most.

That points to a different fix. The compiler and ESLint say exactly what is wrong and where, so the errors could go back to the model for one repair turn. I have a script for that and have never run it.

## Two more tries raise the score, if a check can pick the best one

If answers swing by 10 points, you can also use that. Run the task three times and keep the best one:

![Eight dumbbells from the average score of one try to the best of three, picked with the hidden tests. 27B Q4_K_M with 4,096 thinking tokens 78.3 to 82.9; with 16,384 78.6 to 83.8. 27B Q6_K 80.9 to 86.8. 35B-A3B with 4,096 73.3 to 85.5; with 16,384 77.5 to 85.3; at temperature 0.3 70.0 to 81.2; with the general recipe 62.1 to 75.7; with Unsloth's preset 63.0 to 80.5.](img/F4.svg)

> **Figure 4.** The average try and the best of three, for eight of the 14 configurations. The pick uses my hidden tests, so this is the upper end of what you can get.

There is a catch in that figure. The best of three can never be worse than the average, so a gain is certain by construction. The question is whether you can find the best answer without tests that you will not have.

So I picked again, using only the compiler, ESLint and the tests the model had written itself:

| Setup | One try | Best of three, picked with hidden tests | Best of three, picked without them | Time for three, s |
|---|---:|---:|---:|---:|
| 27B Q4_K_M, budget 4,096 | 78.3 | 82.9 | 82.9 | 471 |
| 27B Q6_K, budget 4,096 | 80.9 | 86.8 | 86.8 | 638 |
| 35B, budget 4,096 | 73.3 | 85.5 | 85.4 | 183 |
| 35B, budget 16,384 | 77.5 | 85.3 | 81.8 | 289 |

The gain holds in three of these rows and about halves in the fourth. Over all 14 configurations it was between 2.5 and 17.5 points. The pick is not perfect: in 68 answers the code passed all my tests and failed some of the model's own.

Look at the third row. Three tries of the 35B with the small budget took 183 seconds, and one answer of the 27B with the same budget takes 157. For nearly the same wait you get 85 points and not 78. The larger budget made the first try better, but not the best of three.

The weak side of the 35B is its worst case. Its lowest answers scored 11 and 19, at the small and the large budget, and the lowest of the 27B Q4_K_M scored 57 and 53. That is a hint and no guarantee: another file of the same 27B, UD-Q4_K_XL, went down to 31.

> Side note: give each try its own seed. If your client sends a fixed one, three tries can be three copies.

## What to run

```mermaid
flowchart TD
  A["Long coding prompt"] --> B{"Can a check pick?"}
  B -->|no| C["27B, one try"]
  B -->|yes| D["35B, three tries"]
  D --> E["Compiler, ESLint, own tests"]
```

> **Figure 5.** The choice between the two models depends on whether something can reject a bad answer.

| Your case | Model | Thinking budget | Why |
|---|---|---:|---|
| Long prompt, the answer is used without a check | 27B Q4_K_M | 4,096 | its lowest answer was far above the 35B's, and more thinking changed nothing |
| Long prompt, three tries and a check that picks | 35B | 4,096 | best of three 85.4, against 81.8 with the large budget, in less time |
| Long prompt, one fast try that you read yourself | 35B | 16,384 | first try 4.3 points better than with 4,096 |
| Short questions | 27B Q4_K_M | 1,024 | enough in the short test, one run per task |

The second row rests on a comparison that I made afterwards, so try it on your own tasks first. I did not measure retrying until something passes. With the full set of checks it would rarely stop, because almost no answer was clean.

This is the server for the second row. For the third, change the budget to 16,384:

```bash
llama-server -m Qwen3.6-35B-A3B-UD-Q4_K_M.gguf -c 163840 -np 1 -ngl 99 -fa on \
  -ub 2048 -b 4096 -ctk f16 -ctv f16 --spec-type draft-mtp \
  --reasoning-budget 4096 --host 127.0.0.1 --port 8081
```

The sampling values go into each request. Send `min_p` even though it is zero, because llama.cpp uses 0.05 when you leave it out. The output limit is the thinking budget plus 8,192 tokens for the answer:

```json
{
  "temperature": 0.6, "top_p": 0.95, "top_k": 20,
  "min_p": 0, "presence_penalty": 0, "max_tokens": 12288
}
```

Watch the machine's own memory as well. All 14 configurations used 1.5 to 2.8 GiB of it, even those with free space on the card, and I have not found the cause. On a machine without swap, like mine, my report counts that as a freeze risk. [My method page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/) shows how to read it.

## What I did not measure

- **Newer models.** Everything here is Qwen3.6-27B and Qwen3.6-35B-A3B. Do not carry the budgets over to Qwen3.8 or other families without a test.
- **Less than the small budget on these five tasks.** In the earlier long test, a cap of 2,048 was 4.6 points behind it at 64K tokens and about one point ahead at 128K. Both gaps are too small for that test, so I cannot say whether 2,048 is enough.
- **Sampling on the 27B.** All five sampling settings ran on the 35B only.
- **Qwen's 32,768 tokens.** That output length does not fit behind a prompt of 133K tokens in a window of 163,840.
- **A working session.** Each answer is one prompt and one reply. An agent that reads errors and tries again may behave differently.
- **The distance to cloud models.** I have their scores for these tasks, but with short prompts. That is another question, so I do not compare them.

## So, to sum up

1. A thinking cap belongs to the work it was tuned on. I had tuned mine on short questions, and the first long test was enough to make me drop it, even if it was not proof.
2. I looked for the problem in the thinking. On the 27B, more of it hardly changed the types and the style: the code worked, but it was not clean, with either budget.
3. The repair turn comes next. It is the only idea I have that goes straight at types and style. After that, the same tasks have to run on the models I use now.

## How I measured

This article reports no new run. It is written from my July reports and their result rows, and the numbers marked as derived below are calculated from those rows.

| Item | Second long test (most of this article) |
|---|---|
| Date | 2026-07-14 to 2026-07-15 |
| GPU | AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`), 32 GB, 32,624 MiB reported |
| Host | Ryzen 5 3600, 31 GB RAM, no swap, Ubuntu 24.04, kernel 6.17 |
| Engine | llama.cpp Vulkan b9950 (`961e4b26a`), `-ub 2048 -b 4096 -fa on`, one request at a time |
| Window | 163,840 tokens, prompt cache on |
| Draft head | on in every configuration (`--spec-type draft-mtp`) |
| 27B | `Qwen3.6-27B-MTP-Q4_K_M.gguf`; `unsloth/Qwen3.6-27B` in UD-Q4_K_XL, Q5_K_M and Q6_K. My reports name Unsloth as the source of the first file too |
| 35B | `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` |
| KV cache | 16-bit; 8-bit for Q6_K and for one of the three Q5_K_M configurations |
| Sampling | temperature 0.6, top_p 0.95, top_k 20, min_p 0, presence_penalty 0, except in Figure 3 |
| Prompt | 132,715 to 132,796 tokens in four tasks, 84,425 in `pricing-deferred` (both derived from the token totals) |
| Repeats | 5 tasks × 3 tries, 15 answers per configuration, 14 for the 35B without a cap |

**The two replies I left out.** Both hit a length limit, and the run summaries count no other reply that did.

- *Second long test, 35B without a cap, rate limiter, second try.* Prompt and thinking together are exactly the window of 163,840 tokens, so there was no room for an answer. My grader still gave it 45 points, and the report's average of 75.4 includes them. Without it, the average is 77.1 over 14 answers. The other 14 are the same as at 16,384, so there is nothing left to compare, and I dropped the paired test for this pair.
- *First long test, 27B at 128K with a budget of 2,048, expression parser.* The answer ran to its limit of 8,192 tokens. The files do not name the try. I took the one whose own tests all failed, because the report says that the cut hit the tests. Without it, the point in Figure 2 is 74.0 over 11 answers, where the report and my article about the grader have 73.4 over 12.

Where a try is missing, I average each task first and then the tasks, so that the loss of a hard task does not lift the score. For complete configurations this is the same as the plain average.

One more answer looks cut, and I kept it. With the Unsloth preset, one try at the cache task breaks off in the middle of a function. The run summary counts no reply at a length limit there, so by the same rule it counts as a bad answer. The language model that judged the answers noted it as truncated, and it noted two more answers with this preset, in the rate limiter and the async memoizer, whose files do not parse. The preset's average is 63.0 with the broken cache answer and 64.8 without it.

**The prompt sizes.** My report says that every answer was written behind about 132.9K tokens. That is wrong for one task: the task file sets a shorter prompt for `pricing-deferred`, and the run script applies it. The file's note says 84,411 tokens, the token totals give 84,425. Every configuration got the same prompt for the same task, so the comparisons stand. Without that task the 27B's change is −0.3 points and the 35B's is +3.9, and the 35B's still passes the paired test by itself. The gap of the general recipe grows to 16.5 points, but with four tasks it no longer passes. The 64K and 128K of the first long test are nominal.

**The score.** Types lose a third per compiler error and style loses a fifth per ESLint finding, down to zero. The two test parts are the share of tests passed. They count one and a half times as much as types, style or the reuse of an existing helper. Test names and the ban on an old test library count half. The first long test used an earlier version of the grader that marked types and style as clean or not clean, had six tasks with two tries, and was graded twice: the first grade was void, and Figure 2 uses the second. The short test had its own graders.

**The times.** "Complete answer" is the average time from sending the request to the last token, thinking included. Each server start reads the long prompt once and then keeps it, so most requests skip most of the reading. In the first long test the reading alone took about 300 seconds on the 27B at 128K. By my calculation, such first requests make up about 30 seconds of the 27B's average and about 10 of the 35B's. That share is the same at both budgets, so the 60 and 35 seconds of difference do not contain it. The Q5_K_M file with the large budget was started more often, and about 22 of its 74 extra seconds come from that.

**The power.** The card drew 196 to 210 W on average in the runs of Figure 1, against 294 to 299 W in the short test. It may have been power-limited, but I did not record a limit, so read the seconds as belonging to that state.

**The statistics.** Two configurations are compared task by task with a paired t-test over five tasks, where |t| has to exceed 2.776. The results:

<!-- ledger: 79 -->
| Comparison | Difference, points | t | p, derived | p times 13 |
|---|---:|---:|---:|---:|
| 27B Q4_K_M, 16,384 against 4,096 | +0.3 | 0.37 | 0.73 | 1 |
| 27B Q5_K_M (16-bit), 16,384 against 4,096 | +3.2 | 2.54 | 0.064 | 0.83 |
| 35B, 16,384 against 4,096 | +4.3 | 5.45 | 0.0055 | 0.07 |
| 35B, temperature 0.3 against 0.6 | −7.5 | −2.60 | 0.060 | 0.78 |
| 35B, temperature 1.0 against 0.6 | −9.1 | −1.11 | 0.33 | 1 |
| 35B, penalty 1.5 added at temperature 1.0 | −6.3 | −0.54 | 0.62 | 1 |
| 35B, general recipe against coding recipe | −15.4 | −3.41 | 0.027 | 0.35 |
| 35B, Unsloth preset against coding recipe | −14.5 | −1.84 | 0.14 | 1 |
| 27B, UD-Q4_K_XL against Q4_K_M | −8.5 | −1.98 | 0.12 | 1 |
| 27B, Q6_K against Q4_K_M | +2.6 | 0.94 | 0.40 | 1 |

The last column multiplies p by 13 and stops at 1. That is the number of comparisons in the report's own table, which sets every configuration against the 27B Q4_K_M; the ten here are the ones this article uses. The swing from try to try is the average standard deviation of the tries on one task, 9.7 points over all configurations.

The 11.6 points in the first long test pass such a test by themselves (t = 3.34 over six tasks, where 2.571 is needed). I ran that test for this article, after I had seen the result, so I still call the gap a warning.

**Derived numbers.** I calculated these from the result rows or from the report's tables:

- all differences in points and seconds, the 36% (212.6 against 156.9 s) and the 21% (189.3 against 157.0 s);
- the 4.3 points of the 35B come from unrounded averages (73.25 and 77.51), so the rounded values in Figure 1 seem to give 4.2;
- the thinking stopped by the cap: a length of 4,093 to 4,095, or 16,383;
- the 10 of 15 and 14 of 15 matching answers: equal in every part of the score, and for the 14 also in thinking length. I did not compare the texts, because the raw answers are not in the repository;
- the points per error, from the weights of the grader: 2.9 to 3.3 for an ESLint finding, 4.8 to 5.6 for a compiler error;
- the half of the penalty's cost: 78 and 116 tokens per second are 4.2 ms apart per token, and the probe found about 2;
- the best of three without hidden tests, by the script under Reproduce, and the time for three tries, which is three times the average;
- the averages of the parts over 209 answers and the counts of answers;
- the three averages without a single answer: 77.1, 74.0 and 64.8.

**Known only from reports.** The result rows in the repository hold the scores, not the times or thinking lengths of single answers. Average times are in the campaign's `summary.json`, thinking lengths in the report's appendix. The claim that most requests skip the reading is how the script is built; the public files do not show it request by request. The capture script gives each try its own seed, today 42, 43 and 44; the July rows do not store them.

## Sources

- [`2026-07-14-0000-hardest-tasks-27b-vs-35b.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md): the second long test; budgets, sampling, formats, retries, memory, and the withdrawn claim about temperature 0.3.
- [Its result rows](https://github.com/pd-craft/r9700/tree/main/campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/results): `scores_typescript.jsonl`, `summary.json`, `summary_by_task.json` (token totals and length limits), `summary.md`, `vram.jsonl`. [Its inputs](https://github.com/pd-craft/r9700/tree/main/campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/inputs): `tasks.jsonl` with the prompt size of the fifth task, `calibration-reps.jsonl` with the cloud answers.
- [`2026-07-13-1657-27b-quality-at-depth-detailed.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md): the first long test; Figure 2, the 8-bit KV cache on one task (§3.3), the typical type and style errors (§4), the 300 s (§5). Rows: [`scores_typescript_regraded.jsonl`](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-07-13-1657-27b-quality-at-depth/results/scores_typescript_regraded.jsonl).
- [`2026-07-13-1138-27b-quality-tuning.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md): the short test, and what happened there without a cap.
- [`2026-07-15-1000-qwen36-sampling-thinking-budget-variance.md`](https://github.com/pd-craft/r9700/blob/main/docs/research/models-sampling/2026-07-15-1000-qwen36-sampling-thinking-budget-variance.md): the vendor's recipes, the 32,768 tokens, the label of the Unsloth preset, the `min_p` default, and the theory that failed.
- [`2026-07-16-0927-mtp-sampler-tax.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/2026-07-16-0927-mtp-sampler-tax.md): what a penalty costs per token.
- [`2026-07-13-1657-27b-quality-at-depth-recommendation.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-recommendation.md): the launch and request values this article starts from.
- Vendor pages: [Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B), [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B), [Unsloth's 35B files](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF). I use their values as the vendor's advice; I read them in July, through the research note above.
- Tools: [`score_typescript.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/score_typescript.py) (grader), [`run_capture.sh`](https://github.com/pd-craft/r9700/blob/main/bench/quality/run_capture.sh) and [`capture.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/capture.py) (runs), [`serve_llamacpp.sh`](https://github.com/pd-craft/r9700/blob/main/stack/serve/llamacpp/serve_llamacpp.sh) (server start), [`aggregate.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/aggregate.py) (averages and paired tests), [`run_repair.sh`](https://github.com/pd-craft/r9700/blob/main/bench/quality/run_repair.sh) (the repair turn, not run).

## Reproduce

The repository is [pd-craft/r9700](https://github.com/pd-craft/r9700). A full run needs the card and the model files:

```bash
D=campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b
JUDGE_ENGINE=none SUMMARY=0 bash bench/quality/run_capture.sh $D
```

The averages and the figures can be checked without a GPU. The scores print on a scale of 0 to 1, and the first command still counts the cut reply:

```bash
python3 bench/core/rowstat.py $D/results/scores_typescript.jsonl --field score --group config
python3 bench/core/figures.py check --spec docs/articles/s3-1-thinking-budget-at-133k-tokens/figures.json
```

The average, and the best of three picked with and without the hidden tests. The cut reply is left out:

```python
import json, collections, statistics as st
D = "campaigns/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b"
CUT = ("a3b-d128-f16-rbmax", "rate-limiter", 1)   # thought until the window was full, no answer
tries = collections.defaultdict(lambda: collections.defaultdict(list))
for line in open(f"{D}/results/scores_typescript.jsonl"):
    r = json.loads(line)
    if (r["config"], r["task_id"], r["rep"]) != CUT:
        tries[r["config"]][r["task_id"]].append(r)

def visible(r):                       # compiler, ESLint, the model's own tests, with the grader's weights
    o = r["objectives"]
    return o["types"] + o["lint"] + 1.5 * o["tests"]

for config, tasks in tries.items():   # on a tie the earlier try wins
    mean = st.mean(st.mean(r["score"] for r in t) for t in tasks.values())
    full = st.mean(max(r["score"] for r in t) for t in tasks.values())
    seen = st.mean(max(sorted(t, key=lambda r: r["rep"]), key=visible)["score"] for t in tasks.values())
    print(f"{config:40s} {100 * mean:5.1f} {100 * full:5.1f} {100 * seen:5.1f}")
```

## Appendix A: all 14 configurations

15 answers per row, 14 in the row without a cap. "Thinking" is the average number of thinking tokens. "Swing" is the average standard deviation of the tries on one task. "Clean" counts answers that are perfect in types, style, both sets of tests and the reuse of a given helper. For the row without a cap, the repository has the time and the speed only with the cut reply in them, so they are missing here.

<!-- ledger: 80 -->
| Configuration | Row label | Budget | Score | Lowest | Swing | Clean | Thinking | Answer, s | tok/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 27B Q4_K_M | `un-d128-f16-rb4096` | 4,096 | 78.3 | 57 | 4.9 | 0 | 4,095 | 156.9 | 46.1 |
| 27B Q4_K_M | `un-d128-f16-rb16384` | 16,384 | 78.6 | 53 | 5.2 | 0 | 6,834 | 216.7 | 45.7 |
| 27B UD-Q4_K_XL | `xl-d128-f16-rb4096` | 4,096 | 69.8 | 31 | 7.6 | 0 | 3,990 | 156.7 | 45.4 |
| 27B Q5_K_M | `q5-d128-f16-rb4096` | 4,096 | 74.3 | 55 | 7.4 | 0 | 3,433 | 157.0 | 43.1 |
| 27B Q5_K_M | `q5-d128-f16-rb16384` | 16,384 | 77.5 | 63 | 4.8 | 0 | 5,691 | 230.8 | 43.1 |
| 27B Q5_K_M, 8-bit KV | `q5-d128-q8-rb4096` | 4,096 | 76.5 | 59 | 7.6 | 0 | 3,492 | 189.3 | 35.4 |
| 27B Q6_K, 8-bit KV | `q6-d128-q8-rb4096` | 4,096 | 80.9 | 55 | 6.5 | 1 | 3,666 | 212.6 | 32.6 |
| 35B | `a3b-d128-f16-rb4096` | 4,096 | 73.3 | 11 | 15.7 | 1 | 4,063 | 60.9 | 120.1 |
| 35B | `a3b-d128-f16-rb16384` | 16,384 | 77.5 | 19 | 11.1 | 1 | 8,541 | 96.2 | 120.1 |
| 35B | `a3b-d128-f16-rbmax` | none | 77.1 | 19 | 11.6 | 1 | 7,981 | not known | not known |
| 35B, temperature 0.3 | `a3b-d128-f16-rb16384-t03` | 16,384 | 70.0 | 34 | 11.2 | 0 | 8,121 | 92.6 | 120.2 |
| 35B, temperature 1.0 | `a3b-d128-f16-rb16384-t10` | 16,384 | 68.4 | 18 | 12.1 | 1 | 9,120 | 103.7 | 115.7 |
| 35B, general recipe | `a3b-d128-f16-rb16384-qwen-gen` | 16,384 | 62.1 | 32 | 13.5 | 0 | 7,974 | 133.8 | 78.1 |
| 35B, Unsloth preset | `a3b-d128-f16-rb16384-unsloth-reason` | 16,384 | 63.0 | 36 | 16.3 | 0 | 9,226 | 161.0 | 72.6 |

The Unsloth preset is temperature 1.0, top_p 1.0, top_k 40, min_p 0 and presence_penalty 2.0. Unsloth's card names it "Instruct (or non-thinking) mode for reasoning tasks" and gives Qwen as the source, but Qwen's own card does not list it.

## Appendix B: retries and the parts of the score

Best of three by the full score and by the visible checks alone; then the average credit for each part. In the row without a cap, one task has only two tries.

<!-- ledger: 81 -->
| Row label | One try | Best of three | Best, visible checks | Style | Types | Own tests | Hidden tests |
|---|---:|---:|---:|---:|---:|---:|---:|
| `un-d128-f16-rb4096` | 78.3 | 82.9 | 82.9 | 29 | 51 | 96 | 100 |
| `un-d128-f16-rb16384` | 78.6 | 83.8 | 81.1 | 32 | 53 | 93 | 95 |
| `xl-d128-f16-rb4096` | 69.8 | 77.1 | 73.7 | 27 | 36 | 89 | 81 |
| `q5-d128-f16-rb4096` | 74.3 | 81.9 | 81.9 | 27 | 49 | 94 | 97 |
| `q5-d128-f16-rb16384` | 77.5 | 82.4 | 82.4 | 35 | 51 | 95 | 97 |
| `q5-d128-q8-rb4096` | 76.5 | 84.4 | 84.0 | 29 | 40 | 96 | 99 |
| `q6-d128-q8-rb4096` | 80.9 | 86.8 | 86.8 | 39 | 58 | 93 | 100 |
| `a3b-d128-f16-rb4096` | 73.3 | 85.5 | 85.4 | 36 | 58 | 84 | 87 |
| `a3b-d128-f16-rb16384` | 77.5 | 85.3 | 81.8 | 44 | 62 | 85 | 87 |
| `a3b-d128-f16-rbmax` | 77.1 | 85.3 | 81.8 | 47 | 62 | 84 | 86 |
| `a3b-d128-f16-rb16384-t03` | 70.0 | 81.2 | 81.1 | 44 | 38 | 74 | 77 |
| `a3b-d128-f16-rb16384-t10` | 68.4 | 78.7 | 78.1 | 43 | 56 | 69 | 71 |
| `a3b-d128-f16-rb16384-qwen-gen` | 62.1 | 75.7 | 72.8 | 32 | 20 | 71 | 67 |
| `a3b-d128-f16-rb16384-unsloth-reason` | 63.0 | 80.5 | 80.5 | 31 | 20 | 65 | 80 |

## Glossary

- **Thinking budget** is the most tokens a reasoning model may spend before it has to answer. In llama.cpp it is `--reasoning-budget`; −1 means no limit.
- **Mixture of experts** is a model that uses only a part of its parameters for each token.
- **KV cache** is the stored state of the tokens read so far. In 8 bits it takes about half the memory of 16 bits.
- **Draft head** is a small extra part of the model that proposes the next tokens, so that the model only has to check them.
- **Q4_K_M, UD-Q4_K_XL, Q5_K_M, Q6_K** are weight formats of llama.cpp with roughly 4 to 6 bits per weight. UD is Unsloth's variant with mixed precision.
- **Presence penalty** lowers the chance of every token that has already appeared.
- **Paired test** compares two settings task by task, so that hard and easy tasks do not blur the difference.

## Corrections

None yet.

## Disclosure

I bought the card myself and have no affiliation with AMD, Qwen, Unsloth, the llama.cpp project or any other model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports and calculated the numbers listed as derived; I edit it and I own every claim in it. The reports and the scores of all 210 replies are in the public repository. The raw answers are not, and the times and thinking lengths are there only as listed under How I measured.
