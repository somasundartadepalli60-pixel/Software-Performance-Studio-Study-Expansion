# Software Performance Studio

> **Standalone refactored edition:** Shared files required by this project are bundled locally. Original tests have been consolidated into reusable assertions and scenario manifests. This is an expansion checkpoint, not a 5,000 application LOC release.

Intelligent Software Load and Performance Optimization Simulator.

## Start

Requires Python 3.10 or later. No third-party packages, API keys, or separate database server.

```sh
python app.py
```

Open http://127.0.0.1:8000. Do not open the HTML file directly. SQLite creates experiments.sqlite3 automatically. Run tests with `python -m unittest discover -s tests`.

## Features

Configure steady, burst, ramp and seeded random workloads. Adjust worker capacity, database capacity, cache probability, queue limit and autoscaling. Run experiments, inspect timeline ticks, compare five strategies, export JSON or CSV, and load or delete saved experiments. Recommendations are deterministic rules, not machine learning.

## Model

Each tick receives requests, optionally scales workers, processes requests in FIFO order subject to worker and database budgets, then drops excess queued requests. Cached requests bypass the database. Latency is measured in simulated ticks for completed requests only; pending and dropped requests are reported separately. Worker utilization is modeled processing capacity, not actual CPU usage. Comparisons use the same seed and workload but do not model monetary costs, network latency, or real production performance. Head-of-line blocking is intentionally represented.

## Security and deployment

Localhost-only server; anonymous random bearer session cookies isolate histories, not authenticated accounts. SQL statements use parameters. Request validation, origin checking, strict same-site and HttpOnly cookies, CSP and other headers are included. No production TLS, rate limiting, account login or independent security audit. Do not expose this development server to the internet. Browser verification was blocked by the execution environment. Automated HTTP workflow and JavaScript syntax checks passed.

## LOC and tests

LOC_REPORT.json counts physical lines in Python, HTML, CSS and JS, including blank lines. Generated workload tests are explicitly separated from handwritten application and tests. They are executable regression cases with repeated invariant checks, not independent product features. Repository analyzer counting rules and scores may differ.


## Standalone run
Run `python app.py` from this folder, then open http://127.0.0.1:8000. Run `python -m unittest discover -s tests` to verify the original regression suite.


## Experiment study workbench

Use the new **Study workbench** link on the existing dashboard, or visit
http://127.0.0.1:8000/study after running `python app.py`. The original
simulators, public endpoints and regression scenarios remain in place.

- Select a domain-specific simulation mode and load its working example.
- Edit baseline JSON or add factor levels via JSON Pointer paths.
- Use full-factorial or one-factor-at-a-time studies, with at most 48 runs.
- Evaluate objective thresholds for each run; inspect means, standard
  deviations and approximate intervals by variant and factor.
- Save versioned plans and reports in a separate SQLite file
  (`studies.sqlite3`), run saved plans, write notes and compare reports.
- Replay a run and inspect its original engine output, numeric trace metrics,
  event counts and checksum; export the plan or report as JSON or run data as CSV.
- Assess selected regression objectives against recorded metrics without rerunning.

This study layer is shared intentionally by the eight simulator projects.
Each standalone archive has exactly one copy and its own domain adapter.
The new module uses the standard library. The local session-cookie model
is not user authentication; keep the server bound to loopback. Approximate
intervals and matched-run comparisons are descriptive, not statistical proof.
Tests check the APIs and script syntax, not visual browser rendering or
production security.

The actual physical application LOC, file counts, normalized LOC and exact
six-line duplication measurement are in LOC_REPORT.json. The 5,000-line
target is not yet achieved; no filler or generated scenario data are counted
as application source.
