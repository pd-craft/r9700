# stack/: what installs, builds and serves the models

| Path | Content |
|---|---|
| `install/` | ROCm install (`install.sh`) and upgrade scripts |
| `gpu/` | GPU tools: VRAM and power sampler, live monitor, `gpu_exclusive.sh` (free-memory check before a run) |
| [`llamacpp/`](llamacpp/README.md) | llama.cpp builds for Vulkan and ROCm |
| [`llama-swap/`](llama-swap/README.md) | llama-swap configuration, generated from `models.yaml` |
| [`serve/vllm/`](serve/vllm/README.md) | vLLM container launcher, profiles, chat templates, [upgrade log](serve/vllm/UPGRADES.md) |
| `serve/radiance/` | Native Radiance launcher and starters, [upgrade log](serve/radiance/UPGRADES.md) |
| `serve/llamacpp/`, `serve/ollama/` | llama.cpp and Ollama launchers |

`serve/images.conf` pins the container images. `serve/27b.conf` holds the shared settings of the 27B starters.
`serve/install.sh <dir>` links the starters into a directory of your choice, for example `~/.local/bin`.

Model paths default to the author's machine; set `MODEL`, `MODEL_DIR` or `MODELS_DIR` to your own. Builds, caches and
server state go to git-ignored `var/` directories.
