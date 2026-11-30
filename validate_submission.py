#!/usr/bin/env python3
"""Run public tests and the correct arena contract check for a submission."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parent


def _run_check(
    name: str, command: tuple[str, ...], *, env: dict[str, str] | None = None
) -> int:
    print(f"\n==> {name}", flush=True)
    completed = subprocess.run(command, cwd=REPOSITORY_ROOT, env=env, check=False)
    if completed.returncode:
        print(f"\nValidation failed during: {name}", file=sys.stderr)
    return completed.returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "submission",
        nargs="?",
        default=".",
        help="submission directory relative to this template (default: root)",
    )
    args = parser.parse_args(argv)
    submission = (REPOSITORY_ROOT / args.submission).resolve()
    if not submission.is_dir():
        print(f"Submission directory does not exist: {submission}", file=sys.stderr)
        return 2

    print(f"Validating poker agent submission: {submission}", flush=True)
    status = _run_check("Code quality", (sys.executable, "-m", "ruff", "check", "."))
    if status:
        return status
    test_env = os.environ.copy()
    test_env["ARENA_SUBMISSION_DIR"] = str(submission)
    status = _run_check("Public tests", (sys.executable, "-m", "pytest"), env=test_env)
    if status:
        return status

    from arena.submissions import SubmissionError, load_submission

    try:
        game = load_submission(submission).metadata.get("game")
    except SubmissionError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1
    if not isinstance(game, str) or game not in {"kuhn", "leduc", "holdem"}:
        print(
            f"{submission / 'metadata.json'}: game must be kuhn, leduc, or holdem",
            file=sys.stderr,
        )
        return 1

    status = _run_check(
        f"Arena {game} submission contract",
        (sys.executable, "-m", "arena.cli", "test", str(submission), "--game", game),
    )
    if status:
        return status
    print("\nAll submission checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
