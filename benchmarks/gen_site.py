#!/usr/bin/env python3
"""Generate matching Baffin and Hugo synthetic sites for benchmarking."""
import argparse
import os
import shutil

TAGS = ["baf", "systems", "compilers", "web", "ssg", "linux", "perf", "design", "notes", "tools"]

BODY_TEMPLATE = """Welcome to post {i}. This article covers **fast builds**, *simple tooling*, and `zero-reflection` templates in practical detail.

## Overview

Modern static sites spend too much time allocating AST nodes and walking complex template lookup chains. Read more at [Baf](https://baflang.dev).

- Flat, pointer-free byte buffers
- Parallel directory traversal
- Hardlinked static assets

## Example

```baf
fn render_page(idx i64) str {{
\treturn "page-" + str(idx)
}}
```

### Summary

When `a < b && c > d`, keeping hot paths simple beats clever abstractions every time.
"""

def write_file(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def write_posts_and_static(root: str, pages: int, static_count: int, index_name: str) -> None:
    write_file(
        os.path.join(root, f"content/{index_name}"),
        '+++\ntitle = "Bench Home"\n+++\n\nBenchmark landing page.\n',
    )
    write_file(os.path.join(root, "static/style.css"), "body { font-family: sans-serif; }\n")
    for i in range(pages):
        # Keep all dates strictly in the past (2000..2025) so Hugo builds every post.
        y = 2000 + ((i // 336) % 26)
        m = 1 + ((i // 28) % 12)
        d = 1 + (i % 28)
        t1 = TAGS[i % len(TAGS)]
        t2 = TAGS[(i + 3) % len(TAGS)]
        fm = f'+++\ntitle = "Post {i}"\ndate = {y:04d}-{m:02d}-{d:02d}\ntags = ["{t1}", "{t2}"]\n+++\n\n'
        write_file(os.path.join(root, f"content/blog/post-{i:05d}.md"), fm + BODY_TEMPLATE.format(i=i))

    for i in range(static_count):
        p = os.path.join(root, f"static/assets/a-{i:04d}.bin")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b"x" * 1024)

def gen_baffin(root: str, pages: int, static_count: int) -> None:
    write_file(
        os.path.join(root, "baffin.toml"),
        'title = "Bench Site"\nbase_url = "https://example.com"\ndescription = "Synthetic SSG benchmark"\npaginate = 20\n',
    )
    write_file(
        os.path.join(root, "templates/base.html"),
        """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{% block title %}{{ .title }} — {{ .site.title }}{% endblock %}</title>
  <link rel="stylesheet" href="{{ "style.css" | asset_url }}">
</head>
<body>
  {% include "partials/nav.html" %}
  <main>{% block main %}{% endblock %}</main>
  <footer>{{ .site.title }}</footer>
</body>
</html>
""",
    )
    write_file(
        os.path.join(root, "templates/partials/nav.html"),
        '<nav><a href="/">Home</a> <a href="/blog/">Blog</a> <a href="/tags/">Tags</a></nav>\n',
    )
    write_file(
        os.path.join(root, "templates/index.html"),
        """{% extends "base.html" %}
{% block main %}
<h1>{{ .title }}</h1>
{{ .content }}
<ul>
{% for _, p in .pages %}<li><a href="{{ p.url }}">{{ p.title }}</a> <small>{{ p.date }}</small></li>{% endfor %}
</ul>
{% endblock %}
""",
    )
    write_file(
        os.path.join(root, "templates/list.html"),
        """{% extends "base.html" %}
{% block main %}
<h1>{{ .title }}</h1>
<ul>
{% for _, p in .pages %}<li><a href="{{ p.url }}">{{ p.title }}</a> <small>{{ p.date }}</small></li>{% endfor %}
</ul>
{% if .pagination.has_prev %}<a href="{{ .pagination.prev_url }}">Prev</a>{% endif %}
{% if .pagination.has_next %}<a href="{{ .pagination.next_url }}">Next</a>{% endif %}
{% endblock %}
""",
    )
    write_file(
        os.path.join(root, "templates/single.html"),
        """{% extends "base.html" %}
{% block main %}
<article>
<h1>{{ .title }}</h1>
<p>{{ .date | date_human }} &middot; {{ .reading_time | reading_label }}</p>
{{ .content }}
<p>{% for _, t in .tags %}<a href="/tags/{{ t | slug }}/">#{{ t }}</a> {% endfor %}</p>
</article>
{% endblock %}
""",
    )
    write_posts_and_static(root, pages, static_count, "index.md")

def gen_hugo(root: str, pages: int, static_count: int) -> None:
    write_file(
        os.path.join(root, "hugo.toml"),
        'title = "Bench Site"\nbaseURL = "https://example.com"\nlanguageCode = "en"\n'
        '[pagination]\npagerSize = 20\n'
        '[taxonomies]\ntag = "tags"\n'
        '[params]\ndescription = "Synthetic SSG benchmark"\n',
    )
    write_file(
        os.path.join(root, "layouts/_default/baseof.html"),
        """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{{ block "title" . }}{{ .Title }} — {{ .Site.Title }}{{ end }}</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  {{ partial "nav.html" . }}
  <main>{{ block "main" . }}{{ end }}</main>
  <footer>{{ .Site.Title }}</footer>
</body>
</html>
""",
    )
    write_file(
        os.path.join(root, "layouts/partials/nav.html"),
        '<nav><a href="/">Home</a> <a href="/blog/">Blog</a> <a href="/tags/">Tags</a></nav>\n',
    )
    write_file(
        os.path.join(root, "layouts/index.html"),
        """{{ define "main" }}
<h1>{{ .Title }}</h1>
{{ .Content }}
<ul>
{{ range (.Paginate .Site.RegularPages).Pages }}<li><a href="{{ .RelPermalink }}">{{ .Title }}</a> <small>{{ .Date.Format "2006-01-02" }}</small></li>{{ end }}
</ul>
{{ end }}
""",
    )
    write_file(
        os.path.join(root, "layouts/_default/list.html"),
        """{{ define "main" }}
<h1>{{ .Title }}</h1>
<ul>
{{ $p := .Paginate .Pages }}
{{ range $p.Pages }}<li><a href="{{ .RelPermalink }}">{{ .Title }}</a> <small>{{ .Date.Format "2006-01-02" }}</small></li>{{ end }}
</ul>
{{ if $p.HasPrev }}<a href="{{ $p.Prev.URL }}">Prev</a>{{ end }}
{{ if $p.HasNext }}<a href="{{ $p.Next.URL }}">Next</a>{{ end }}
{{ end }}
""",
    )
    write_file(
        os.path.join(root, "layouts/_default/single.html"),
        """{{ define "main" }}
<article>
<h1>{{ .Title }}</h1>
<p>{{ .Date.Format "Jan 2, 2006" }} &middot; {{ .ReadingTime }} min read</p>
{{ .Content }}
<p>{{ range .Params.tags }}<a href="/tags/{{ . | urlize }}/">#{{ . }}</a> {{ end }}</p>
</article>
{{ end }}
""",
    )
    write_posts_and_static(root, pages, static_count, "_index.md")

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--engine", choices=["baffin", "hugo"], default="baffin")
    ap.add_argument("--pages", type=int, default=1000)
    ap.add_argument("--static", type=int, default=200)
    args = ap.parse_args()
    if os.path.exists(args.out):
        shutil.rmtree(args.out)
    if args.engine == "baffin":
        gen_baffin(args.out, args.pages, args.static)
    else:
        gen_hugo(args.out, args.pages, args.static)
    print(f"generated {args.engine} site: {args.pages} pages + {args.static} static files in {args.out}")

if __name__ == "__main__":
    main()
