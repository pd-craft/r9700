| prompt size (tokens) | llama.cpp — reading the prompt (time to the first token) (s) | vllm-radiance — reading the prompt (time to the first token) (s) |
|---|--:|--:|
| 8K | 11.7 | 6.6 |
| 20K | 24.0 | 24.9 |
| 40K | 51.6 | 52.1 |
| 100K | 158.6 | 148.1 |

Statistic: mean of 3 rows (kind=request).

| prompt size (tokens) | llama.cpp — writing the reply (s) | vllm-radiance — writing the reply (s) |
|---|--:|--:|
| 8K | 3.8 | 6.1 |
| 20K | 4.5 | 5.9 |
| 40K | 5.2 | 5.0 |
| 100K | 7.2 | 5.8 |

Statistic: derived: total_s − ttft_s per row; mean of 3 rows (kind=request).

| derived / annotated | series | x | printed | provenance |
|---|---|---|---|---|
| total (total) | llama.cpp | 8K | 15.5 s | measured |
| total (total) | llama.cpp | 20K | 28.4 s | measured |
| total (total) | llama.cpp | 40K | 56.7 s | measured |
| total (total) | llama.cpp | 100K | 165.8 s | measured |
| total (total) | vllm-radiance | 8K | 12.6 s | measured |
| total (total) | vllm-radiance | 20K | 30.8 s | measured |
| total (total) | vllm-radiance | 40K | 57.2 s | measured |
| total (total) | vllm-radiance | 100K | 153.9 s | measured |
