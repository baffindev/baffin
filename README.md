<p align="center">
  <img src="docs/static/logo.svg" width="96" height="96" alt="Baffin logo">
</p>

<h1 align="center">Baffin</h1>

<p align="center">
  A static site generator written in <a href="https://baflang.dev">Baf</a> that beats Hugo on speed, memory, and simplicity.
</p>

<p align="center">
  <a href="https://baffindev.github.io/baffin/">Docs</a> &middot;
  <a href="#install">Install</a> &middot;
  <a href="#quick-start">Quick Start</a> &middot;
  <a href="#benchmarks">Benchmarks</a>
</p>

---

## Install

Install the latest prebuilt Linux binary (`x86_64` / `aarch64`) into `~/.local/bin/baffin`:

```sh
curl -fsSL https://baffindev.github.io/baffin/install.sh | sh
```

Or build from source with [Baf](https://baflang.dev):

```sh
git clone https://github.com/baffindev/baffin.git
cd baffin
baf build . --optimized --strip -o baffin
```

## Quick Start

```sh
baffin init my-site
cd my-site
baffin serve   # http://127.0.0.1:1313 with WebSocket live reload
baffin build   # outputs to public/
```

## Five Concepts Total

1. **One optional config file (`baffin.toml`):** sensible defaults mean a site builds even without it.
2. **Four folders:** `content/`, `templates/`, `static/`, and optional `data/`. Directory paths are URLs and sections.
3. **One template rule:** front-matter `template` wins; otherwise walk up `templates/<section>/<kind>.html` to `templates/<kind>.html`. Layouts and partials use explicit Twig-like `{% extends %}`, `{% block %}`, `{{ parent() }}`, and `{% include %}`.
4. **TOML front matter (`+++`):** zero-alloc flat-KV fast path with `std/encoding/toml` fallback.
5. **Four CLI commands:** `init`, `build`, `serve`, `clean`.

## Benchmarks

Measured against **Hugo v0.170.1** on Linux x86-64 (16 logical CPUs) with matching TOML front matter, Markdown posts (2000–2025 dates), `base`/`nav`/`index`/`list`/`single` templates, pagination (`20`), `tags` taxonomy, RSS, sitemap, and 200 static files ([benchmarks/compare_hugo.sh](benchmarks/compare_hugo.sh)):

Baffin was built with Baf 0.0.11. Figures are medians of three runs of the script; each run averages five cold builds and times each warm and edit build once.

- **Binary size:** **2.7 MB** (Baffin stripped) vs **90 MB** (Hugo) — **33× smaller**

### 10,000 pages (+ 200 static files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink) | **191.6 ms** · 107.5 MiB | 1,305.5 ms · 1,026.7 MiB | **6.8×** | **9.6× less** |
| Cold build (`--copy-static`) | **192.7 ms** · 107.4 MiB | 1,305.5 ms · 1,026.7 MiB | **6.8×** | **9.6× less** |
| Warm no-op build | **54.0 ms** · 35.9 MiB | 1,371.1 ms · 999.3 MiB | **25.4×** | **27.8× less** |
| Single-post edit | **151.3 ms** · 102.2 MiB | 1,263.6 ms · 1,016.4 MiB | **8.4×** | **9.9× less** |
| Single-partial edit | **158.5 ms** · 105.4 MiB | 1,241.7 ms · 1,045.4 MiB | **7.8×** | **9.9× less** |

### 1,000 pages (+ 200 static files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink) | **21.8 ms** · 17.3 MiB | 156.4 ms · 181.6 MiB | **7.2×** | **10.5× less** |
| Cold build (`--copy-static`) | **22.6 ms** · 17.2 MiB | 156.4 ms · 181.6 MiB | **6.9×** | **10.6× less** |
| Warm no-op build | **7.6 ms** · 12.0 MiB | 148.2 ms · 180.0 MiB | **19.5×** | **15.0× less** |
| Single-post edit | **14.2 ms** · 16.5 MiB | 143.7 ms · 175.0 MiB | **10.1×** | **10.6× less** |
| Single-partial edit | **15.0 ms** · 16.9 MiB | 145.9 ms · 180.5 MiB | **9.7×** | **10.7× less** |

## Documentation

Full documentation lives in [`docs/`](docs/) and is built with Baffin itself.

## License

Baffin is available under the [MIT License](LICENSE).
