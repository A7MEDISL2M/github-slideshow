# Slide Content

Slides live in the `_posts/` directory as Markdown files. Jekyll renders them in filename order, so the convention is to use a date-style prefix:

```
_posts/
  0000-01-01-intro.md
  0000-01-02-my-slide.md
```

## Anatomy of a slide

Each slide is a Markdown file with YAML front matter:

```markdown
---
layout: slide
title: "Welcome to our slide deck!"
---

Use the right arrow to begin!
```

- **`layout`** — must be `slide` (or another layout present in `_layouts/`). The [test suite](Running-Tests.md) verifies this.
- **`title`** — rendered as the slide's heading.

## Optional front matter keys

The `slide.html` include also supports:

- `slide-id` — sets an HTML `id` on the slide's `<section>`, useful for deep-linking
- `classes` — a list of CSS classes added to the slide
- `data` — key/value pairs rendered as `data-*` attributes, which reveal.js uses for per-slide settings

## Rendering flow

`index.html` loops over `site.posts` in reverse chronological order and renders each through `_includes/slide.html`, which wraps the post content in a `<section>` element that reveal.js turns into a slide.
