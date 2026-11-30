"""Public contract tests for the root submission and both starter games."""

import os
from pathlib import Path

import pytest
from arena.submissions import load_submission, validate_submission

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SELECTED_SUBMISSION = os.environ.get("ARENA_SUBMISSION_DIR")
SUBMISSIONS = (
    (Path(SELECTED_SUBMISSION).resolve(),)
    if SELECTED_SUBMISSION
    else (
        REPOSITORY_ROOT,
        REPOSITORY_ROOT / "templates" / "leduc",
        REPOSITORY_ROOT / "templates" / "holdem",
    )
)


@pytest.mark.parametrize("submission", SUBMISSIONS, ids=lambda path: path.name)
def test_metadata_json_and_all_submission_json_are_valid(submission: Path) -> None:
    metadata_file = submission / "metadata.json"
    assert metadata_file.is_file(), f"Missing JSON file: {metadata_file}"

    # The arena loader strictly parses every .json file in the submission and
    # includes the failing file path and location in its error.
    metadata = load_submission(submission).metadata
    for field in ("team", "agent_name", "version"):
        assert isinstance(metadata.get(field), str), (
            f"{metadata_file}: {field} must be text"
        )
        assert metadata[field].strip(), f"{metadata_file}: {field} must not be empty"

    authors = metadata.get("authors")
    assert isinstance(authors, list) and authors, (
        f"{metadata_file}: authors must be a nonempty list"
    )
    assert all(isinstance(author, str) and author.strip() for author in authors), (
        f"{metadata_file}: every author must be nonempty text"
    )
    game = metadata.get("game")
    assert isinstance(game, str) and game in {"kuhn", "leduc", "holdem"}, (
        f"{metadata_file}: game must be kuhn, leduc, or holdem"
    )
    assert (submission / "requirements.txt").is_file()


@pytest.mark.parametrize("submission", SUBMISSIONS, ids=lambda path: path.name)
def test_factory_creates_an_agent(submission: Path) -> None:
    loaded = load_submission(submission)
    assert callable(getattr(loaded.agent, "act", None))


@pytest.mark.parametrize("submission", SUBMISSIONS, ids=lambda path: path.name)
def test_agent_passes_arena_validation(submission: Path) -> None:
    game = load_submission(submission).metadata["game"]
    report = validate_submission(submission, game=game, hands=30)
    failures = [
        f"{name}: {detail}" for name, passed, detail in report.checks if not passed
    ]
    assert report.passed, "\n".join(failures)
