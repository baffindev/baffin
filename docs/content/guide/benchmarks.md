+++
title = "Benchmarks"
weight = 5
summary = "Head-to-head comparison against Hugo v0.170.1 at 1,000 and 10,000 pages."
+++

Measured on Linux x86-64 (16 logical CPUs) using `benchmarks/compare_hugo.sh` and `benchmarks/gen_site.py`. Both generators received identical TOML front matter, Markdown posts (dated `2000–2025` so Hugo builds every page), shared `base` + `nav` partial + `index`/`list`/`single` templates, pagination (`20`), `tags` taxonomy, RSS, sitemap, and 200 static files.

- **Binary size:** Baffin **2.7 MB** (stripped) vs Hugo **90 MB** (**33x smaller**)
- **Output HTML count:** 1,201 vs 1,214 (1k) and 12,001 vs 12,014 (10k)

## 10,000 Pages (+ 200 Static Files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink, 5 runs) | **207.2 ms** · 108.1 MiB | 1,354.2 ms · 1,019.1 MiB | **6.5x** | **9.4x less** |
| Cold build (`--copy-static`, 5 runs) | **207.4 ms** · 107.0 MiB | 1,354.2 ms · 1,019.1 MiB | **6.5x** | **9.5x less** |
| Warm no-op build | **77.2 ms** · 36.1 MiB | 1,233.9 ms · 1,002.9 MiB | **16.0x** | **27.8x less** |
| Single-post edit | **149.4 ms** · 102.0 MiB | 1,224.1 ms · 1,060.1 MiB | **8.2x** | **10.4x less** |
| Single-partial edit | **159.7 ms** · 105.0 MiB | 1,179.0 ms · 1,046.9 MiB | **7.4x** | **10.0x less** |

## 1,000 Pages (+ 200 Static Files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink, 5 runs) | **28.6 ms** · 17.1 MiB | 158.3 ms · 181.8 MiB | **5.5x** | **10.6x less** |
| Cold build (`--copy-static`, 5 runs) | **29.2 ms** · 17.1 MiB | 158.3 ms · 181.8 MiB | **5.4x** | **10.6x less** |
| Warm no-op build | **11.5 ms** · 11.7 MiB | 161.6 ms · 185.3 MiB | **14.1x** | **15.8x less** |
| Single-post edit | **19.2 ms** · 16.7 MiB | 172.1 ms · 184.7 MiB | **9.0x** | **11.1x less** |
| Single-partial edit | **20.8 ms** · 16.7 MiB | 153.7 ms · 184.7 MiB | **7.4x** | **11.1x less** |

## Reproducing

```sh
bash benchmarks/compare_hugo.sh
```
