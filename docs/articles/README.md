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

Each folder holds the text (`article.md`), a ledger with the source of every printed number (`sources.md`), and the
figures with their specification (`figures.json`, `img/`). To redraw the figures from the committed rows, see
[`guides/figures.md`](../guides/figures.md).
