<!-- article
id: S5.2
version: 1
updated: 2026-12-27
published: none
-->

# Without one ROCm variable, one of two vLLM boots hit a GPU fault; with it, none of three

**On one undervolted AMD Radeon AI PRO R9700 with a community vLLM build, a request hung while the health check kept answering OK. Setting `HIP_FORCE_DEV_KERNARG=0` is cheap to try, but only five of my boots compare it fairly, with the same Linux kernel and the same coding agent, so it is a good lead and not a proven fix.**

*Peter Dajka · 2026-12-27 · independent, self-purchased hardware*

In October I had a fast vLLM setup for a 27B model on my R9700, and I wanted my coding agent to use it. Two benchmark requests had already failed on it, but that looked rare. Then the agent's first request killed the server. The next boot sometimes worked. The one after that did not.

The server never said so. The request hung for minutes while the health endpoint went on answering OK, and only the log had the line that mattered: `HSA_STATUS_ERROR_MEMORY_FAULT`.

I spent an evening ruling out one cause after another, and several times a change looked like the fix because the next boot happened to be clean. What gave me a direction in the end was writing down memory addresses. They pointed at how AMD's runtime hands arguments to the GPU, and at one environment variable.

## The short version

- **The fair comparison:** on one Linux kernel with one coding agent, one of two boots faulted without the variable, and none of three with `HIP_FORCE_DEV_KERNARG=0`. I saw no visible loss of speed.
- **The pooled count:** about 12 of 21 boots faulted without the variable, but that mixes two Linux kernels and all my experiments.
- **How sure I am:** not very. Five boots are few, the card was undervolted, and I never tested without that.
- **What the health check saw:** nothing. In the one incident where I saw its answers, it kept saying OK while the request hung.
- **What to do:** if you see this fault, set the variable, watch the server log for `MEMORY_FAULT`, and give your client a timeout.

This is the count, with the fair comparison in the first two rows:

| Condition | Boots | Faulted |
|---|---:|---:|
| older Linux kernel, coding agent, without the variable | 2 | 1 |
| older Linux kernel, coding agent, with the variable | 3 | 0 |
| all other boots without the variable, pooled over mixed conditions | 19 | 11 |
| older Linux kernel, prepared prompts, with the variable | 1 | 0 |

![One mark per vLLM boot of one evening, in time order, in four groups. Newer Linux kernel without the variable, mixed conditions pooled: 10 of 18 boots faulted, and one more did not serve. Then the change to the older Linux kernel, coding agent, without the variable: 1 of 2 faulted. Then the variable was set, same Linux kernel and agent: 0 of 3 faulted. With prepared prompts and the variable set: 0 of 1 faulted, and one more did not serve.](img/F4.svg)

> **Figure 1.** The boots that have a row in the evening's result log, in time order, without two boots of an older image. The fair comparison is the second group against the third: same Linux kernel, same agent. The first group is pooled and has one boot and one fault less than the table, because that boot has no row.

One thing about the setup matters for everything below. I run vLLM from a community container image for AMD cards, `ghcr.io/slybase/vllm-sly-radiance`, Sly for short. The faults are from its versions 1.5.1 and 1.6.0. I did not test the stock vLLM image, so I can't say whether it has the same problem.

## The health check said OK while the request hung

I met the fault first in benchmarks. In that day's result rows 77 requests finished and two more hung. [One of the two](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1506-vllm-sly-mxfp4-dflash-170k.md) was cut after 387 seconds without a reply, where finished turns at the same depth took about 7 to 8 seconds. [The other](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md) was cut after 402 seconds, also without a reply.

Then I pointed Claude Code at the same setup, and it failed on the first request.

I run vLLM behind a small proxy that starts and switches models, and that proxy watches the health endpoint. [In the incident I logged most closely](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1643-vllm-mxfp4-atiled-fault-and-llama-swap-serving.md), the agent waited five minutes for an empty reply, retried, and got nothing usable. The proxy saw a healthy server the whole time. The engine finally declared itself dead about 16 minutes after the fault.

```mermaid
sequenceDiagram
  participant A as Coding agent
  participant P as Proxy
  participant S as vLLM server
  participant G as GPU
  A->>P: first request
  P->>S: first request
  S->>G: launch GPU work
  G--xS: memory fault, logged
  P->>S: GET /health
  S-->>P: OK
  Note over A,S: request hangs for minutes
  S-->>P: error, engine dead
```

> **Figure 2.** What each part of the system learns after the fault. The proxy asks the health endpoint and hears OK; only the server log records what happened on the GPU.

I had seen this before with a different engine, hipfire, which [hung on 7 of 19 boots](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md) without its drafter in September, while its health endpoint said OK. That endpoint never touches the GPU, and I assume the same is true here.

On both engines, a healthy answer meant only that the server process was alive. It said nothing about whether the engine could still generate.

## Nine suspects fell, three of them only after a clean boot had fooled me

I could have stopped at a workaround. Two slower configurations ran without a fault, but in one or two runs each they were [roughly 7 to 12 times slower](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1643-vllm-mxfp4-atiled-fault-and-llama-swap-serving.md), and speed was the reason for this setup.

So I wrote a test that behaves like my real use. It boots the server, runs up to four Claude Code turns that read real files, and checks the server log every five seconds. Then I changed one thing at a time.

It helps to know that this vLLM build has several GPU routines for the same kind of matrix multiply: some for reading the prompt, and another for generating the reply. [The full path is in my report](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md); this table is the short form. The cache tier and the fastest routine had already fallen that afternoon, in normal use.

| Suspect | What I changed | What happened |
|---|---|---|
| The proxy | called vLLM directly | fault on both boots with the agent |
| The cache tier in host memory | removed it | still faulted |
| The fastest prompt-reading routine | switched it off | the routine that replaced it faulted |
| The new image version | went back one version | one clean boot, then a fault |
| The large context window | cut it from 180K to 120K tokens | fault on the first boot |
| A read or write past the end of a buffer | added spare rows, first to the inputs, then to the output too | fault both times |
| A boot that starts out bad | replayed a real request first and kept only a boot that survived | that boot faulted on the next request |
| All prompt-reading routines | gave their work to the generation routine | two clean boots, then a fault in the generation routine |
| The GPU driver in the newer Linux kernel | booted the older kernel | one boot without a fault, then a fault |

Look at the last column. Three of the suspects gave me clean boots first, and each time a fault followed. With a fault that hits a bit more than half the boots, one clean run means almost nothing, and I kept wanting it to mean something.

I was also wrong about the cause in writing. The buffer explanation was my leading theory for hours, and it was a good one: the routine works in fixed blocks of rows, so when a piece of the prompt does not fill the last block, it may touch memory just past the end. Then the padded version faulted five seconds into its first request, and the theory was gone.

The most useful row is the second to last. When the fault moved into a completely different routine, a bug in any single one of them became unlikely. Something they share was the better suspect.

One suspect is missing from the table because I never tested it. The card ran with a voltage offset of −100 mV, and an undervolted card is a fair suspect for anything that looks like a flipped bit.

## The address that faulted looks like a pointer that lost bit 44

What the routines share is the way they are launched. A GPU routine gets a small block of arguments each time: sizes, settings, and pointers that say where the weights and the inputs are. I made the server log every pointer it passed, on top of the padded version from the table, and kept booting until a boot faulted. The third one did. My report prints this pair:

```text
address that faulted                    0x6c94bc6a2000
weight it was reading, as I reported    0x7c930da00000
```

According to the report, every fault address I saw that night started with `0x6`, while every buffer sat at `0x7`. Those two digits differ in a single bit, number 44. A pointer without that bit lands 16 TiB too low, away from all the buffers, and the GPU reports a page that is not present. That is the message I had. So I concluded that a valid pointer had lost one bit.

While writing this article I checked the pair, and it does not show that. Put bit 44 back into the fault address, and it still lies 6.7 GiB past the printed weight address. For my conclusion to hold, that one weight matrix would have to be at least that long, about half of the model's weights. The pointer log that could explain the gap is not public.

What remains is the pattern in the first digit. For vLLM I can show it for one address, and for the rest you have my report's word. It fits a lost bit, and it is still my best explanation, but it is a hint. Even a perfect pair would only show what the server passed and where the GPU went, not the block of arguments as the GPU received it.

## With the arguments in host memory, three agent boots ran clean

A hint was enough for the next question: if a pointer is damaged on the way, which way does it take? By default, AMD's HIP runtime puts the arguments into GPU memory, and the CPU writes them there across the PCIe bus. [AMD's documentation](https://rocm.docs.amd.com/projects/HIP/en/latest/reference/env_variables.html) says this can save 2 to 3 µs on some launches. The variable `HIP_FORCE_DEV_KERNARG` controls it, and 0 leaves the arguments in ordinary host memory, where the GPU fetches them.

```mermaid
flowchart TD
  A["CPU prepares a launch"] --> B{"Where do arguments go?"}
  B -->|"default"| C["Written across PCIe"]
  C --> D["Stored in GPU memory"]
  D --> E["Inferred: pointer loses a bit"]
  E --> F["Memory fault"]
  B -->|"variable set to 0"| G["Stay in host memory"]
  G --> H["GPU fetches them"]
  H --> I["Three agent boots, no fault"]
```

> **Figure 3.** The two paths a pointer can take. I observed the fault at the end of the left path, but not the loss of the bit; that step is my explanation.

I set it and ran the same test. Three boots of four agent turns each ran clean, and so did a fourth boot through the proxy with five prepared prompts. If the extra fetch over PCIe costs speed, I can't see it:

| Boot, same Linux kernel | Generation, tok/s | Prompt reading, tok/s |
|---|---:|---:|
| without the variable, the one boot that did not fault | 110 | 2,323 |
| with it, first boot | 150 | 2,362 |
| with it, second boot | 111 | 2,958 |
| with it, third boot | 111 | 2,364 |

These are medians of the server's own 10-second log windows, and the agent did different work on each boot. The side without the variable is a single boot. Read them as "no visible cost", not as a benchmark or a gain.

Is that enough boots? No. The fair comparison is with the same Linux kernel and the same agent, and there I have only two boots without the variable: one stayed clean for three turns, the other faulted on its first. If a boot really has an even chance, three clean ones in a row come up by luck one time in eight.

Pooling all the boots I counted looks a little better. Nine of about 21 were clean without the variable, and at that rate three clean boots in a row happen by luck about 8% of the time. But that pool mixes two Linux kernels, two image versions and all my experiments. Both chances are derived, and they assume that every boot is an independent draw.

I had just been fooled by two clean boots in a row, so I leave it at "promising". I never switched the variable back off that night to see the fault return.

## Two other engines faulted at addresses that start with `0x6`, and one fault came with the variable set

That evening I also looked back at a crash from two weeks earlier. llama.cpp on ROCm [had faulted with flash attention on](https://github.com/pd-craft/r9700/blob/main/docs/findings/rocm-driver/2026-10-07-1745-rocm-fa-hsa-memory-fault.md), and ran clean on Vulkan. While writing this article I found one more address, in my hipfire report.

| Engine, all on ROCm | Address that faulted | What the GPU reported |
|---|---|---|
| vLLM, October 22 | `0x6c94bc6a2000` | page not present |
| llama.cpp, October 7 | `0x6bc67f82e000`, `0x6e0dfaeb9000` | access denied on a page that exists (my reading of the status register) |
| hipfire, September | `0x68f6fa528000` | page state not recorded |

All of them start with `0x6`. It is tempting to call that one bug. I don't: the llama.cpp fault is of a different kind, I have no pointer log for either engine, and I have no test of either with the variable. A shared first digit is a reason to test, nothing more.

There is also a case against the variable as a cure for everything. In November I ran the native Radiance engine, version 1.17.0. It is a separate engine, not the Sly image, although the names overlap. It [hit a GPU memory fault with the variable already set to 0](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-11-09-1825-27b-arms-kld.md), after 45 good requests, on a prompt of about 116K tokens. The model file was `IQ5R-S-V4`, a larger relative of the Radiance file in [my comparison of two 4-bit files](https://pd-craft.github.io/r9700/articles/one-engine-two-four-bit-files/).

That report gives neither the address nor the Linux kernel of that session, so I cannot say whether it was the same fault or a bug in that engine. What I can say is that the variable does not excuse you from watching the log.

## I dropped the fix once, because the official recipe did not have it

On October 24 I decided to rebuild my launch profile after the Sly image's official instructions. They don't mention the variable, so I left it out, and the new profile was saved without it a day later. [My settings guide](https://github.com/pd-craft/r9700/blob/main/docs/guides/vllm/settings.md) records what happened next: on November 17 I put it back.

That was a precaution. My machine was on the newer Linux kernel again, that kernel had faulted without the variable, and the variable had shown no cost.

The best evidence against needing it comes from the weeks in between. My guide says that the fault has not been seen on Sly 1.8.1 and 1.9.1, and at the end of October I ran both without the variable. The benchmarks on 1.9.1 were on the newer Linux kernel too; they are the final setup in [my 27B engine journey](https://pd-craft.github.io/r9700/articles/27b-engine-journey-on-one-r9700/).

But those runs used a different build of the model, and I did not count their boots, so they are no fair comparison either. Whether a current Sly image still needs the variable, I can't say.

The mistake was in the paperwork. The fix was one line in a file, and the reason for it was in a report somewhere else. Now the comment sits next to the line, with the date, the symptom and what was tested.

## What to run

I tested this with one vLLM build on one card. My start script for the native Radiance engine sets it too, as cheap insurance. On other hardware I would try it only if you see the same fault.

1. **Set the variable** where the server starts, and check that it arrived in the container:

   ```bash
   docker run -e HIP_FORCE_DEV_KERNARG=0 ...   # your usual options
   docker exec <container> env | grep KERNARG
   ```

2. **Watch the log and not only the health endpoint.** In my logs the fault shows up as `HSA_STATUS_ERROR_MEMORY_FAULT` with "Page not present". This waits for that line and then removes the hung container:

   ```bash
   until docker logs <container> 2>&1 | grep -q MEMORY_FAULT; do sleep 5; done
   docker rm -f <container>   # then start a new one
   ```

   My test script used the same check. The automatic removal is a suggestion that I have not run as a service. Save the log first if you want to look into the fault. If your proxy decides by the health endpoint, as llama-swap does by default, it will not do this for you.

3. **Give the client a timeout for the first token.** On this Sly server, a cold prompt of about 136K tokens took about 90 seconds to its first token, and the two hung benchmark requests lasted more than six minutes. There, a limit between 90 seconds and six minutes catches the hang without cutting off a prompt of that length.

   Do not copy it to another engine. On the same card, llama.cpp needed about seven and a half minutes just to read [a cold prompt of about 133K tokens](https://pd-craft.github.io/r9700/articles/copies-right-counts-wrong-at-131k/), so this limit would cut off a healthy request.

4. **Count clean boots before you believe a fix.** At my pooled fault rate, six clean boots in a row would push luck below 1% (derived). One clean boot proves nothing.

If your fault address starts with `0x6` while your buffers are at `0x7`, you may be looking at the same thing. If it doesn't, look elsewhere first.

## What I did not measure

- **The cause itself.** I have not seen the damaged argument block. Moving the arguments also changes the timing of every launch, so a race that needs the original timing would disappear too. Reading the block back on the GPU side would tell the two apart.
- **Stock voltage.** I did not repeat any of this without the −100 mV offset. If the undervolt causes the fault, the variable may only hide it.
- **The newer Linux kernel with the variable set, on the Sly image.** It faulted without it, and all four clean boots were on the older one.
- **A second machine or a stock image.** This is one card, one board and one community build. I cannot separate a software fault from a fault in my hardware.
- **Silent damage.** The wrong pointers I know of crashed. A wrong size or scale might only give a wrong answer, and I did not check for that.
- **What AMD says.** On October 22 I found no matching upstream issue for this fault, and my reports do not record that I filed one.

## What I take from this

- Decide how many clean boots a fix has to survive before the first test, not after the first clean boot. That would have saved me hours.
- Check the evidence again when you write it up. The pair of addresses in my own report did not survive a second look.
- The missing test is simple and I still owe it: ten boots with the variable and ten without, on the newer Linux kernel and at stock voltage.

Next in this series: [a default setting that raised tokens per second while my coding agent repeated itself](https://pd-craft.github.io/r9700/articles/faster-tokens-slower-agent-task/). It is my main suspect for those loops, not a proven cause. A related article is about [a vLLM flag that made a 35B model several times faster](https://pd-craft.github.io/r9700/articles/one-vllm-flag-moe-decode-gap/).

## How I measured

| Part | What ran |
|---|---|
| GPU | AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`), 32 GB, 32,624 MiB reported, power cap 210 W, voltage offset −100 mV and clock offset −21 MHz. The offsets are recorded in two benchmark reports of the same day, not in the log of the evening |
| Host | Ryzen 5 3600, 31 GB RAM, ROCm 10.1.0 (HIP 7.16) |
| Linux kernel | 7.0.0-38 until the test of 22:54 on October 22, then 7.0.0-34 for the last two boots without the variable and for every boot with it |
| Engine | `ghcr.io/slybase/vllm-sly-radiance:1.6.0-rocm10.1`, the Sly image: a community vLLM build for AMD cards; vLLM 0.31.0, torch 2.13.0+rocm10.1.0. The step back was 1.5.1 |
| Model | the 4-bit MXFP4 build of Qwen3.8-27B by AMD, `amd/Qwen3.8-27B-Quark-AWQ-MXFP4` at `5233554c` |
| Drafter | `syvai/Qwen3.8-27B-DFlash2-W4A16`, 7 draft tokens per step |
| Serving | window 170,000 tokens for the benchmark with the 387-second wait and 150,000 for the one with the 402-second wait; in the Sly boots of Appendix A 180,000 from 21:14 on, unless a row says otherwise. Before that the log does not record it, and the unchanged setup ran at 150,000; `fp8` KV cache, one sequence, `--gpu-memory-utilization 0.90`, prompt pieces of 2,048 tokens |
| Client | Claude Code in headless mode, up to four turns that read files from the repository; prepared prompts for the boots marked so in Appendix A |

**Counting.** The [result log](https://github.com/pd-craft/r9700/blob/main/campaigns/investigation/2026-10-22-1925-vllm-mxfp4-gpu-fault/results/results.tsv) has 20 boots of the Sly image that served requests without the variable, and 11 of them faulted. One more fault, on the fifth prepared prompt of an unchanged boot, is described in [the afternoon's report](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1643-vllm-mxfp4-atiled-fault-and-llama-swap-serving.md) but has no row in the log. Together they give the "about 12 of about 21" of the main report. Two boots of an older image without a fault are left out. So are the earlier boots of that day that my reports count, from before I tried the variable: two of four benchmark boots faulted, and three of seven boots behind the proxy.

**What the count mixes.** Many of the 21 boots carried one of the changes from the suspects table, so treat the count as a description of one evening and not as a fault probability for your machine. With the coding agent, on both Linux kernels, 10 of 18 boots faulted, 9 of them on the first request (not the same 18 boots as the first group of Figure 1); with prepared prompts it was 2 of 3. That evening I believed that the agent triggered the fault much more often, and the full log does not show it.

**Clean and not clean.** A boot counts as clean when no fault line appeared. The nine clean boots without the variable finished between one and five requests each, so some had less chance to fault than others; Appendix A gives the number. Three of them ended early on a client error. Two of those had asked for more tokens than the window allows, because vLLM refuses a request when the prompt plus the space reserved for the reply does not fit. The third is doubtful: its first request took 397 seconds, and the cause of its error is not recorded. The fault time is read every five seconds, so it is good to about that much.

**The waits.** The 387 and 402 seconds are client times from the benchmark rows, up to the moment the connection ended without a token. Both rows are stored as errors. They describe a failure: they are not among the 77 finished requests and in no average, speed or chart on this page. My report of that day says 2 faults in 84 requests; that total includes the two, and warm-ups and a short first test that have no rows. I can account for 83. The finished turns named beside the 387 seconds are the turn before it and the same two turns of an earlier run. The health endpoint was seen answering during the hangs of the proxy incident and was not polled in those two benchmark runs. The 16 minutes come from the proxy's log.

**Derived on this page:** the 16 TiB, the 6.7 GiB and its share of the weights, the chances of clean boots by luck, and the six boots; the working is in Appendix B. The seven and a half minutes for llama.cpp are 132,997 tokens at the 294 tok/s that its report gives.

**Measured, but without public result rows:** the pointer log and the fault address from it, the proxy log, the twelfth fault, the speeds per boot (printed in the report, computed from server logs that are not published) and the details of the Radiance fault.

## Sources

Every document this page is written from:

- [`2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md): the main report. The count, the suspects, the pointer log, the fix and the speeds.
- [The investigation's folder](https://github.com/pd-craft/r9700/tree/main/campaigns/investigation/2026-10-22-1925-vllm-mxfp4-gpu-fault): the result log with one row per boot, and the test scripts.
- [`2026-10-22-1643-vllm-mxfp4-atiled-fault-and-llama-swap-serving.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1643-vllm-mxfp4-atiled-fault-and-llama-swap-serving.md): the afternoon before. The proxy incident, the twelfth fault, the host-memory tier, the theories that fell, the slow workarounds.
- [`2026-10-22-1506-vllm-sly-mxfp4-dflash-170k.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1506-vllm-sly-mxfp4-dflash-170k.md) and [its rows](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-10-22-1506-vllm-sly-mxfp4-dflash-170k/results/results.jsonl): the request cut after 387 seconds and the day's fault count.
- [`2026-10-22-1406-vllm-sly-mxfp4-dflash.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1406-vllm-sly-mxfp4-dflash.md) and [its rows](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-10-22-1406-vllm-sly-mxfp4-dflash/results/results.jsonl): the benchmark run between the two, without a fault.
- [`2026-10-22-1324-vllm-sly-mxfp4-depth.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-22-1324-vllm-sly-mxfp4-depth.md) and [its rows](https://github.com/pd-craft/r9700/blob/main/campaigns/perf/2026-10-22-1324-vllm-sly-mxfp4-depth/results/results.jsonl): the other fault, the voltage offset, the power cap, the 90-second prompt and the size of the weights.
- [`2026-10-07-1745-rocm-fa-hsa-memory-fault.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/rocm-driver/2026-10-07-1745-rocm-fa-hsa-memory-fault.md): the llama.cpp fault and its addresses.
- [`2026-09-10-0100-hipfire-final-analysis.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/hipfire/2026-09-10-0100-hipfire-final-analysis.md): the hipfire hangs (section 4.1).
- [`2026-11-09-1825-27b-arms-kld.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-11-09-1825-27b-arms-kld.md): the Radiance fault with the variable set (section 10, item 12). The report does not date the fault; the [upgrade log](https://github.com/pd-craft/r9700/blob/main/stack/serve/radiance/UPGRADES.md) and the report's own dates put it between November 8 and 13.
- [`settings.md`](https://github.com/pd-craft/r9700/blob/main/docs/guides/vllm/settings.md) and [`historical.md`](https://github.com/pd-craft/r9700/blob/main/docs/guides/vllm/historical.md): when the variable was dropped and set again.
- [`2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-30-2232-vllm-redhat-sly191-d0-dflash-depth.md): the benchmark on Sly 1.9.1, its Linux kernel and its model build.
- [`2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md`](https://github.com/pd-craft/r9700/blob/main/docs/findings/quality/2026-09-02-1437-mrcr-v2-qwen38-27b-q6k.md): how fast llama.cpp read the cold prompt of about 133K tokens.
- [AMD's list of HIP environment variables](https://rocm.docs.amd.com/projects/HIP/en/latest/reference/env_variables.html), read on 2026-12-27: what the variable does and its default.

## Reproduce

The repository is [pd-craft/r9700](https://github.com/pd-craft/r9700). The test script is [`claudetest.sh`](https://github.com/pd-craft/r9700/blob/main/campaigns/investigation/2026-10-22-1925-vllm-mxfp4-gpu-fault/claudetest.sh). It is the record of what ran on my machine: the paths at its top are from that machine, and some paths in its prompts changed when the repository was reorganised, so adjust them before you use it. The two calls that matter differ in one word:

```bash
# without the variable, then with it
bash claudetest.sh without-1 sly-radiance/qwen38-mxfp4-dflash
bash claudetest.sh with-1    sly-radiance/qwen38-mxfp4-dflash HIP_FORCE_DEV_KERNARG=0
```

The server profile it names is kept under [`stack/serve/vllm/retired/profiles/sly-radiance/`](https://github.com/pd-craft/r9700/tree/main/stack/serve/vllm/retired/profiles/sly-radiance). That copy now sets the variable to 0 itself, so for a boot without it you have to remove that line. It has also changed since in other ways; the serving options of the night are in the main report.

## Appendix A: every boot of the evening

One row per line of the result log, October 22 to 23. "Turn 1" is the first request the agent made. "Finished" counts the requests that completed before the test ended or failed. Times are when the test ended. The log does not record the voltage offset.

<!-- ledger: 60 -->
| Time | What was different | Variable | Finished | Result |
|---|---|---|---:|---|
| 19:41 | older image `stilldeadcode/vllm-radiance:0.9.3`, no drafter, prepared prompts | default | 5 | no fault |
| 19:51 | the same through the proxy | default | 5 | no fault |
| 19:57 | nothing, prepared prompts | default | 5 | no fault |
| 20:05 | nothing | default | 0 | fault on turn 1 |
| 20:13 | nothing | default | 0 | fault on turn 1 |
| 20:24 | no drafter, padded output, pieces of 4,096 tokens | default | 1 | no fault, first request took 397 s, client error on turn 2 |
| 20:58 | extra logging of piece sizes, window of 160,000 tokens | default | 3 | no fault, turn 4 over the token limit |
| 21:14 | through the proxy, prepared prompts | default | 0 | fault on prompt 1 |
| 21:39 | image 1.5.1 | default | 4 | no fault |
| 21:44 | image 1.5.1 | default | 0 | fault on turn 1 |
| 21:48 | window of 120,000 tokens | default | 0 | fault on turn 1 |
| 22:01 | inputs padded by 256 rows | default | 0 | fault on turn 1 |
| 22:05 | inputs and output padded by 256 rows | default | 0 | fault on turn 1 |
| 22:08 | first pointer log | default | – | server did not boot |
| 22:13 | pointer log, one turn | default | 1 | no fault |
| 22:18 | pointer log, two turns | default | 2 | no fault |
| 22:21 | pointer log, two turns | default | 0 | fault on turn 1 |
| 22:31 | a replayed request first, new boot on a fault | default | 0 | fault on turn 1 |
| 22:38 | prompt work through the generation routine, two turns | default | 2 | no fault |
| 22:47 | the same, four turns | default | 4 | no fault |
| 22:54 | the same, four turns | default | 3 | fault on turn 4, in the generation routine |
| 23:46 | older Linux kernel | default | 3 | no fault, turn 4 over the token limit |
| 23:49 | older Linux kernel | default | 0 | fault on turn 1 |
| 00:03 | older Linux kernel | 0 | 4 | no fault |
| 00:11 | older Linux kernel | 0 | 4 | no fault |
| 00:20 | older Linux kernel | 0 | 4 | no fault |
| 00:20 | older Linux kernel, through the proxy | 0 | 0 | no connection to the server, not counted |
| 00:27 | older Linux kernel, through the proxy, prepared prompts | 0 | 5 | no fault |

In the runs that faulted on turn 1, the fault line was found 5 to 25 seconds into the request.

## Appendix B: the arithmetic

**The addresses.** My report gives the address that faulted, `0x6c94bc6a2000`, and the address of the weight that was being read, `0x7c930da00000`.

```text
2^44 bytes                                 = 16 TiB
0x6c94bc6a2000 + 2^44 - 0x7c930da00000     = 7,227,449,344 bytes = 6.7 GiB
0x6c94bc6a2000 XOR 0x7c930da00000          = 13 bits differ, bit 44 is one of them
```

If the only damage were a cleared bit 44, the second line would be an offset inside one weight matrix. That matrix would then have to be at least 6.7 GiB long, about half of the 13.7 GiB that the model's weights take without the drafter. I have not checked the size of the largest matrix. The report may name the wrong weight address, for example that of the same matrix in another layer, or the explanation may be wrong. The server log of that boot would settle it, and it has not been checked for this article. Until then, this is an open question and not a corrected number.

**Luck, same Linux kernel and same agent.** Without the variable, one of two boots was clean. Taking that as an even chance, three clean boots in a row: 0.5³ = 12.5%, one in eight.

**Luck, all boots pooled.** The chance of a clean boot without the variable is taken as 9 of 21, or 0.43. Three in a row: about 8%. Four, with the boot on prepared prompts included: about 3%, the figure in my report. Six: 0.6%.

## Glossary

- **GPU memory fault:** the GPU tried to read or write an address it may not use. ROCm logs it as `HSA_STATUS_ERROR_MEMORY_FAULT`.
- **Kernel** has two meanings here. In "Linux kernel" it is the operating system core with the GPU driver. In the name of the variable it is a program that runs on the GPU; the text calls that a routine.
- **Kernel arguments:** the small block of sizes, settings and pointers that a GPU routine receives with each launch.
- **HIP and ROCm:** AMD's GPU programming interface and the software stack around it.
- **Drafter:** a small second model that proposes several tokens, which the big model checks in one step.
- **Sly:** short for `ghcr.io/slybase/vllm-sly-radiance`, the community vLLM image for AMD cards used for every vLLM boot counted here.
- **Radiance:** the native engine `stilldeadcode/radiance`, by another developer. It is not vLLM.
- **MXFP4:** a 4-bit floating-point format for model weights.
- **Proxy:** here llama-swap, a program that starts model servers on demand and forwards requests to them.

## Corrections

No correction to this page yet.

**OPEN CONFLICT (2026-12-27):** [the main report](https://github.com/pd-craft/r9700/blob/main/docs/findings/vllm/2026-10-23-0023-vllm-gpu-fault-solved-hip-kernarg.md) says that a valid pointer lost bit 44, and the two addresses it prints do not show that. Appendix B has the details.

## Disclosure

I bought the card myself and have no affiliation with AMD, the vLLM, llama.cpp, hipfire or Radiance projects, the image maintainers or any model publisher. The measurements, the analysis and the conclusions are mine. An LLM agent drafted this text from my own measurement reports; I edit it and I own every claim in it. The reports named above and the result log are in the public repository. The numbers listed under "Measured, but without public result rows" in How I measured have no public row.
