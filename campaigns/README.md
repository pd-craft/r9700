# Campaigns

One directory per experiment, named `<type>/<date-time>-<slug>/`. Each holds its recipe at the root, prompts and task
lists in `inputs/`, and the committed rows, summaries and charts in `results/`. These are frozen records of what ran, so
paths and names inside them are those of the machine at that time.

The agent campaigns ran on the author's own projects, `dp-forge` among them; their briefs and gradings are included as
the material the reports rest on.

## perf

Speed: tuning, depth curves, engines.

| Campaign | Subject | Report |
|---|---|---|
| [2026-11-27-1417-sly-radiance-upgrade-27b-inkling](perf/2026-11-27-1417-sly-radiance-upgrade-27b-inkling/) | Sly 1.9.1->1.14.1 and Radiance 1.17.0->2.3.0: RedHat 27B, IQ4R-L-V4 27B, Inkling-2-Mini on both engines (speed vs depth, n=2, growing conversation) | [report](../docs/findings/vllm/2026-11-27-1417-sly-radiance-upgrade-27b-inkling.md) |
| [2026-11-13-1347-27b-iq5r-s-v4-speed-gate](perf/2026-11-13-1347-27b-iq5r-s-v4-speed-gate/) | Qwen3.8-27B IQ5R-S-V4 on radiance 1.17.0: 100k speed gate, paired to c-100k-tg512-n1 | none |
| [2026-11-13-1143-27b-arms-speed](perf/2026-11-13-1143-27b-arms-speed/) | Qwen3.8-27B arms: speed vs depth, n=2 and a growing conversation (minimal tier) | none |
| [2026-11-09-1825-27b-arms-kld](perf/2026-11-09-1825-27b-arms-kld/) | 27B arm bench + KLD + upgrade validation | [report](../docs/findings/quality/2026-11-09-1825-27b-arms-kld.md) |
| [2026-11-04-1527-ornith15-radiance-vs-sly](perf/2026-11-04-1527-ornith15-radiance-vs-sly/) | Benchmark: Ornith 1.5 on native Radiance vs Sly (Qwen3.8-27B, Qwen3.5-35B) — R9700 (gfx1201) | [report](../docs/findings/radiance/2026-11-04-1746-ornith15-radiance-vs-sly-35b-27b.md) |
| [2026-10-30-2240-vllm-redhat-sly191-d0-mtp-depth](perf/2026-10-30-2240-vllm-redhat-sly191-d0-mtp-depth/) | Sly 1.9.1 · RedHatAI Qwen3.8-27B-MXFP4 · MTP k=4 · CACTUS_DELTA=0 (stock sampling) · fp8 KV · ctx 262000 · depth 10k/50k/100k/150k | none |
| [2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth](perf/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth/) | Sly 1.9.1 · RedHatAI Qwen3.8-27B-MXFP4 · DFlash2 k=7 · CACTUS_DELTA=0 (stock sampling) · fp8 KV · ctx 262000 · depth 10k/50k/100k/150k | [report](../docs/findings/vllm/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md) |
| [2026-10-30-1951-vllm-redhat-sly191-dflash-depth](perf/2026-10-30-1951-vllm-redhat-sly191-dflash-depth/) | Sly 1.9.1 · RedHatAI Qwen3.8-27B-MXFP4 · DFlash2 k=7 · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-1941-vllm-redhat-sly191-mtp-depth](perf/2026-10-30-1941-vllm-redhat-sly191-mtp-depth/) | Sly 1.9.1 · RedHatAI Qwen3.8-27B-MXFP4 · MTP k=4 · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-1932-vllm-redhat-sly191-depth](perf/2026-10-30-1932-vllm-redhat-sly191-depth/) | Sly 1.9.1 (official recipe) · RedHatAI Qwen3.8-27B-MXFP4 · no drafter · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-1745-sly-1.9.1-smoke](perf/2026-10-30-1745-sly-1.9.1-smoke/) | sly 1.9.1 smoke | none |
| [2026-10-30-0840-vllm-redhat-sly-dflash-depth](perf/2026-10-30-0840-vllm-redhat-sly-dflash-depth/) | Sly 1.8.1 · RedHatAI Qwen3.8-27B-MXFP4 · DFlash2 k=7 · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-0835-vllm-redhat-sly-mtp-depth](perf/2026-10-30-0835-vllm-redhat-sly-mtp-depth/) | Sly 1.8.1 · RedHatAI Qwen3.8-27B-MXFP4 · MTP k=4 · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-0759-vllm-heretic-sly-depth](perf/2026-10-30-0759-vllm-heretic-sly-depth/) | Sly 1.8.1 (official recipe) · Swift-1.5 heretic MXFP4-GPTQ + DFlash2 k=7 (reference) · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-0745-vllm-redhat-radiance-depth](perf/2026-10-30-0745-vllm-redhat-radiance-depth/) | vllm-radiance 0.9.3 · RedHatAI Qwen3.8-27B-MXFP4 · no drafter · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-30-0742-vllm-redhat-sly-depth](perf/2026-10-30-0742-vllm-redhat-sly-depth/) | Sly 1.8.1 (official recipe) · RedHatAI Qwen3.8-27B-MXFP4 · no drafter · fp8 KV · depth 10k/50k/100k | none |
| [2026-10-22-1506-vllm-sly-mxfp4-dflash-170k](perf/2026-10-22-1506-vllm-sly-mxfp4-dflash-170k/) | Sly radiance 1.6.0 · Qwen3.8-27B MXFP4 · fp8 KV · DFlash2 k=7 — 170k window: fill 150k, then think until full (memory over time) | [report](../docs/findings/vllm/2026-10-22-1506-vllm-sly-mxfp4-dflash-170k.md) |
| [2026-10-22-1406-vllm-sly-mxfp4-dflash](perf/2026-10-22-1406-vllm-sly-mxfp4-dflash/) | Sly radiance 1.6.0 · Qwen3.8-27B MXFP4 · fp8 KV · DFlash2 k=7 — depth curve + growing conversation | [report](../docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md) |
| [2026-10-22-1324-vllm-sly-mxfp4-depth](perf/2026-10-22-1324-vllm-sly-mxfp4-depth/) | Sly radiance 1.6.0 · Qwen3.8-27B MXFP4 · fp8 KV — depth curve + growing conversation | [report](../docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md) |
| [2026-09-15-2016-muse-glimmer-vulkan-vs-rocm](perf/2026-09-15-2016-muse-glimmer-vulkan-vs-rocm/) | Muse-Glimmer-30B + DFlash — Vulkan vs ROCm through llama-swap | [report](../docs/findings/llamacpp/2026-09-15-2016-muse-glimmer-vulkan-vs-rocm.md) |
| [2026-09-12-1844-vllm-window-budgets](perf/2026-09-12-1844-vllm-window-budgets/) | vllm window budgets | none |
| [2026-09-12-1330-depth-curve-mtp](perf/2026-09-12-1330-depth-curve-mtp/) | vllm-radiance on the R9700 (gfx1201) — what it is, what transfers to a single-GPU INT4 setup | [report](../docs/findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md) |
| [2026-09-11-2047-vllm-qwen38-27b-int4](perf/2026-09-11-2047-vllm-qwen38-27b-int4/) | Benchmark: vLLM 0.29.0 attention backends on Qwen3.8-27B-INT4 — R9700 (gfx1201) | [report](../docs/findings/vllm/2026-09-11-2047-vllm-qwen38-27b-int4.md) |
| [2026-09-11-1950-benchy-ideas-27b](perf/2026-09-11-1950-benchy-ideas-27b/) | Benchmark: forum tuning ideas vs the served config — Qwen3.8-27B, R9700 (gfx1201) | [report](../docs/findings/llamacpp/2026-09-11-1950-benchy-ideas-27b.md) |
| [2026-07-31-1727-27b-q4-mtp-depth](perf/2026-07-31-1727-27b-q4-mtp-depth/) | 27b q4 mtp depth | none |
| [2026-07-16-0927-mtp-sampler-tax](perf/2026-07-16-0927-mtp-sampler-tax/) | mtp sampler tax | none |
| [2026-07-13-0733-27b-serving-substrate](perf/2026-07-13-0733-27b-serving-substrate/) | 27B serving substrate — real prefill curve, KV f16/q8_0, MTP decode, cache reuse | [report](../docs/findings/llamacpp/2026-07-13-0733-27b-serving-substrate.md) |
| [2026-07-12-1736-27b-maxctx-v2](perf/2026-07-12-1736-27b-maxctx-v2/) | 27B dense — max context by VRAM-logged sweep (measure-then-calculate) | none |
| [2026-07-12-0006-27b-maxctx-f16](perf/2026-07-12-0006-27b-maxctx-f16/) | 27B dense — validate f16 max context (and highest q8_0 context) | [report](../docs/findings/llamacpp/2026-07-12-0006-27b-maxctx-f16.md) |
| [2026-07-11-2200-deep-context](perf/2026-07-11-2200-deep-context/) | Deep-context campaign — max depth + parallel at the ceiling | [report](../docs/findings/llamacpp/2026-07-11-2200-deep-context-35b.md) |
| [2026-07-11-1833-starter-baseline](perf/2026-07-11-1833-starter-baseline/) | Starter campaign v2 — baseline + optimum picture | [1](../docs/findings/llamacpp/2026-07-11-1833-sweep-35b-rocm-vs-vulkan.md), [2](../docs/findings/llamacpp/2026-07-11-1844-campaign-combo35b.md) |
| [2026-07-11-1738-sweep-27b-micro](perf/2026-07-11-1738-sweep-27b-micro/) | sweep 27b micro | none |

## quality

Output quality: graded code tasks, recall.

| Campaign | Subject | Report |
|---|---|---|
| [2026-09-02-1437-mrcr-v2-qwen38-27b-q6k](quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k/) | MRCR v2, 8-needle, ~131K context — Qwen3.8-27B Q6_K on a single R9700 | [report](../docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md) |
| [2026-07-19-0000-ornith-vs-gemma](quality/2026-07-19-0000-ornith-vs-gemma/) | Ornith-1.0-35B vs Gemma-4-31B-it-qat @ 128k | [report](../docs/findings/quality/2026-07-19-0000-ornith-vs-gemma.md) |
| [2026-07-14-0000-hardest-tasks-27b-vs-35b](quality/2026-07-14-0000-hardest-tasks-27b-vs-35b/) | Hardest tasks: 27B quant ladder vs 35B-A3B at 128k | [1](../docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-recommendation.md), [2](../docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b-pre-summary.md), [3](../docs/findings/quality/2026-07-14-0000-hardest-tasks-27b-vs-35b.md) |
| [2026-07-13-1657-27b-quality-at-depth](quality/2026-07-13-1657-27b-quality-at-depth/) | Qwen3.6-27B quality + parameter-effects at agentic depth | [1](../docs/findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md), [2](../docs/findings/quality/2026-07-13-1657-27b-quality-at-depth.md) |
| [2026-07-13-1138-27b-quality-tuning](quality/2026-07-13-1138-27b-quality-tuning/) | Qwen3.6-27B quality tuning — sampling × thinking-budget × MTP-draft on HARD agentic tasks | [report](../docs/findings/quality/2026-07-13-1138-27b-quality-tuning.md) |
| [2026-07-12-1736-27b-finetune-quality](quality/2026-07-12-1736-27b-finetune-quality/) | Qwen3.6-27B fine-tune shootout — output quality + token economy | [report](../docs/findings/quality/2026-07-12-1736-27b-finetune-quality.md) |

## agentic

Agent sessions with real tool use.

| Campaign | Subject | Report |
|---|---|---|
| [2026-11-01-0000-redhat191-dp-sharp-w208-blind](agentic/2026-11-01-0000-redhat191-dp-sharp-w208-blind/) | RedHat Qwen3.8-27B-MXFP4 on Sly 1.9.1 (DFlash2 k=7, fp8, 262000), Cactus delta 0, with the dp-sharp chat template (keep-all reasoning, froggeric v22.5 + the dp terse prompt) - W2-08 blind review (RUNBOOK step A); one variable vs r191-sharp-d0 -- only the terse prompt differs (keep-all replay + delta 0 held fixed) | [report](../docs/findings/agentic/2026-11-01-0000-redhat191-dp-sharp-w208-blind.md) |
| [2026-10-31-0000-redhat191-sharpsly2-w208-blind](agentic/2026-10-31-0000-redhat191-sharpsly2-w208-blind/) | RedHat Qwen3.8-27B-MXFP4 on Sly 1.9.1 (DFlash2 k=7, fp8, 262000), Cactus delta 0, with the sharp-sly2 chat template (sly2 replay rule = newest assistant reasoning only, plus sharp's terseness block) - W2-08 blind review (RUNBOOK step A); one variable vs the r191-sharp-d0 run (sharp = keep all reasoning) | [report](../docs/findings/agentic/2026-10-31-0000-redhat191-sharpsly2-w208-blind.md) |
| [2026-10-31-0000-redhat191-sharp-w208-blind](agentic/2026-10-31-0000-redhat191-sharp-w208-blind/) | RedHat Qwen3.8-27B-MXFP4 on Sly 1.9.1 (DFlash2 k=7, fp8, 262000) with the sharp chat template - W2-08 blind review (RUNBOOK step A) at Cactus delta 0 / 0.3 / 0.5 (1.9.1 fade+cap at image defaults); quality, loops and speed vs the 1.8.1 + sharp + delta 0 run | [report](../docs/findings/agentic/2026-10-31-0000-redhat191-sharp-w208-blind.md) |
| [2026-10-31-0000-redhat-sharp-w208-blind](agentic/2026-10-31-0000-redhat-sharp-w208-blind/) | RedHat Qwen3.8-27B-MXFP4 (Sly 1.8.1, Cactus delta 0, DFlash2 k=7) with the sharp chat template - W2-08 blind review (RUNBOOK step A); the RedHat delta-0 baseline with only the template changed | [report](../docs/findings/agentic/2026-10-31-0000-redhat-sharp-w208-blind.md) |
| [2026-10-31-0000-q4kxl-sharp-w208-blind](agentic/2026-10-31-0000-q4kxl-sharp-w208-blind/) | Qwen3.8-27B UD-Q4_K_XL (llama-swap sharp row) - W2-08 blind review (RUNBOOK step A) quality vs RedHat MXFP4 delta 0 | [report](../docs/findings/agentic/2026-10-31-0000-q4kxl-sharp-w208-blind.md) |
| [2026-10-31-0000-agentic-thinking-volume](agentic/2026-10-31-0000-agentic-thinking-volume/) | agentic thinking volume | none |
| [2026-10-30-0947-dpf-brief-ab](agentic/2026-10-30-0947-dpf-brief-ab/) | dpf brief ab | none |

## workers

Local models as sub-agents.

| Campaign | Subject | Report |
|---|---|---|
| [2026-11-05-0320-ornith-usecases](workers/2026-11-05-0320-ornith-usecases/) | Ornith use cases: what to give it, how much, and how to check it | [1](../docs/findings/workers/2026-11-05-0814-ornith-use-cases.md), [2](../docs/findings/workers/2026-11-06-0930-haiku-manual.md), [3](../docs/findings/workers/2026-11-06-0930-ornith-manual.md) |
| [2026-11-04-2207-docanalysis-ornith-vs-haiku](workers/2026-11-04-2207-docanalysis-ornith-vs-haiku/) | docanalysis ornith vs haiku | none |

## build-check

New llama.cpp builds against the previous one.

| Campaign | Subject | Report |
|---|---|---|
| [2026-10-08-1555-llamacpp-b11448](build-check/2026-10-08-1555-llamacpp-b11448/) | Build check: llama.cpp b11448 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-08-1555-llamacpp-b11448-build-check.md) |
| [2026-10-08-1527-llamacpp-b11448](build-check/2026-10-08-1527-llamacpp-b11448/) | Build check: llama.cpp b11448 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-08-1527-llamacpp-b11448-build-check.md) |
| [2026-10-08-1436-llamacpp-b790cf51aa-stew675-10.1-rocm](build-check/2026-10-08-1436-llamacpp-b790cf51aa-stew675-10.1-rocm/) | Build check: llama.cpp b790cf51aa-stew675-10.1-rocm vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-08-1436-llamacpp-b790cf51aa-stew675-10.1-rocm-build-check.md) |
| [2026-10-08-1326-llamacpp-b790cf51aa-stew675-10.1-rocm](build-check/2026-10-08-1326-llamacpp-b790cf51aa-stew675-10.1-rocm/) | Build check: llama.cpp b790cf51aa-stew675-10.1-rocm vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-08-1326-llamacpp-b790cf51aa-stew675-10.1-rocm-build-check.md) |
| [2026-10-08-1316-llamacpp-b11448-rocm](build-check/2026-10-08-1316-llamacpp-b11448-rocm/) | Build check: llama.cpp b11448-rocm vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-08-1316-llamacpp-b11448-rocm-build-check.md) |
| [2026-10-08-1311-llamacpp-b790cf51aa-stew675-10.1-rocm](build-check/2026-10-08-1311-llamacpp-b790cf51aa-stew675-10.1-rocm/) | Build check: llama.cpp b790cf51aa-stew675-10.1-rocm vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-08-1311-llamacpp-b790cf51aa-stew675-10.1-rocm-build-check.md) |
| [2026-10-07-1221-llamacpp-b790cf51aa-stew675-10.1-rocm](build-check/2026-10-07-1221-llamacpp-b790cf51aa-stew675-10.1-rocm/) | Build check: llama.cpp b790cf51aa-stew675-10.1-rocm vs previous — R9700 (gfx1201) | [1](../docs/findings/llamacpp/build-checks/2026-10-07-1221-llamacpp-b790cf51aa-stew675-10.1-rocm-build-check.md), [2](../docs/findings/rocm-driver/2026-10-07-1745-rocm-fa-hsa-memory-fault.md) |
| [2026-10-07-1214-llamacpp-b11448](build-check/2026-10-07-1214-llamacpp-b11448/) | Build check: llama.cpp b11448 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-07-1214-llamacpp-b11448-build-check.md) |
| [2026-10-07-1205-llamacpp-b10969-vulkan-1.4.363.0](build-check/2026-10-07-1205-llamacpp-b10969-vulkan-1.4.363.0/) | Build check: llama.cpp b10969-vulkan-1.4.363.0 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-10-07-1205-llamacpp-b10969-vulkan-1.4.363.0-build-check.md) |
| [2026-09-15-1029-stew675-buildcmp](build-check/2026-09-15-1029-stew675-buildcmp/) | Benchmark: stew675 rdna-boosts patch — stock vs patched build comparison — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-09-15-1029-stew675-buildcmp.md) |
| [2026-09-14-2345-llamacpp-b10969](build-check/2026-09-14-2345-llamacpp-b10969/) | Build check: llama.cpp b10969 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-09-14-2345-llamacpp-b10969-build-check.md) |
| [2026-09-11-1756-batched-2x32k](build-check/2026-09-11-1756-batched-2x32k/) | batched 2x32k | none |
| [2026-09-11-1716-llamacpp-b10909](build-check/2026-09-11-1716-llamacpp-b10909/) | Build check: llama.cpp b10909 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-09-11-1716-llamacpp-b10909-build-check.md) |
| [2026-09-11-1537-llamacpp-b10909](build-check/2026-09-11-1537-llamacpp-b10909/) | Build check: llama.cpp b10909 vs previous — R9700 (gfx1201) | [report](../docs/findings/llamacpp/build-checks/2026-09-11-1537-llamacpp-b10909-build-check.md) |

## investigation

Faults and engine evaluations.

| Campaign | Subject | Report |
|---|---|---|
| [2026-10-22-1925-vllm-mxfp4-gpu-fault](investigation/2026-10-22-1925-vllm-mxfp4-gpu-fault/) | Sly radiance vLLM under llama-swap / Claude Code — A-tiled GEMM fault, RAM-tier sizing, fp8-KV claims — R9700 (gfx1201) | [1](../docs/findings/vllm/2026-10-22-1643-vllm-mxfp4-atiled-fault-and-llama-swap-serving.md), [2](../docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md) |
| [2026-09-10-0100-hipfire-engine-evaluation](investigation/2026-09-10-0100-hipfire-engine-evaluation/) | hipfire vs llama.cpp on gfx1201 — full evaluation + ROCm 10 upgrade | [1](../docs/findings/hipfire/2026-09-10-0100-hipfire-bench-baseline.md), [2](../docs/findings/hipfire/2026-09-10-0100-hipfire-bench-rocm713-final.md), [3](../docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) |
