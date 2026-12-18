"""Checks every task: its hidden tests fail on the starting code and the whole suite passes once solved.

    python scripts/check_tasks.py [task-id ...]

A task the solution doesn't solve, or whose hidden tests already pass before any work, measures
nothing; CI runs this on every change.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = shutil.ignore_patterns(".venv", "__pycache__", ".pytest_cache", "coverage.xml")


def build(task: Path, dest: Path, *, solved: bool = False, hidden: bool = False) -> Path:
    """The project as the task starts (or as solved), optionally with its hidden tests."""
    task, dest = task.resolve(), dest.resolve()
    shutil.copytree(ROOT / "base", dest, ignore=SKIP)
    for name in ("start.patch", *(("solution.patch",) if solved else ())):
        if (task / name).exists() and (task / name).read_text().strip():
            subprocess.run(["git", "apply", str(task / name)], cwd=dest, check=True)
    if hidden:
        shutil.copytree(task / "hidden", dest, dirs_exist_ok=True)
    return dest


def pytest(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["uv", "run", "-q", "pytest", "-q", "-p", "no:cacheprovider", *args], cwd=cwd,
                          capture_output=True, text=True, timeout=600)


def check(task: Path) -> list[str]:
    problems = []
    hidden = sorted(str(p.relative_to(task / "hidden")) for p in (task / "hidden").rglob("test_*.py"))
    with tempfile.TemporaryDirectory() as tmp:
        start = build(task, Path(tmp) / "start", hidden=True)
        if pytest(start, "--no-cov", *hidden).returncode == 0:
            problems.append("its hidden tests already pass on the starting code")
        solved = build(task, Path(tmp) / "solved", solved=True, hidden=True)
        done = pytest(solved)
        if done.returncode != 0:
            problems.append("the solved project fails its tests:\n" + (done.stdout + done.stderr)[-3000:])
    return problems


def main() -> int:
    wanted = set(sys.argv[1:])
    failed = 0
    for task in sorted((ROOT / "tasks").iterdir()):
        if wanted and task.name not in wanted:
            continue
        problems = check(task)
        print(("FAIL " if problems else "ok   ") + task.name)
        for p in problems:
            print("     " + p)
        failed += bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
