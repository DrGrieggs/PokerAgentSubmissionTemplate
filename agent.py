"""Starter AI Poker Arena submission.

Keep the public ``create_agent()`` factory: the arena uses it to load your agent.
You may rename ``StudentPokerAgent`` or split your implementation into additional
Python files as your strategy grows.
"""

from arena import Action, Call, Check, Observation, PokerAgent


class StudentPokerAgent(PokerAgent):
    """A legal, deterministic starting policy for Kuhn poker."""

    def act(
        self,
        observation: Observation,
        legal_actions: tuple[Action, ...],
    ) -> Action:
        """Return exactly one of the actions supplied by the referee.

        Replace this starter policy with your own strategy. For Kuhn poker,
        ``observation.toy_private_card`` is one of ``"J"``, ``"Q"``, or ``"K"``.
        """
        # This deliberately simple policy checks or calls whenever possible.
        # It is a valid starting point, not a strong poker strategy.
        for action in legal_actions:
            if isinstance(action, (Check, Call)):
                return action

        if not legal_actions:
            raise ValueError("The referee supplied no legal actions")
        return legal_actions[0]


def create_agent() -> StudentPokerAgent:
    """Create a fresh agent instance for the arena."""
    return StudentPokerAgent()
