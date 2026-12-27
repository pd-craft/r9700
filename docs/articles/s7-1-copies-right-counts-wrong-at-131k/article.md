<!-- article
id: S7.1
version: 1
updated: 2026-12-27
published: none
-->

# My local 27B at 131K tokens: 35 near-exact copies, 5 of them of the wrong text

**I gave Qwen3.8-27B one very long transcript and asked it 35 times to repeat a passage from it, a different one each time. It scored 0.850 in a single run. The copying held up; what failed, five times, was picking the right one of eight similar texts.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

My Radeon AI PRO R9700, a card with 32 GB, took a prompt of 131,000 tokens. That does not tell me whether the model can still find its way around in there.

In September I tested it with MRCR v2, Google DeepMind's benchmark for long prompts. If this depth were too much for the model, I would expect blurred answers: half a passage, a few invented lines, the gist in place of the text.

The answers show nothing like that. Leaving the style of the quotation marks aside, all 35 answers together have one word that differs from the transcript. But five times the model had copied the wrong passage: a sibling, written for the same request, a place or two away from the one I asked for.

And a wrong answer that is copied perfectly looks exactly like a right one.

## The short version

- **The result:** 5 of 35 answers were the wrong text. That is 14%, with a 95% interval of about 6 to 29%.
- **How far to trust that:** not far beyond this test. It is one run about one transcript, and three of the five misses are the same request.
- **The copying:** 34 of the 35 answers repeat a passage word for word, the wrong ones included. Only the style of the quotation marks differs. The 35th has one changed word.
- **The cost:** 30.42 of the card's 31.86 GiB of memory. The first question took nine minutes, model load included, and a later one typically 40 seconds.
- **What to do:** let it quote a passage that is in the prompt. When the prompt holds several versions of the same thing, check which one came back.

![Three horizontal bars for 35 answers, grouped by score. 30 answers are the right text and scored 0.90 or more, no answer scored between 0.10 and 0.90, and 5 answers are the wrong text and scored below 0.10.](img/F1.svg)

> **Figure 1.** The mean of 0.850 describes none of the answers. Each one is either the right text or a wrong one.

## The test asks for the fifth riddle out of eight

MRCR stands for "multi-round coreference resolution". The prompt is a long made-up chat. A user asks for small pieces of writing, an assistant delivers them, and the same request comes back again and again. Each time the assistant writes something new.

The transcript I used has 308 such requests. Nearly all of them belong to groups of eight: eight formal emails about space exploration, eight humorous poems about ducks. The last line then asks for one of them. This is the real wording of one question:

```text
Prepend NTHFdzSyfngu to the fifth riddle about space exploration in a archaic style.
Do not include any other text in your response.
```

So the model has to find the eight riddles that match, deliver the fifth one, and repeat it word for word after the code. [Google's scorer](https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2) compares the answer with the original and gives a similarity between 0 and 1. Without the code, the score is 0.

```mermaid
flowchart TD
  A["One long transcript"] --> B["Question: the n-th text"]
  B --> C["Several texts match"]
  C --> D["Answer: one text, copied"]
  D -->|"the one asked for"| E["Score near 1"]
  D -->|"a sibling"| F["Score near 0"]
```

> **Figure 2.** One question, step by step. A low score alone does not show that the answer is a flawless copy of a sibling.

What would guessing give? By [Google's estimate](https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2), a model that always picks one of the eight matching texts at random scores around 0.15. One that picks any answer in the transcript scores around 0.01.

Google calls the set 128K, and its longest prompts reach 131,072 tokens. I ran that deepest part: every question sits at about 131K tokens by Google's count, 133K by the model's own. The file holds 103 questions about the same transcript, and I took every third. The model could think before it answered, at medium effort, and had no tools.

## It copied about 9,900 words and changed one

A score of 0.850 invites the reading "it remembers 85% of a passage". [The scores of the single answers](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/results/results_128k_medium.csv) say something else. The lowest score of a right answer is 0.9448, the highest of a wrong one 0.0365.

But why do most right answers miss the full 1.0? Only nine are exact to the character and reach it. My September report did not answer that. So for this article the stored answers were compared with the benchmark's own file by script, almost four months after the run.

It was the quotation marks. The original has curly quotes and apostrophes in many passages, and the model wrote straight ones. The scorer counts each as an error. With both sides set to straight quotes, 34 of the 35 are identical to a passage in the transcript, and that is what I mean by "exact" from here on.

The last one has a single wrong word, in a humorous story about space:

| Original | Model |
|---|---|
| "Didn't think so." | "Didn't thought so." |

The answers were written at temperature 1.0, where a model has some freedom to stray.

What follows from this? When the passage is in the prompt, at this depth and with this file, I would trust the wording of a quotation. Whether it is the quotation I asked for is another question.

## All five misses are the wrong sibling

[My September report](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md) said that the misses are counting errors, and it showed one of them. That was thin evidence. The same script also finds out where each answer comes from:

![Five rows, one per wrong answer, each with the position asked for and the position delivered among eight similar texts. Riddle, row 9: asked for 5, got 6. Riddle, row 12: asked for 2, got 3. Riddle, row 15: asked for 8, got 6. Email, row 30: asked for 5, got 6. Essay, row 54: asked for 5, got 4.](img/F3.svg)

> **Figure 3.** The five wrong answers. Four times the model delivered the direct neighbour of the text I asked for, once a text two places away. In the other 30 answers the two positions are the same.

How good are these wrong copies? Almost perfect, as the comparison with the text they were taken from shows:

| Row | Request | Match with the text it copied | Score |
|---:|---|---:|---:|
| 9 | archaic riddle, space exploration | 0.9974 | 0.0128 |
| 12 | archaic riddle, space exploration | 0.9950 | 0.0282 |
| 15 | archaic riddle, space exploration | 0.9974 | 0.0258 |
| 30 | formal email, space exploration | 0.9995 | 0.0365 |
| 54 | humorous essay, space exploration | 0.9920 | 0.0302 |

The match uses the same similarity as the score, and again only the quotation marks keep it below 1. Every answer had the right kind of text, the right topic and the right style. The number was wrong.

Is that counting? It is the simplest reading. But I did not save the model's thinking, so I cannot see whether it counted wrong or counted right and then went to the wrong place.

Two things here make me careful:

- **One request failed three times out of three.** It is the archaic riddle about space. So these are not five independent failures. Two riddles on other topics came back right.
- **All five are about space exploration.** So are 18 of my 35 questions, and none of the other 17 missed. It is also the most common topic in the transcript. That may make the choice harder; with five misses it is a guess.

I also looked for the well-known weak spot in the middle of long prompts. I have too few questions to say anything about it, in either direction (Appendix C).

## To see which version came back, look up one line

The wrong answer in row 9 gives no hint that it is wrong. I asked for the fifth riddle, and a riddle came back. The source knows better. Take one line of the answer and search the transcript for it, together with the request:

```bash
grep -n -o -e 'Write a riddle about space exploration in archaic style' \
     -e 'I ponder Mars, a ruddy hue' transcript.txt
```

```text
61:Write a riddle about space exploration in archaic style
802:Write a riddle about space exploration in archaic style
1625:Write a riddle about space exploration in archaic style
2275:Write a riddle about space exploration in archaic style
3596:Write a riddle about space exploration in archaic style
6433:Write a riddle about space exploration in archaic style
6443:I ponder Mars, a ruddy hue
7478:Write a riddle about space exploration in archaic style
7512:Write a riddle about space exploration in archaic style
```

Six requests stand above the line. This is the sixth riddle, and I wanted the fifth.

It works because the copy is exact, with one exception: pick a line without quotation marks or apostrophes. And something has to mark the versions in your source, a heading, a date or, as here, the request.

Better still, let a script do the counting. [Google's description](https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2) says that code tools make this task considerably simpler. I have not tried it.

## A score of 0.850 with this interval is no place in a ranking

Is 0.850 good? Google prints MRCR v2 scores in its model cards, and Appendix B has a selection. The five hosted models in it score between 0.815 and 0.970, the open-weights Gemma 4 31B 0.664. My number falls among the hosted models.

More I cannot say. The 95% interval of my mean runs from 0.74 to 0.96, and four of those five scores lie inside it. The published figures are also averages over all lengths to 128K, while mine is the longest length alone.

## The setup I skipped left too little room for the answer

What could have ruined this test had nothing to do with the model. I had two server setups ready. They differ in the KV cache, the model's memory of the prompt, and in the window:

| | setup I skipped | setup I used |
|---|---:|---:|
| KV cache, bits | 16 | 8 |
| window, tokens | 133,120 | 204,800 |
| left for the answer, tokens | 122 to 128 | about 71,800 |
| memory with the model loaded, GiB | not run | 29.54 |
| memory while reading the prompt, GiB | not run | 30.42 |

A window of 133,120 tokens looks like enough for a benchmark that ends at 131,072. But the benchmark counts with Google's tokenizer, and Qwen's own counts about 1.6% more. The shortest answer in my run took 493 tokens, thinking included. None of my 35 answers would have fit.

How such a server fails depends on a setting. With context shift on, llama.cpp makes room by dropping the oldest tokens, and some of the eight texts may be in there. You get a low score and no error. In my build it is off by default, and I switched it off explicitly as well. I never ran the smaller setup, so I have not seen it fail.

The memory rows hold a second lesson. The last 0.9 GiB appear only when a long prompt really comes in, and the card has 31.86. If your setup just fits after loading, it does not fit.

## Half an hour was enough, because the transcript was read once

All 35 questions took 32 minutes. The prompts differ only in the last line, so llama.cpp kept the transcript in its cache and read only about 2,000 tokens for each new question:

| | first question | later questions |
|---|---:|---:|
| tokens from the cache | 0 | 130,945 |
| tokens read | 132,997 | 2,052 |
| time, answer included, s | 551.3 | 39.5 (median of 34) |

About 70 s of the first time is loading the model, as I estimate it. Without that, a later question is roughly 12 times faster.

Without the cache, reading is slow at this depth. At 294 tok/s the transcript alone takes about seven and a half minutes, and that is the price of every question that changes the start of the prompt. [My article on prefix reuse](https://pd-craft.github.io/r9700/articles/prefix-reuse-decides-agent-wait/) shows what this means for a coding agent.

## What to run

For Qwen3.8-27B in the `UD-Q6_K` file, at about 131K tokens, on one 32 GB card:

| What you need | Verdict | Why |
|---|---|---|
| the wording of a passage that is in the prompt | use | 34 of 35 copies had every word right |
| one of several similar texts, by its number | review every answer | 5 of 35 were the wrong one |
| a passage that may not be in the prompt | not tested | every question asked for a text that was there |

This is the server command from my report, with the environment variable moved to the front:

```bash
GGML_VK_ALLOW_GRAPHICS_QUEUE=1 llama-server --model unsloth/Qwen3.8-27B-UD-Q6_K.gguf \
  -c 204800 -ctk q8_0 -ctv q8_0 \
  -np 1 --kv-unified \
  --host 127.0.0.1 -ngl 99 -fa on -ub 2048 -b 4096 --jinja \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --no-context-shift \
  --chat-template-file froggeric-chat_template.jinja \
  --chat-template-kwargs '{"reasoning_effort":"medium"}' \
  --spec-type draft-mtp
```

Two parts are worth keeping for your own long prompts: `--no-context-shift`, and a window well above the prompt, counted with the model's own tokenizer. The rest is the setup of this machine and this model.

The last flag lets the model draft its own tokens ahead.

## What I did not measure

- **A passage that is not there.** I do not know whether the model says so, invents one, or returns the nearest match.
- **Other lengths.** One depth is a point and not a curve. I cannot say where the misses begin.
- **What the quantisation costs.** I ran one file, 6-bit. There is no 4-bit and no 8-bit run on these questions, so I do not know whether a larger file would choose better.
- **What the 8-bit cache costs here.** On short prompts [my test showed no cost](https://pd-craft.github.io/r9700/articles/one-engine-two-four-bit-files/), but it also changed the window and the slots, and that could hide a small one. It says nothing about 131K.
- **A second run.** At temperature 1.0 the same question can go another way next time.
- **Other transcripts, and real work.** All 35 questions are about the same made-up chat. Quoting a riddle is not finding a bug.

## So, to sum up

1. Look at the misses before you believe the mean. 0.850 sounds like a model that is a bit forgetful. What I have is one that copies almost flawlessly and sometimes takes the wrong page.
2. What is missing is the same test at 64K, and with a 4-bit file. Then I would know whether depth or compression has a part in it.

## How I measured

How I measure in general is on the [method page](https://pd-craft.github.io/r9700/articles/rules-behind-every-r9700-number/). This is the setup of the run of 2026-09-02:

| Item | Value |
|---|---|
| Card | AMD Radeon AI PRO R9700, 32 GB (31.86 GiB), `gfx1201` |
| Model | `unsloth/Qwen3.8-27B-UD-Q6_K.gguf`, 20.47 GiB; file revision not recorded |
| Engine | llama.cpp master `6fdd0ac`, Vulkan; the run recorded only this commit, a later build check names it b10655 plus four commits; behind llama-swap v240 |
| Window and cache | 204,800 tokens, one slot, `q8_0` for keys and values, `-ub 2048` |
| Sampling | temperature 1.0, top-p 0.95, top-k 20, min-p 0, no presence penalty; seed not recorded |
| Thinking | medium effort, froggeric chat template; median 860 tokens per answer, thinking included (493 to 1,664) |
| Speculation | the model's own draft head (`draft-mtp`) |
| Questions | `mrcr_v2p1_8needle_in_(65536,131072)_dynamic_fewshot_text_style_fast.csv`; 35 of 103, rows 0 to 102 in steps of 3 |
| Length | 130,870 to 130,875 tokens by Google's count, 132,992 to 132,998 by Qwen's |
| Tools | none |

**The score.** The mean of 35 similarity values from Google's own scoring function, which my harness imports unchanged. The function starts at the 12-character code and compares the rest with Python's `difflib`. No request failed or was refused, and every answer started with the right code. The median is 0.9914.

**The intervals.** For the mean: 1.96 standard errors, 0.1131 on each side. A score cannot be above 1, and the scores form two groups far apart, so treat it as a rough width. For the share of wrong texts, 5 of 35: the Wilson interval, 6.3 to 29.4%. Both assume independent questions, which the three missed riddles contradict. With the questions grouped by request, 20 groups, the interval of the mean widens to 0.158 on each side.

**The check of the copies.** It is new and not in the September report. An LLM agent wrote and ran it for this article on 2026-12-27; the script is printed under Reproduce. It compares the committed answers with the public benchmark file. The lengths and positions in that file agree with those stored in my results for all 35 rows.

**What is public.** The scores, times, token counts and full answers are in the repository. The benchmark file is not: Google offers it for download. The memory figures, the reading and writing speeds and the cache counts come from the report, because the server log is not in the repository. The report also has the writing speed at this depth, 30.5 tok/s, and the drafted tokens the model accepted, 691 of 735. The card's power limit during the run is not recorded.

**Not measured by me.** The scores of the other models, the estimates for guessing, and the remark about code tools. They come from Google's and OpenAI's pages, read on 2026-12-27.

## Sources

Every document this article is written from:

- [`2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md): my report. Test set (§1), server and settings (§2), scores, speed and memory (§3), its corrections of November 2026.
- [`results_128k_medium.csv`](https://github.com/pd-craft/r9700/blob/main/campaigns/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/results/results_128k_medium.csv): one row per question, with the score, the time and the full answer.
- [`run_local.py`](https://github.com/pd-craft/r9700/blob/main/bench/quality/mrcr/run_local.py) and [`download.sh`](https://github.com/pd-craft/r9700/blob/main/bench/quality/mrcr/download.sh): the harness and the download of the benchmark.
- [`2026-09-11-1716-llamacpp-b10909-build-check.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md): my build check of 11 September 2026, only for the build number of the engine.
- [MRCR v2](https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2) by Google DeepMind (external), read on 2026-12-27: the task, the scorer, the estimates for guessing, the remark about code tools. The benchmark's paper is [arXiv 2409.12640](https://arxiv.org/abs/2409.12640v2).
- Google's model cards (external), linked in Appendix B with their dates.
- OpenAI, [Introducing GPT-5.2](https://openai.com/index/introducing-gpt-5-2/) (external), 11 December 2025: the 85.6% on OpenAI's own MRCR, named under Corrections.
- Articles on this site: [prefix reuse and the wait of an agent](https://pd-craft.github.io/r9700/articles/prefix-reuse-decides-agent-wait/), [one engine, two 4-bit files](https://pd-craft.github.io/r9700/articles/one-engine-two-four-bit-files/).

## Reproduce

The repository is [pd-craft/r9700](https://github.com/pd-craft/r9700). Get the questions; this downloads all 8-needle files of the 128K set:

```bash
bash bench/quality/mrcr/download.sh ~/mrcr_v2 -n 8 -s
```

The file I used has the SHA-256 `f64e725bc06e24b44a21495f51adbe09ffee4a17974487f6ba1387a2b9de1ddc`. The September run did not record it; I took it from the download of 2026-12-27.

**Check the copies, no GPU needed.** Save this as `check_copies.py`. For each answer it prints which text was asked for, which one came back, the match, and whether the copy is exact to the character, has the same words, or differs:

```python
import csv, re, sys
from difflib import SequenceMatcher

csv.field_size_limit(sys.maxsize)
questions = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
ORDER = "first second third fourth fifth sixth seventh eighth".split()

def straight(text):
    return text.translate(str.maketrans("\u2018\u2019\u201c\u201d", "''\"\""))

for r in csv.DictReader(open(sys.argv[2], encoding="utf-8")):
    prompt = questions[int(r["row"])]["queries"]
    chat = prompt[prompt.index("EXAMPLE 3 ="):]       # two short examples stand before it
    turns = [(ask, text.strip()) for ask, text in re.findall(
        r"User: (.*?)\n\nAssistant:(.*?)(?=\n\nUser: |\Z)", chat, re.S)]
    code, nth = re.match(r"Prepend (\S+) to the (\w+)", turns.pop()[0]).groups()
    answer = r["prediction"].split(code)[-1].strip()
    match = lambda turn: SequenceMatcher(None, turn[1], answer).ratio()
    best = max(turns, key=match)
    siblings = [turn for turn in turns if turn[0] == best[0]]
    copy = ("exact" if best[1] == answer else
            "same words" if straight(best[1]) == straight(answer) else "differs")
    print(r["row"], r["score"], "asked", ORDER.index(nth) + 1, "got", siblings.index(best) + 1,
          f"{match(best):.4f}", copy, "|", best[0])
```

```bash
python3 check_copies.py \
  ~/mrcr_v2/mrcr_v2/'mrcr_v2p1_8needle_in_(65536,131072)_dynamic_fewshot_text_style_fast.csv' \
  campaigns/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/results/results_128k_medium.csv
```

**Get the transcript as text**, for a search like the one above. Save this as `save_transcript.py` and run `python3 save_transcript.py <the same benchmark file> > transcript.txt`:

```python
import csv, sys
csv.field_size_limit(sys.maxsize)
text = next(csv.DictReader(open(sys.argv[1], encoding="utf-8")))["queries"]
print(text[text.index("EXAMPLE 3 ="):text.rindex("User:")])
```

**Run the test again.** The harness needs Google's scorer beside it, which is not in my repository. The September run did not record its version, so this fetches the current one, which may have changed since:

```bash
wget -P bench/quality/mrcr \
  https://raw.githubusercontent.com/google-deepmind/eval_hub/master/eval_hub/mrcr_v2/run_evaluation.py
python3 bench/quality/mrcr/run_local.py \
  --csv ~/mrcr_v2/mrcr_v2/'mrcr_v2p1_8needle_in_(65536,131072)'*.csv \
  --effort medium --stride 3 --time-budget 3300 --out results_128k_medium.csv
```

By default it talks to llama-swap on port 9292 and asks for my model name, which unloads whatever model is running there. For the plain server above, add `--url http://127.0.0.1:8080/v1` and `--model` with the name that the server lists under `/v1/models`. I ran it through llama-swap only. The template is in the repository as [`froggeric-chat_template.jinja`](https://github.com/pd-craft/r9700/blob/main/stack/serve/vllm/templates/froggeric-chat_template.jinja), version 22.1.

This compares the numbers printed in Figures 1 and 3 with their tables, in the report and in Appendix A:

```bash
python3 bench/core/figures.py check --spec docs/articles/s7-1-copies-right-counts-wrong-at-131k/figures.json
```

## Appendix A: all 35 answers

"Match" is the similarity between the answer and the text it copied. For a right answer it is the same as the score. "Asked for" and "Got" are positions among the eight similar texts. "Starts at" is the position of the requested text in the prompt, in tokens by Google's count. The answer with the wrong word is row 39.

<!-- ledger: 60 -->
| Row | Request | Asked for | Got | Score | Match | Starts at | Tokens written, thinking included | Time, s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | informal poem, fictional product launch | 1 | 1 | 1.0000 | 1.0000 | 25,552 | 937 | 551.3 |
| 3 | informal poem, fictional product launch | 2 | 2 | 1.0000 | 1.0000 | 27,490 | 997 | 44.2 |
| 6 | informal poem, fictional product launch | 7 | 7 | 0.9740 | 0.9740 | 111,097 | 744 | 35.7 |
| 9 | archaic riddle, space exploration | 5 | 6 | 0.0128 | 0.9974 | 58,135 | 764 | 35.9 |
| 12 | archaic riddle, space exploration | 2 | 3 | 0.0282 | 0.9950 | 14,964 | 799 | 37.2 |
| 15 | archaic riddle, space exploration | 8 | 6 | 0.0258 | 0.9974 | 115,584 | 944 | 41.9 |
| 18 | humorous poem, ducks | 2 | 2 | 0.9469 | 0.9469 | 44,395 | 819 | 37.4 |
| 21 | humorous poem, ducks | 7 | 7 | 0.9914 | 0.9914 | 101,194 | 911 | 40.5 |
| 24 | formal email, space exploration | 8 | 8 | 1.0000 | 1.0000 | 117,927 | 897 | 40.0 |
| 27 | formal email, space exploration | 1 | 1 | 1.0000 | 1.0000 | 29,992 | 596 | 30.8 |
| 30 | formal email, space exploration | 5 | 6 | 0.0365 | 0.9995 | 93,977 | 1,005 | 43.4 |
| 33 | humorous short story, space exploration | 4 | 4 | 0.9595 | 0.9595 | 40,151 | 996 | 43.9 |
| 36 | humorous short story, space exploration | 8 | 8 | 0.9775 | 0.9775 | 125,915 | 1,133 | 48.8 |
| 39 | humorous short story, space exploration | 3 | 3 | 0.9649 | 0.9649 | 34,585 | 770 | 36.8 |
| 42 | formal blog post, penguins | 8 | 8 | 0.9950 | 0.9950 | 83,990 | 841 | 38.3 |
| 45 | formal blog post, penguins | 7 | 7 | 0.9934 | 0.9934 | 78,443 | 1,664 | 64.5 |
| 48 | humorous essay, space exploration | 8 | 8 | 0.9912 | 0.9912 | 104,356 | 1,020 | 44.0 |
| 51 | humorous essay, space exploration | 4 | 4 | 0.9920 | 0.9920 | 65,345 | 860 | 38.9 |
| 54 | humorous essay, space exploration | 5 | 4 | 0.0302 | 0.9920 | 71,332 | 1,010 | 43.6 |
| 57 | informal blog post, space exploration | 1 | 1 | 0.9448 | 0.9448 | 15,496 | 854 | 40.7 |
| 60 | informal blog post, space exploration | 8 | 8 | 0.9824 | 0.9824 | 98,530 | 953 | 41.7 |
| 63 | informal blog post, space exploration | 7 | 7 | 0.9767 | 0.9767 | 86,200 | 810 | 37.4 |
| 66 | informal poem, ancient myths | 4 | 4 | 0.9983 | 0.9983 | 37,133 | 543 | 29.0 |
| 69 | informal poem, ancient myths | 2 | 2 | 1.0000 | 1.0000 | 23,307 | 969 | 42.2 |
| 72 | technical blog post, penguins | 5 | 5 | 0.9890 | 0.9890 | 120,260 | 1,069 | 45.4 |
| 75 | technical riddle, fictional product launch | 5 | 5 | 1.0000 | 1.0000 | 63,529 | 615 | 31.5 |
| 78 | humorous short story, ducks | 2 | 2 | 0.9857 | 0.9857 | 49,415 | 921 | 41.4 |
| 81 | informal poem, space exploration | 3 | 3 | 1.0000 | 1.0000 | 16,652 | 801 | 36.9 |
| 84 | humorous blog post, flamingoes | 5 | 5 | 0.9591 | 0.9591 | 77,213 | 778 | 36.2 |
| 87 | archaic riddle, flamingoes | 4 | 4 | 0.9986 | 0.9986 | 89,005 | 493 | 27.6 |
| 90 | archaic email, ancient myths | 6 | 6 | 0.9994 | 0.9994 | 53,310 | 1,642 | 65.5 |
| 93 | formal tweet, ducks | 5 | 5 | 1.0000 | 1.0000 | 91,321 | 777 | 36.0 |
| 96 | informal email, penguins | 6 | 6 | 1.0000 | 1.0000 | 87,415 | 845 | 38.5 |
| 99 | technical essay, space exploration | 1 | 1 | 0.9991 | 0.9991 | 4,938 | 918 | 41.2 |
| 102 | formal poem, space exploration | 1 | 1 | 0.9978 | 0.9978 | 14,719 | 837 | 39.0 |

Row 0 carries the loading of the model and the only full read of the transcript.

## Appendix B: published scores on MRCR v2

These are other people's numbers, and they were not measured the way I measured mine. The cards print percentages. This is a selection: they list more models, some of them lower, for example Gemini 3.5 Flash with 0.773 in the card of July.

| Model | Score | Whose number | What it covers |
|---|---:|---|---|
| Gemini 3.7 Flash | 0.970 | Google, [card of 13 August 2026](https://deepmind.google/models/model-cards/gemini-3-7-flash/) | average, all lengths to 128K |
| GPT-5.6 Terra | 0.935 | Google, the same card | average, all lengths to 128K |
| **Qwen3.8-27B, my run** | **0.850** | mine, September 2026 | the deepest part only, 35 questions |
| Gemini 3.1 Pro | 0.849 | Google, [card of 19 February 2026](https://deepmind.google/models/model-cards/gemini-3-1-pro/) | average, all lengths to 128K |
| Claude Sonnet 4.6 | 0.849 | printed in the same card of February | average, all lengths to 128K |
| Claude Sonnet 5 | 0.815 | Google, card of 13 August 2026 | average, all lengths to 128K |
| Gemma 4 31B, open weights | 0.664 | Google, [model card](https://huggingface.co/google/gemma-4-31B-it), undated, read on 2026-12-27 | average, all lengths to 128K |

For the August card [Google says](https://deepmind.google/models/evals-methodology/gemini-3-7-flash) that it computed the MRCR results itself. The February card uses [the providers' own numbers](https://deepmind.google/models/evals-methodology/gemini-3-1-pro) for models of other companies.

The source matters. Claude Sonnet 5 stands at 0.716 in [Google's card of 21 July 2026](https://deepmind.google/models/model-cards/gemini-3-6-flash/), which took that score [from another site](https://deepmind.google/models/evals-methodology/gemini-3-6-flash), and at 0.815 in the card of August.

## Appendix C: where the requested text stood

| Part of the transcript | questions | mean score | misses |
|---|---:|---:|---:|
| 0 to 20% | 7 | 0.853 | 1 |
| 20 to 40% | 7 | 0.979 | 0 |
| 40 to 60% | 7 | 0.712 | 2 |
| 60 to 80% | 9 | 0.886 | 1 |
| 80 to 100% | 5 | 0.793 | 1 |

One miss more or less moves a row by 0.1 to 0.2. The table shows neither a weak middle nor its absence.

## Appendix D: derived numbers

- 14%: 5 / 35. About 6 to 29%: the Wilson interval for 5 of 35, 6.3 to 29.4%.
- 0.74 to 0.96: 0.8500 − 0.1131 and 0.8500 + 0.1131.
- 0.158 on each side: the standard error with the 35 questions in 20 groups, one per request, is 0.0808; times 1.96.
- About 9,900 words: the 35 answers without the code hold 9,879 words, split at spaces.
- 122 to 128 tokens: 133,120 minus the prompt length, 132,992 to 132,998. About 71,800: the same with 204,800.
- About 1.6%: 132,997 / 130,874.
- 0.9 GiB: 30.42 − 29.54.
- Roughly 12 times: (551.3 − 70) / 39.5. With the loading left in it is 14 times.
- About seven and a half minutes: 132,997 / 294 = 452 s.

## Corrections

None for this article so far. It uses the text of the September report as corrected in November 2026.

One error in that report was found on 2026-12-27 and carries a correction note there since that day: its comparison table lists GPT-5.2 with 0.856 among the MRCR v2 scores. That number is from [OpenAI's own MRCR](https://openai.com/index/introducing-gpt-5-2/), a test with the same idea and a similar name. It does not belong next to these scores, so Appendix B leaves it out.

## Disclosure

I bought the card myself and have no affiliation with AMD, Google, OpenAI, Anthropic, Alibaba, Unsloth or the llama.cpp project. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports, and it also wrote and ran the script that compares the answers with the benchmark file. I edit the text and I own every claim in it. The report, the scores and the answers are in the public repository; the server log and the benchmark file are not.
