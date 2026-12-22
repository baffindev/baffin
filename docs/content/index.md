+++
title = "Baffin"
description = "Fast, simple static site generator written in Baf."
+++

## Five Concepts, Nothing Else

1. **One optional config file (`baffin.toml`):** works out of the box with defaults even if omitted.
2. **Four directories:** `content/`, `templates/`, `static/`, and optional `data/`.
3. **One template rule:** front-matter `template` wins, otherwise walk up `templates/<section>/<kind>.html` to `templates/<kind>.html`.
4. **TOML front matter (`+++`):** zero-alloc flat-KV fast path with full `std/encoding/toml` fallback.
5. **Four CLI commands:** `init`, `build`, `serve`, `clean`.
