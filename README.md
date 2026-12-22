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

- **Binary size:** **2.7 MB** (Baffin stripped) vs **90 MB** (Hugo) — **33× smaller**

### 10,000 pages (+ 200 static files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink, `hyperfine` 5 runs) | **207.2 ms** · 108.1 MiB | 1,354.2 ms · 1,019.1 MiB | **6.5×** | **9.4× less** |
| Cold build (`--copy-static`, `hyperfine` 5 runs) | **207.4 ms** · 107.0 MiB | 1,354.2 ms · 1,019.1 MiB | **6.5×** | **9.5× less** |
| Warm no-op build | **77.2 ms** · 36.1 MiB | 1,233.9 ms · 1,002.9 MiB | **16.0×** | **27.8× less** |
| Single-post edit | **149.4 ms** · 102.0 MiB | 1,224.1 ms · 1,060.1 MiB | **8.2×** | **10.4× less** |
| Single-partial edit | **159.7 ms** · 105.0 MiB | 1,179.0 ms · 1,046.9 MiB | **7.4×** | **10.0× less** |

### 1,000 pages (+ 200 static files)

| Workload | Baffin | Hugo v0.170.1 | Speedup | Memory |
| --- | ---: | ---: | ---: | ---: |
| Cold build (hardlink, `hyperfine` 5 runs) | **28.6 ms** · 17.1 MiB | 158.3 ms · 181.8 MiB | **5.5×** | **10.6× less** |
| Cold build (`--copy-static`, `hyperfine` 5 runs) | **29.2 ms** · 17.1 MiB | 158.3 ms · 181.8 MiB | **5.4×** | **10.6× less** |
| Warm no-op build | **11.5 ms** · 11.7 MiB | 161.6 ms · 185.3 MiB | **14.1×** | **15.8× less** |
| Single-post edit | **19.2 ms** · 16.7 MiB | 172.1 ms · 184.7 MiB | **9.0×** | **11.1× less** |
| Single-partial edit | **20.8 ms** · 16.7 MiB | 153.7 ms · 184.7 MiB | **7.4×** | **11.1× less** |

## Documentation

Full documentation lives in [`docs/`](docs/) and is built with Baffin itself.

## License

Baffin is available under the [MIT License](LICENSE).
