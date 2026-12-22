+++
title = "Configuration"
weight = 4
summary = "All baffin.toml options, defaults, static modes, and incremental caching."
+++

## `baffin.toml`

Every field is optional. The values below show the defaults:

```toml
title = "Baffin Site"
base_url = ""
description = ""
language = "en"
content = "content"
templates = "templates"
static = "static"
data = "data"
out = "public"
taxonomies = ["tags"]
paginate = 20
static_mode = "hardlink" # "hardlink" | "copy"
rss = true
sitemap = true
```

## Static Assets

By default, Baffin hardlinks files from `static/` into `public/` (`O(1)`, zero bytes copied) and automatically falls back to buffered copy across filesystems. Pass `--copy-static` or set `static_mode = "copy"` if your deployment mutates files in `public/` in place.

Use `asset_url` in templates to append a content hash query string for cache busting:

```html
<link rel="stylesheet" href="{{ "style.css" | asset_url }}">
```

## Incremental Cache

Baffin stores a compact binary manifest at `.baffin/cache.bin`:

- **No changes:** walk + stat only; 0 Markdown parses, 0 renders, 0 writes.
- **Touched file (same bytes):** hash check skips Markdown parsing.
- **Single post edited:** only that post is re-parsed, and only changed output files are written.
- **Partial/template edited:** templates re-compile and re-render using cached HTML bodies (0 Markdown re-parses).
- **Deleted post:** stale output files (and orphaned taxonomy pages) are pruned automatically.
