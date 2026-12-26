# Research Paper Agent

Run a bounded search loop over a local catalog or the arXiv Atom API.

## Quick start

Use Python 3.12 from the repository root. The offline demo uses the standard library.

```sh
python app.py
python -m unittest -v
```

Additional example (see prerequisites below):

```sh
python app.py "concept drift detection" --live
```

## How it works

The agent tries up to three queries, drops the last term if coverage is low, merges by ID and ranks by topic overlap. Markdown output includes the query trace and excerpts.

See [app.py](app.py) for `research` and [test_app.py](test_app.py) for the 3 tests.

## Reference run

The fictional catalog yields one, two and three cumulative matches.

## Scope

The default records are fictional. Live mode sends English topic terms to arXiv. Network parsing is tested with a fixture. No quality assessment or full-paper synthesis.
