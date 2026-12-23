+++
title = "Benchmarks"
weight = 5
summary = "Head-to-head comparison against Hugo v0.170.1 at 1,000 and 10,000 pages."
+++

Measured on Linux x86-64 (16 logical CPUs) using `benchmarks/compare_hugo.sh` and `benchmarks/gen_site.py`. Both generators received identical TOML front matter, Markdown posts (dated `2000–2025` so Hugo builds every page), shared `base` + `nav` partial + `index`/`list`/`single` templates, pagination (`20`), `tags` taxonomy, RSS, sitemap, and 200 static files.

Baffin was built with Baf 0.0.11. Figures are medians of three runs of the script; each run averages five cold builds and times each warm and edit build once.

- **Binary size:** Baffin **2.7 MB** (stripped) vs Hugo **90 MB** (**33x smaller**)
- **Output HTML count:** 1,201 vs 1,214 (1k) and 12,001 vs 12,014 (10k)

## 10,000 Pages (+ 200 Static Files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink) | **191.6 ms** · 107.5 MiB | 1,305.5 ms · 1,026.7 MiB | **6.8x** | **9.6x less** |
| Cold build (`--copy-static`) | **192.7 ms** · 107.4 MiB | 1,305.5 ms · 1,026.7 MiB | **6.8x** | **9.6x less** |
| Warm no-op build | **54.0 ms** · 35.9 MiB | 1,371.1 ms · 999.3 MiB | **25.4x** | **27.8x less** |
| Single-post edit | **151.3 ms** · 102.2 MiB | 1,263.6 ms · 1,016.4 MiB | **8.4x** | **9.9x less** |
| Single-partial edit | **158.5 ms** · 105.4 MiB | 1,241.7 ms · 1,045.4 MiB | **7.8x** | **9.9x less** |

## 1,000 Pages (+ 200 Static Files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink) | **21.8 ms** · 17.3 MiB | 156.4 ms · 181.6 MiB | **7.2x** | **10.5x less** |
| Cold build (`--copy-static`) | **22.6 ms** · 17.2 MiB | 156.4 ms · 181.6 MiB | **6.9x** | **10.6x less** |
| Warm no-op build | **7.6 ms** · 12.0 MiB | 148.2 ms · 180.0 MiB | **19.5x** | **15.0x less** |
| Single-post edit | **14.2 ms** · 16.5 MiB | 143.7 ms · 175.0 MiB | **10.1x** | **10.6x less** |
| Single-partial edit | **15.0 ms** · 16.9 MiB | 145.9 ms · 180.5 MiB | **9.7x** | **10.7x less** |

## Reproducing

```sh
bash benchmarks/compare_hugo.sh
```
