# Instructor setup

This repository is a reusable starter for AI Poker Arena agent assignments. Make
a fresh copy or branch for each assignment so its instructions, arena version,
tests, and dependency policy can be frozen before students begin.

## Before releasing an assignment

1. Replace the assignment block at the top of `README.md` with learning goals,
   the game and ruleset, permitted techniques, grading, deadline, and support
   links.
2. Keep the exact arena commit in `requirements-dev.txt` aligned with grading.
   Update it intentionally when adopting a newer arena release. For example:

   ```text
   ai-poker-arena @ git+https://github.com/grieggs/AIPokerArena.git@<commit-sha>
   ```

   An adjacent local checkout can be installed for a smoke test with
   `uv pip install -e ../AIPokerArena`.

3. Decide whether students may add packages to `requirements.txt`, and document
   any restrictions. Tournament installation should use that file.
4. Copy the Kuhn root files or one of `templates/leduc/` and `templates/holdem/`
   into the released submission root. Adapt the starter only enough for the
   assignment stage. Do not give students an optimal strategy they are expected
   to discover.
5. Add assignment-specific public tests under `tests/`. Keep hidden grading tests
   outside student repositories.
6. Run the student validation script before release:

   ```bash
   uv venv --python 3.12
   uv pip install -r requirements-dev.txt
   uv run python validate_submission.py
   ```

7. Mark the GitHub repository as a template repository. Assignment copies need
   the default branch only unless another branch contains intentional starter
   material.

## Student-visible validation

`validate_submission.py` gives students one cross-platform command for linting,
public tests, and the arena's submission validation. It chooses the game from
`metadata.json` and can validate a starter directory by path. The public tests
also exercise all three supplied starters. Any invalid `.json` file in a
submission fails with its filename. The command stops at the first failure and
returns a nonzero exit status, so it can also be called by a future assignment
platform or instructor grading script. Keep the arena revision pinned so students
and graders use the same API.

If your assignment platform supports protected paths, consider protecting:

```text
tests/**
requirements-dev.txt
validate_submission.py
```

Protected public tests are useful feedback, but they are not secret. Keep private
grading tests outside student repositories and run them from instructor-controlled
infrastructure. This repository can seed per-student or per-team repositories via
GitHub's template repository feature or another assignment platform.
