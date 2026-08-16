# Optics Micro-Profiler

This is a lightweight, pure-Python library designed to help you profile the performance of complex optical systems and ray tracing algorithms, providing detailed insights into their execution time and behavior through easy-to-read flame graphs and text reports. With its comprehensive test suite and thorough documentation, this tool empowers developers to optimize their optics-related code for maximum efficiency.

## What makes it unique

Combines lens systems and ray tracing with an instrumentation library with flame-style text reports — a niche where few ready-made tools exist.

## Features

- **`optics_profiler/profiler.py`** — Main entry point for the profiler
- **`optics_profiler/instrumentation.py`** — Instrumentation of lens systems and ray tracing functions
- **`optics_profiler/reporting.py`** — Flame-style text reports generation
- **`optics_profiler/utils.py`** — Utility functions for the profiler
- **`optics_profiler/tests_profiler_test.py`** — Unit tests for the profiler
- **`optics_profiler/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/optics-profiler.git
cd optics-profiler

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
optics-profiler/
├── optics_profiler/
│   ├── profiler.py
│   ├── instrumentation.py
│   ├── reporting.py
│   ├── utils.py
│   ├── tests_profiler_test.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **optics** · Archetype: **profiler** ·
Built autonomously by JARVIS on 2026-08-16. MIT licensed.
