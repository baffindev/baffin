+++
title = "Templates"
weight = 2
summary = "Explicit Twig-like inheritance compiled to pointer-free bytecode with zero reflection."
+++

## Lookup Rule

Baffin replaces Hugo's ~100-rule lookup table with three lines:

1. Explicit `template = "custom.html"` in front matter wins.
2. For `/`, check `templates/index.html`, then `templates/list.html`.
3. Otherwise walk up the section path checking `templates/<section>/<kind>.html` (`single.html` or `list.html`), falling back to `templates/<kind>.html`.

## Inheritance and Includes

Templates use Baf's `std/html/template` with contextual HTML5 auto-escaping:

```html
{% extends "base.html" %}
{% block title %}{{ parent() }} — Blog{% endblock %}
{% block main %}
  {% include "partials/nav.html" %}
  <article>
    <h1>{{ .title }}</h1>
    {{ .content }}
  </article>
{% endblock %}
```

## Context Fields

### Single Pages (`single.html`)

| Field | Type | Notes |
| --- | --- | --- |
| `.title`, `.date`, `.updated` | `str` | From front matter or filename/heading fallback |
| `.slug`, `.url`, `.permalink`, `.section` | `str` | Routing metadata |
| `.summary`, `.description` | `str` | Explicit, `<!--more-->`, or first paragraph |
| `.content` | `HTML` | Rendered Markdown (safe unescaped HTML) |
| `.tags`, `.categories` | `[]str` | Built-in taxonomy lists |
| `.headings` | `[]Heading` | Extracted headings (`.level`, `.text`, `.id`) |
| `.word_count`, `.reading_time` | `i64` | Computed during Markdown rendering |
| `.prev`, `.next` | `*PageLink` | Adjacent pages in the same section |
| `.params` | `Value` | Extra front-matter keys |
| `.site` | `SiteCtx` | `.title`, `.base_url`, `.description`, `.language`, `.data`, `.sections`, `.tags`, `.year` |

### List Pages (`index.html`, `list.html`)

List templates expose `.title`, `.url`, `.permalink`, `.section`, `.description`, `.content`, `.pages` (`[]PageLink`), `.pagination` (`.page`, `.total_pages`, `.prev_url`, `.next_url`, `.has_prev`, `.has_next`), `.kind`, `.params`, and `.site`.

## Built-in Filters

- Standard template filters: `raw`, `upper`, `lower`, `trim`, `length`, `default`, `escape`, `url_encode`
- Baffin filters: `slug`, `date_human`, `date_rfc3339`, `abs_url`, `asset_url`, `reading_label`
