"""Leduc starter agent: one private card, one public board card."""

from arena import Action, Call, Check, Observation, PokerAgent, RaiseTo


class StudentLeducAgent(PokerAgent):
    """A small legal policy to replace with your own Leduc strategy."""

    def act(
        self,
        observation: Observation,
        legal_actions: tuple[Action, ...],
    ) -> Action:
        if not legal_actions:
            raise ValueError("The referee supplied no legal actions")

        private_card = observation.private_cards[0]
        board_card = observation.board_cards[0] if observation.board_cards else None
        has_pair = board_card is not None and private_card[0] == board_card[0]

        # A pair is one simple reason to bet. This policy ignores opponent history.
        if has_pair:
            for action in legal_actions:
                if isinstance(action, RaiseTo):
                    return action

        for action in legal_actions:
            if isinstance(action, (Check, Call)):
                return action
        return legal_actions[0]


def create_agent() -> StudentLeducAgent:
    return StudentLeducAgent()
