| pair | difference — difference in KL, nats per token |
|---|--:|
| full vs 4-bit output layer | −0.00451 (−0.00578, −0.00325) |
| KV 16 vs 8-bit, Q4_K_XL | +0.00087 (+0.00015, +0.00176) |
| KV 16 vs 8-bit, Q6_K | −0.00003 (−0.00031, +0.00031) |
| drafter loaded vs none | +0.00312 (−0.00017, +0.00651) |
| Radiance 1.11 vs 1.17 | +0.00231 (−0.00072, +0.00541) |
| Sly 1.8.1 vs 1.11.0 | +0.00243 (−0.00330, +0.00884) |

Statistic: mean of 1 rows; interval `ci95_nats.0`–`ci95_nats.1` of the row (kind=kld_forced_diff).
