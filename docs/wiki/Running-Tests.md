# Running Tests

The repository has a Python [unittest](https://docs.python.org/3/library/unittest.html) suite in `test/test_slideshow.py` that validates the structural integrity of the slideshow. It requires only Python 3 — no third-party packages.

## Run the suite

From the repository root:

```bash
python3 -m unittest discover -s test -v
```

## What the tests check

1. **`test_config_defines_a_title`** — `_config.yml` defines a site title.
2. **`test_posts_have_valid_front_matter`** — every slide in `_posts/` has YAML front matter with a `layout` and `title`, and the referenced layout file exists in `_layouts/`.
3. **`test_index_layout_reference_is_valid`** — `index.html` references a layout that exists.
4. **`test_reveal_assets_referenced_by_head_exist`** — every reveal.js asset referenced in `_includes/head.html` is present in `node_modules/`. A broken reference here is the most common cause of a blank slideshow.

## CI

The test suite also runs in GitHub Actions (see the `python-tests.yml` workflow) on pushes to `master` and on pull requests.
