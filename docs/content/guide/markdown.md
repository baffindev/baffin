+++
title = "Markdown & Front Matter"
weight = 3
summary = "TOML front matter fast path and single-pass CommonMark + GFM rendering."
+++

## TOML Front Matter

Front matter is optional and delimited by `+++` lines:

```toml
+++
title = "Hello World"
date = 2026-01-05
tags = ["baf", "ssg"]
draft = false
weight = 1
author = "Travis" # lands in .params.author
+++
```

Flat key/value lines (`"strings"`, `'literals'`, booleans, integers, dates, and flat string arrays) run through a zero-allocation fast path. Complex TOML (escapes, multiline strings, `[tables]`, inline tables, floats) falls back automatically to `std/encoding/toml`.

## Supported Markdown

Baffin compiles Markdown directly to HTML without allocating a heap AST:

- ATX headings (`#`–`######`) and setext headings (`===`, `---`) with deduplicated anchor IDs, or [your own](#heading-ids)
- Fenced code blocks (`` ``` `` / `~~~`) with `language-*` class and optional [titles](#code-titles), and indented code blocks
- Blockquotes (nested), thematic breaks, tight/loose ordered & unordered lists
- GFM pipe tables with column alignment (`:---`, `:---:`, `---:`)
- GFM task lists (`- [x]`, `- [ ]`) and strikethrough (`~~deleted~~`)
- Inline links, images, reference-style links/images, autolinks, and bare `http(s)://` URLs
- Emphasis (`*`, `_`), strong (`**`, `__`), inline code spans, backslash escapes, raw HTML blocks
- `<!--more-->` marker for explicit summaries
- Automatic word count and reading time calculation

Unsafe link schemes (such as `javascript:`) are stripped automatically.

## Custom Heading IDs {#heading-ids}

Heading anchors are generated from the heading text. End a heading with `{#id}` to choose the anchor yourself, so links keep working when the text changes:

```markdown
## Getting Started & CLI {#getting-started}
```

The ID needs a space before it and may contain letters, digits, `-`, `_`, `.`, and `:`. It is also used for `.id` in `.headings`. Generated IDs never reuse one you set, but Baffin does not check your own IDs for duplicates.

## Code Block Titles {#code-titles}

Add `title="..."` after the language to put a title above a code block:

````markdown
```baf title="main.baf"
fn main() void {}
```
````

This wraps the block so you can style it:

```html title="Output"
<div class="code-block">
<div class="code-header"><span>main.baf</span></div>
<pre><code class="language-baf">fn main() void {}
</code></pre>
</div>
```

Blocks without a title are not wrapped.

## Raw HTML

Raw HTML blocks end at the first blank line, and Markdown resumes after it. As in CommonMark, `<pre>`, `<script>`, `<style>`, and `<textarea>` blocks are the exception: they continue through blank lines to the closing tag.
