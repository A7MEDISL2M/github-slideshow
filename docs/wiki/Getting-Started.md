# Getting Started

## Prerequisites

- [Ruby](https://www.ruby-lang.org/) with [Bundler](https://bundler.io/)
- [Node.js](https://nodejs.org/) (provides the reveal.js assets in `node_modules/`)
- Python 3 (only needed to [run the test suite](Running-Tests.md))

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/A7MEDISL2M/github-slideshow.git
   cd github-slideshow
   ```

2. Install the dependencies:

   ```bash
   script/setup
   ```

   This runs `bundle install` and initializes any git submodules.

## Run the slideshow locally

```bash
script/server
```

This starts `jekyll serve`. Open http://localhost:4000 in your browser to view the slideshow, and use the arrow keys to navigate between slides.

## Project layout

| Path            | Purpose                                            |
| --------------- | -------------------------------------------------- |
| `_posts/`       | One Markdown file per slide, ordered by filename   |
| `_layouts/`     | Jekyll layouts (`presentation`, `slide`, `print`)  |
| `_includes/`    | Reusable template fragments (`head`, `script`, ...) |
| `index.html`    | Entry point that loops over all posts              |
| `_config.yml`   | Site and reveal.js configuration                   |
| `script/`       | Helper scripts: `setup`, `server`, `cibuild`, `stage` |
| `test/`         | Python unittest suite (see [Running Tests](Running-Tests.md))      |
