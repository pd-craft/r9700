# Open errata

Known conflicts and stale statements in the reports that are not resolved yet. Resolved ones are corrected, with a date,
in the report itself. Last full pass: 2026-11-23.

| Report | Problem |
|---|---|
| `findings/llamacpp/`: [2026-07-10-1810](findings/llamacpp/2026-07-10-1810-rdna4-r9700-tuning-optimum.md), [2026-07-11-1833](findings/llamacpp/2026-07-11-1833-sweep-35b-rocm-vs-vulkan.md), [2026-07-11-1844](findings/llamacpp/2026-07-11-1844-campaign-combo35b.md) | One ROCm build directory, `b9949-rocm`, is called b1295 in the first report and b9950 in the other two |
| [2026-07-10-1810 tuning optimum](findings/llamacpp/2026-07-10-1810-rdna4-r9700-tuning-optimum.md) | "64K" is the context window; the prompt was about 7k tokens |
| [2026-10-08-1316 b11448 ROCm build check](findings/llamacpp/build-checks/2026-10-08-1316-llamacpp-b11448-rocm-build-check.md) | Recommends both "hold" and "promote"; the checks of 2026-10-07 12:21 and 2026-10-08 14:36 contest its baseline |
| [2026-10-08-1555 b11448 build check](findings/llamacpp/build-checks/2026-10-08-1555-llamacpp-b11448-build-check.md) | Uses tok/s for whole requests where the 13:16 report uses seconds; contention may have enlarged the difference |
| [2026-09-12-1055 vllm-radiance evaluation](findings/radiance/2026-09-12-1055-vllm-radiance-r9700-evaluation.md) | Findings 19 and 23 disagree on which engine wins warm time to first token; finding 16 still states a withdrawn depth claim; "no host-RAM spill anywhere" conflicts with 1.9 to 2.2 GB of GTT for llama.cpp |
| [2026-10-23-0023 vLLM GPU fault](findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md), and the guides [historical](guides/vllm/historical.md) and [known issues](guides/vllm/known-issues.md) | Say that the fault address is a valid pointer with bit 44 cleared; the two addresses printed in the report do not show it (6.7 GiB apart with the bit set). Noted 2026-12-27; the server log of boot `ptrlog-4` would settle it |
| [2026-07-13-1657 quality at depth](findings/quality/2026-07-13-1657-27b-quality-at-depth-detailed.md) | The campaign's frozen `results/summary.md`, `summary.json`, `appendix.md` and `scores_typescript.jsonl` hold the scores of the broken grader (24 to 33 TS%) without a mark; the valid ones (67 to 79) are in `scores_typescript_regraded.jsonl`. Noted 2026-12-27 |
| [2026-07-19-1821 Ornith and Gemma configs](research/models-sampling/2026-07-19-1821-ornith-35b-gemma-4-31b-configs.md) | The header says Gemma emits `<think>` (measured); the body still lists the channel split as open |
| [2026-10-08-0930 distribution comparison](research/rocm-driver/2026-10-08-0930-rocmtos-cachyos-ubuntu2604-rdna4.md) | Names kernel 7.0.0-34 where the machine ran -38; ROCm on Ubuntu 26.04 was not verified |
| [2026-07-09-0000 RDNA4 optimization](research/rocm-driver/2026-07-09-0000-rdna4-r9700-llm-optimization.md) | Recommends MTP GGUF files that its own §9 says cannot be downloaded |
| [GUIDE](guides/GUIDE.md) | Pins llama.cpp b9949 and b9950, the state of 2026-07-11 |
| [Driver upgrade runbook](guides/driver-upgrade-runbook.md) | Shows the versions of 2026-09-11; [METHODOLOGY](METHODOLOGY.md) has the current ones |
