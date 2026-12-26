# Methodology

How every number in this repository is measured, and what makes one unusable. The rule numbers are fixed because
reports, tools and articles cite them (campaign files say "iron rule N"). A number that is missing here belongs to no
measurement rule.

## Test machine

| Part | Value |
|---|---|
| GPU | AMD Radeon AI PRO R9700, RDNA4, gfx1201, 32 GB (about 31.86 GiB usable) |
| Host | Ryzen 5 3600, 31 GB RAM, one 4.7 GiB swap partition |
| Driver stack | ROCm 10.1 (clang 24), Mesa RADV 26.2.4, kernel 7.0.0-38-generic, `HSA_OVERRIDE_GFX_VERSION=12.0.1` |
| llama.cpp | Vulkan: b11448 with SDK 1.4.363.0. ROCm: a patched build linked against ROCm 10.0 |
| vLLM and Radiance | the images pinned in [`stack/serve/images.conf`](../stack/serve/images.conf); history in [`guides/vllm/versions.md`](guides/vllm/versions.md) |
| Matrix units | FP8 (E4M3) yes; no FP4 matrix instructions |

This is the current state. Versions drift, so each report names the ones it ran with.

**Models.** Current: `Qwen3.8-27B` (GGUF `UD-Q4_K_XL` on llama.cpp, MXFP4 on vLLM), `Qwen3.5-35B-A3B` (MoE, MXFP4),
`Ornith-1.5-35B-A3B` (W4A8, Radiance), `Qwen3.6-35B-A3B` (MoE, GGUF `Q4_K_M`). Earlier: `Qwen3.6-27B`,
`Ornith-1.0-35B`, `Gemma-4-31B-it-qat`. Qwen3.6 and 3.8, and Ornith 1.0 and 1.5, are different checkpoints. A result for
one is never quoted for the other.

## Rules

### Rule 1: provenance

Every number carries one of three tags.

| Tag | Meaning |
|---|---|
| `MEASURED` | a row in a campaign's `results/`, cited by its `label` |
| `CLAIMED` | someone else's number, with its source |
| `INFERRED` | computed or reasoned from other numbers, and it says so |

A number without provenance does not go into a report.

### Rule 2: full parameters, or it did not happen

Each run records ROCm, engine build, Mesa, model, quantization, context, `-ub`, `-b`, `-fa` and KV cache type. Speed on
RDNA4 changes strongly between builds, so an unversioned number is noise.

### Rule 3: primary sources first

External claims cite upstream repositories, vendor documentation and official model cards before blog posts.

### Rule 7: VRAM is measured, never calculated

A reported VRAM or GTT figure comes from a sample taken with [`stack/gpu/vram_sampler.py`](../stack/gpu/vram_sampler.py).
The calculators (`gguf_kv.py`, `gen_campaign.py vram-ctx`) only plan a run.

### Rule 13: known-safe context

Q5_K_M with an f16 KV cache fits up to about 140,000 tokens on this card. Smaller settings are accepted without a new
test. At 163,840 tokens the 27B peaked at 31,918 of 32,624 MiB (`MEASURED`, 2026-07-14), with 1,551 to 2,841 MiB spilled
to host memory; the cause of the spill is open.

### Rule 14: one server, on a free card

A run starts only when enough VRAM is free, and every earlier server is confirmed gone by its pidfile and port. An
orphaned `llama-server` once caused `invalid token` errors, ten times slower prefill and a false stability finding.
[`stack/gpu/gpu_exclusive.sh`](../stack/gpu/gpu_exclusive.sh) checks this. It unloads llama-swap, stops both hipfire
processes, waits for the card and exits with the name of the holder if the memory does not come free.

### Rule 15: a clean log is not proof of a clean run

llama.cpp reserves its whole KV window at load, so memory contention is a visible failure. An engine that pages on
demand only gets slower and logs nothing. For such an engine, check that its resident memory matches its known working
set. A GPU memory fault can also hide: hipfire's `/health` kept answering `ok` while the request hung.

### Rule 16: depth is a curve

One context depth is not an engine comparison. Use at least four depths, fit log-log, and quote the exponent and R²
beside the rates. Measured on 2026-09-10 for prefill on the 27B:

| Engine | Exponent |
|---|---:|
| llama.cpp, f16 KV | −0.294 |
| llama.cpp, q8_0 KV | −0.499 |
| hipfire, 27B | −1.324 |

llama.cpp led hipfire 901 to 469 tok/s at 18k and 594 to 80.5 tok/s at 73k: a gap of 1.9× became 7.4×. A comparison at
36k or less understates a long-context gap. A value past the deepest measured point is `INFERRED` and states the fit
range. Source: [hipfire final analysis](findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) §3.2.

### Rule 17: window size is not prompt size

A 160k window does not mean 160k-token prompts. An agent session grows by 1k to 20k tokens per turn, with the earlier
turns cached, until it passes 200k. The honest probe is a growing conversation, not one cold prefill at full depth.

### Rule 18: an interrupted run is not a result

A cut stream or a killed job is quarantined and collected again. One killed generation, graded as a real reply, once
moved a published mean by 1.1 points.

### Rule 19: scratch stays in the project

Raw output goes to the campaign's git-ignored `tmp/`, never to the machine's `/tmp`, so a restart cannot delete it.

## Corrections

A correction is dated and placed where the wrong claim stood; the old claim stays visible. Known conflicts that are not
resolved yet are listed in [`ERRATA.md`](ERRATA.md).
