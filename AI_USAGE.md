# AI Usage Disclosure

## Tools Used
- **Google Gemini:** Used as a collaborative thought partner to brainstorm project scope, structure the module layout, troubleshoot Git/environment setup issues, draft initial module implementations and unit tests, and configure GitHub Actions CI.

## Where AI Helped
- **Architecture & Testability:** Separating expression parsing (`parser.py`), rolling logic (`roller.py`), and CLI presentation (`cli.py`)—along with injecting `random.Random(seed)`—made writing deterministic `pytest` assertions straightforward.
- **Workflow & CI Setup:** Helped configure `pyproject.toml` script entrypoints with `uv` and set up `.github/workflows/ci.yml` to run `pytest` automatically on pushes to `main`.

## Issues Caught & Manual Corrections
- **Nested Git Repository Setup:** When initializing the project folder inside an existing coursework directory (`~/is4010-labs/dice-roller`), Git initially picked up the parent repository's `main` branch instead of creating an independent repository. Moving the project to `~/dice-roller`, re-initializing Git, and running `uv sync` resolved the path and remote configuration.
- **TOML Section Ordering:** While adding `[project.scripts]` to `pyproject.toml`, placing it directly beneath `[project]` caused subsequent metadata fields (`name`, `version`) to fall under the wrong TOML table. Moving `[project.scripts]` below `dependencies = []` fixed package resolution.
- **Ignored Files & Bytecode Tracking:** Compiled `__pycache__/*.pyc` files were accidentally committed with the initial test suite, and an early `.gitignore` edit was placed inside `.pytest_cache/` instead of the project root. Moving `.gitignore` to the root and removing cached bytecode from Git tracking kept the repository clean.
- **Markdown Link Formatting in README:** Copying the installation snippet introduced a duplicated Markdown link around the `git clone` URL, which was manually cleaned up to plain text so the command can be copied directly.

## What I Would Do Differently Next Time
- Create a root `.gitignore` before making the very first commit so `.pyc` files and test caches are never tracked.
- Write the `pytest` edge-case tests alongside `parser.py` and `roller.py` before building the CLI layer rather than adding all tests after the CLI was finished.