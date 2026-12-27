# Articles

Long-form write-ups built from the reports. Read them on the site:
<https://pd-craft.github.io/r9700/>.

| Article | What it answers |
|---|---|
| [A 27B coding model on one AMD card: 80 tok/s at 145K tokens of context](s4-0-27b-engine-journey-on-one-r9700/article.md) | Which of six runtimes made a dense 27B usable at depth, and what the fastest one costs |
| [One vLLM flag took a 35B MoE from 16.6 to 110.2 tok/s at 10k context](s5-4-one-vllm-flag-moe-decode-gap/article.md) | Why a default backend, not the card, was the bottleneck |
| [Free local model: 32 of 35 facts cited exactly, 19 of 32 recorded problems missed](s6-2-what-to-hand-a-free-local-model/article.md) | Which sub-tasks a local model can take over from a hosted one |
| [Eight rules for benchmarking local LLMs on one 32 GB AMD card](s1-1-rules-behind-every-r9700-number/article.md) | How the numbers are measured, and the wrong number behind each rule |
| [With its prefix cached, a 32K-token prompt gets its first token in 3.1 s instead of 42.7 s](s2-1-prefix-reuse-decides-agent-wait/article.md) | What cache reuse saves a coding agent, what it leaves, and how to check that you have it |
| [The same 120 answers averaged 24–33 points, then 67–79: my grader was broken](s1-2-same-answers-two-grades-broken-grader/article.md) | Seven ways a measuring tool gave a wrong result, and the check for each |
| [Without one ROCm variable, one of two vLLM boots hit a GPU fault; with it, none of three](s5-2-gpu-fault-bit-44-one-variable/article.md) | What an intermittent GPU memory fault looked like, what stopped it, and how far to trust that |
| [At 133K tokens, four times the thinking budget gave my 27B 0.3 points](s3-1-thinking-budget-at-133k-tokens/article.md) | Whether a larger thinking budget pays off behind a long prompt |
| [Same engine, two 4-bit files of Qwen3.8-27B: one drifts about 7 times further from 8-bit](s7-2-one-engine-two-four-bit-files/article.md) | How far two 4-bit files of one model drift from the 8-bit file, and what the test cannot separate |
| [llama.cpp led decode by 60% at 8K tokens, vllm-radiance by 25% at 98K](s4-2-engine-rankings-flip-with-depth/article.md) | Why an engine ranking measured with a short prompt does not hold for a long one |
| [My local 27B at 131K tokens: 35 near-exact copies, 5 of them of the wrong text](s7-1-copies-right-counts-wrong-at-131k/article.md) | What a long-context retrieval benchmark shows about a local 27B, and how its answers fail |
| [One agent task, one run per draft setting: 65% faster decode, but 2.4 times as long](s5-3-faster-tokens-slower-agent-task/article.md) | Why a faster decode rate made one agent task slower: a case study of reasoning loops |
| [My table said 2.2 times as fast. My recommendation said 3.7](s1-4-right-table-wrong-sentence/article.md) | A log of the claims I took back in my own reports, and the checks that would have caught them |

Each folder holds the text (`article.md`), a ledger with the source of every printed number (`sources.md`), and the
figures with their specification (`figures.json`, `img/`). To redraw the figures from the committed rows, see
[`guides/figures.md`](../guides/figures.md).
