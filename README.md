# Local LLMs on one AMD Radeon AI PRO R9700

Benchmarks, tools and reports for running 27B to 35B coding models on a single 32 GB RDNA4 card (gfx1201), with
llama.cpp, vLLM and native Radiance. The focus is long context, 64K to 256K tokens, as coding agents use it.

**Read the articles: <https://pd-craft.github.io/r9700/>**

## Results

Qwen3.8-27B, decode and prefill in tokens per second:

| Context | llama.cpp Vulkan, decode | vLLM (Sly 1.9.1), decode | vLLM (Sly 1.9.1), prefill |
|---:|---:|---:|---:|
| 8K / 10K | 67.4 | 100.2 | 3,236 |
| 98K | 35.4 | 93.9 | 2,416 |
| 145K | not measured | 80.5 | 2,125 |

llama.cpp ran `UD-Q4_K_XL` with a q8_0 KV cache and its draft head, from 8K. vLLM ran MXFP4 with an fp8 KV cache and the
DFlash2 drafter, from 10K. At 98K, llama.cpp's prefill was 637 tok/s. The quantizations differ, so this compares two
setups, not only two engines.

| Finding | Report |
|---|---|
| One vLLM flag took a 35B MoE from 16.6 to 110.2 tok/s at 10K | [article](docs/articles/s5-4-one-vllm-flag-moe-decode-gap/article.md) |
| Ornith 1.5 35B on native Radiance decodes at 219.8 tok/s at 10K and 174.5 at 100K | [report](docs/findings/radiance/2026-11-04-1746-ornith15-radiance-vs-sly-35b-27b.md) |
| Engine rankings change with depth: a 1.9× prefill gap at 18K is 7.4× at 73K | [report](docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) |
| vLLM's GPU memory faults with MXFP4 stop with `HIP_FORCE_DEV_KERNARG=0` | [report](docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md) |

All of these are measured on this card. How: [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md).

## Where things are

| Path | Content |
|---|---|
| [`docs/`](docs/README.md) | Reports, external research, guides and articles. [`INDEX.md`](docs/INDEX.md) lists every report, newest first |
| [`campaigns/`](campaigns/README.md) | One directory per experiment: the recipe, its inputs and the committed result rows |
| [`bench/`](bench/README.md) | The benchmark tools: tuning search, serving matrix, build checks, code-quality grading, charts |
| [`stack/`](stack/README.md) | What runs the models: ROCm install, llama.cpp builds, llama-swap, server launchers, GPU tools |
| [`clients/claude/`](clients/claude/README.md) | Launchers that start a local server and point Claude Code at it |
| `site/` | The article site (Astro), built from `docs/articles/` |

Raw output, logs, builds and server state stay in git-ignored `tmp/` and `var/` directories.

## Run a benchmark

You need Linux, Python 3 and a llama.cpp build. The tools detect AMD or NVIDIA; for another build, set `LLAMA_BENCH` and
`LLAMA_SERVER`. On an R9700:

```bash
stack/install/install.sh                      # ROCm; log in again afterwards
export HSA_OVERRIDE_GFX_VERSION=12.0.1

# find the fastest llama.cpp settings for one model
bench/perf/model-bench/sweep.py --campaign-dir campaigns/perf/<stamp>-<slug> --model <model.gguf> --slug <name>

# measure serving: MTP x KV type x context depth x parallel requests
CAMPAIGN_DIR=campaigns/perf/<stamp>-<slug> bench/perf/engine-bench/campaign.sh
```

[`docs/guides/GUIDE.md`](docs/guides/GUIDE.md) has the full steps.

## Use and citation

You may link to this repository and quote short excerpts and single figures with attribution. Other use needs written
permission: see [`LICENSE`](LICENSE). Third-party files keep their own licenses: see [`THIRD_PARTY.md`](THIRD_PARTY.md).
The hardware was bought by the author; there is no vendor affiliation.
