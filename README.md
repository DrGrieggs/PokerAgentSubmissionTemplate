# Poker Agent Submission

Build a runnable poker-playing agent for the
[AI Poker Arena](https://github.com/grieggs/AIPokerArena). The referee owns the
game state. Your code receives a safe, immutable observation and a tuple of legal
actions; it must return one of those actions before the deadline.

The root files start with Kuhn. Copy one of the game starters below into the root
before developing a Leduc or Texas Hold'em submission:

```bash
# Leduc
cp templates/leduc/agent.py templates/leduc/metadata.json templates/leduc/requirements.txt .

# Or Texas Hold'em
cp templates/holdem/agent.py templates/holdem/metadata.json templates/holdem/requirements.txt .
```

On Windows, copy those three files with your file manager or PowerShell. The
starter folders are also valid submission directories that you can validate in
place. Each uses the same `create_agent()` and `act()` interface; the strategies
are deliberately simple and are meant to be replaced.

## What to edit

- Implement your strategy in `agent.py`. You may add more Python files, but keep
  the zero-argument `create_agent()` factory in `agent.py`.
- Replace every `CHANGE ME` value in `metadata.json`.
- Keep `metadata.json` valid JSON and set `game` to `kuhn`, `leduc`, or `holdem`.
- If your agent needs third-party runtime packages, add them to
  `requirements.txt`. Follow any assignment-specific dependency restrictions.
- Do not edit the public tests merely to make a broken agent appear to pass.

The required call is:

```python
agent.act(observation, legal_actions) -> Action
```

Return one of the action objects in `legal_actions`. In full no-limit Hold'em,
you may also construct a `RaiseTo(amount)` within the observed legal raise range.
Do not mutate the observation, inspect arena internals, or use uncontrolled
global randomness.

## Set up your environment

Install [uv](https://docs.astral.sh/uv/), then run:

```bash
uv venv --python 3.12
uv pip install -r requirements-dev.txt
```

Activate the environment if you want to run Python directly:

```bash
source .venv/bin/activate       # macOS/Linux
.venv\Scripts\activate          # Windows PowerShell
```

## Check your submission

Run the student validation script before every submission:

```bash
uv run python validate_submission.py
```

The script runs code-quality checks, the public test suite, and the arena contract
validator for the `game` in `metadata.json`. It checks that the submission imports,
creates an agent, returns legal actions, does not mutate observations, meets the
action deadline, survives repeated hands, preserves zero-sum accounting, and
behaves deterministically when rerun with the same seed. The tests strictly parse
every `.json` file in each submission, including nested model files. Malformed,
unreadable, duplicate-key, and nonstandard-number JSON fails with the offending
filename; missing `metadata.json` also fails. The command exits nonzero on any
failure, so the final line should read `All submission checks passed.`

To check a starter before copying it:

```bash
uv run python validate_submission.py templates/leduc
uv run python validate_submission.py templates/holdem
```

You may still run an individual check while debugging:

```bash
uv run ruff check .
uv run pytest
uv run arena test . --game kuhn
uv run arena test templates/leduc --game leduc
uv run arena test templates/holdem --game holdem
```

For Kuhn assignments, play against a baseline:

```bash
uv run arena play . always-raise --game kuhn --hands 1000 --seed 42
```

You can also play against your agent in a local browser:

```bash
uv run arena play-human . --game kuhn --seed 42
```

## Useful public API

Import public types from `arena`, for example:

```python
from arena import Action, Call, Check, Fold, Observation, PokerAgent, RaiseTo
```

For Kuhn poker, `observation.toy_private_card` is `"J"`, `"Q"`, or `"K"`.
Useful public fields also include `player_id`, `seat`, `pot`, `amount_to_call`,
`players`, and `action_history`. Treat the observation as read-only. Never expect
access to an opponent's private card, the undealt card, deck order, RNG, or the
authoritative game object.

For Leduc, `observation.private_cards` has one card such as `"Q1"`; the public
`board_cards` tuple is empty before the second betting round. For Hold'em, the
private tuple has two cards and the public board grows through flop, turn, and
river. Hold'em may offer several legal `RaiseTo` suggestions. The optional
`min_raise_to` and `max_raise_to` fields also describe the legal integer raise
range for agents that calculate their own size. Full Hold'em tournaments use
2-, 6-, and 9-player tables when enough teams enter. Use
`len(observation.players)` and the visible player states instead of assuming a
fixed number of opponents. The [tournament rules](https://github.com/grieggs/AIPokerArena/blob/main/docs/tournament_rules.md)
explain the schedule and scoring.

The arena's [Hold'em walkthrough notebook](https://github.com/grieggs/AIPokerArena/blob/main/notebooks/03_build_a_holdem_agent.ipynb)
shows real public observations at each street and builds a starter policy step by
step before testing it at a rotating table.

The [Leduc reinforcement learning notebook](https://github.com/grieggs/AIPokerArena/blob/main/notebooks/04_leduc_pytorch_tpu_rl.ipynb)
trains a small PyTorch policy. It saves a CPU-compatible checkpoint; a submitted
agent should load that checkpoint from its own directory and list `torch` in
`requirements.txt`.

Optional lifecycle methods are available when your agent needs memory:

```python
def new_match(self, context): ...
def new_hand(self, observation): ...
def hand_finished(self, result): ...
def match_finished(self, result): ...
```

## Submission checklist

- `metadata.json` identifies your team, agent, version, and authors.
- `metadata.json` names the game and every `.json` file parses successfully.
- `create_agent()` takes no arguments and returns a fresh agent.
- Every call to `act()` returns one of the supplied legal actions.
- The observation is not mutated and no hidden engine state is accessed.
- Any runtime dependencies are listed in `requirements.txt`.
- `uv run python validate_submission.py` reports that every check passed.
- Your final work is committed and pushed before the deadline.

The validation checks establish compatibility, not strategy quality. Your
instructor may run additional private tests and tournament matches.
