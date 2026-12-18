# eval-sandbox

Synthetic code for testing the Valxel SDLC tool's own coder and reviewer agents (agentic-sdlc
ADR 0018). Nothing here is a product or comes from one: the code and the tasks are made up, and the
repository holds no secret.

The tool's release grading and weekly drift carry this repository in the tool's image (a pinned
submodule, as `sdlc-config` is), so they need no token and no network to use it.

## What's here

- `base/` is the project the tasks start from: Valxel's job template (`template-job`) with a small
  domain module, FARM's soil-moisture alerts (`src/job/soil.py`).
- `tasks/<id>/` is one coding task:
  - `task.yaml`: what the coder is asked to do (its `description`), and the kind of change.
  - `start.patch` (optional): applied to `base/` to set the task up, such as the bug to fix.
  - `solution.patch`: a change that solves it. The reviewer's evals review it as merged, and again
    with a bug planted in it.
  - `hidden/`: the tests that judge the coder's work, laid out as in the project.
- `scripts/check_tasks.py` checks every task: its hidden tests fail on the starting code, and the
  whole suite passes once solved. CI runs it on every change.

| Task | Kind | What it tests |
| --- | --- | --- |
| `dry-streak` | feature | A new rule from a written description, with tests |
| `window-start` | bug | Finding and fixing a boundary bug the visible tests miss |
| `invalid-readings` | feature | Validation that changes existing behaviour without breaking it |
| `latest-single-pass` | refactor | Making code fast without changing what it returns |
| `threshold-settings` | config | A setting read from the environment, wired through |
| `at-the-level` | bug | A red test fixed in the code, not by weakening the test |

## How the tool uses a task

The coder is given only the starting project, as files with no git history, and the task's
description. It never sees `solution.patch` or `hidden/`. When it finishes, the hidden tests are
added and the project's tests run (`uv run pytest`). The coder passes when they pass. Its change is
also checked for weakened tests or checks.

## Rules for tasks

- Synthetic only: no product's code, data or names beyond the sample products (FARM, SHOP).
- The description says what's wanted and the names the hidden tests use; never how.
- `scripts/check_tasks.py` must pass.
- These tasks are public, so a model may eventually have seen them. Add new tasks now and then,
  and compare scores on old and new ones: a gap is a sign of that.
