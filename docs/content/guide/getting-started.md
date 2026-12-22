+++
title = "Getting Started"
weight = 1
summary = "Install Baffin, initialize a site, run the live-reload dev server, and build to public/."
+++

## Install

Install the latest prebuilt Linux binary (`x86_64` or `aarch64`) to `~/.local/bin/baffin`:

```sh
curl -fsSL https://baffindev.github.io/baffin/install.sh | sh
```

Check the installed version:

```sh
baffin version
```

To build from source with [Baf](https://baflang.dev):

```sh
git clone https://github.com/baffindev/baffin.git
cd baffin
baf build . --optimized --strip -o baffin
```

## Create a Site

```sh
baffin init my-site
cd my-site
baffin serve
```

Open `http://127.0.0.1:1313`. Pages are served directly from memory with WebSocket live reload — CSS edits hot-swap without resetting scroll position.

## Directory Layout

Every site uses up to four folders:

```text
baffin.toml          # Optional site configuration
content/             # Markdown files — path IS the URL and section
templates/           # Twig-like HTML templates
static/              # Mirrored to public/ (hardlinked by default)
data/                # Optional .toml / .json global data
```

- `content/index.md` renders `/`
- `content/blog/index.md` renders `/blog/` (optional — any directory creates a section automatically)
- `content/blog/hello.md` renders `/blog/hello/`
- `content/blog/2026-01-05-hello.md` extracts `date = "2026-01-05"` automatically when omitted from front matter
- Non-`.md` files inside `content/` are published verbatim at their matching path

## CLI Commands

| Command | Purpose |
| --- | --- |
| `baffin init [dir]` | Scaffold a minimal starter site |
| `baffin build [dir]` | Build site incrementally into `public/` |
| `baffin serve [dir]` | Serve from memory with WebSocket live reload |
| `baffin clean [dir]` | Delete `public/` and `.baffin/` |
| `baffin version` | Print Baffin version |

Common flags for `build` and `serve`:

- `--drafts` — include pages with `draft = true`
- `--base-url <url>` — override `base_url` from `baffin.toml`
- `--clean` — wipe `public/` before building
- `--copy-static` — copy static assets instead of hardlinking
- `--search-index` — emit `search.json`
- `--stats` — print per-phase build timings
- `--workers <n>` — override worker count (defaults to detected CPUs)
- `--port <n>` — dev server port (default `1313`)
- `--write-disk` — also write `public/` during `serve`
