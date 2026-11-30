"""Texas Hold'em starter agent: two hole cards and up to five board cards."""

from arena import Action, Call, Check, Observation, PokerAgent, RaiseTo


class StudentHoldemAgent(PokerAgent):
    """A small legal policy to replace with your own Hold'em strategy."""

    def act(
        self,
        observation: Observation,
        legal_actions: tuple[Action, ...],
    ) -> Action:
        if not legal_actions:
            raise ValueError("The referee supplied no legal actions")

        hole_cards = observation.private_cards
        has_pocket_pair = len(hole_cards) == 2 and hole_cards[0][0] == hole_cards[1][0]

        # A pocket pair is one simple preflop cue. This is not a hand evaluator.
        if observation.street == "preflop" and has_pocket_pair:
            for action in legal_actions:
                if isinstance(action, RaiseTo):
                    return action

        for action in legal_actions:
            if isinstance(action, (Check, Call)):
                return action
        return legal_actions[0]


def create_agent() -> StudentHoldemAgent:
    return StudentHoldemAgent()
