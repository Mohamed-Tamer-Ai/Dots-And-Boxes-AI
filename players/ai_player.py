import random

from players.base_player import BasePlayer
from ai.minimax import minimax_decision
from ai.evaluation import evaluate
from ai.difficulty import DIFFICULTY_LEVELS


class AIPlayer(BasePlayer):
    """Represent an AI player using the Minimax algorithm."""

    def __init__(self, difficulty="medium"):
        """Initialize the AI player with a difficulty level."""

        if difficulty not in DIFFICULTY_LEVELS:
            raise ValueError("Invalid difficulty level.")

        self.difficulty = difficulty

    def choose_action(self, game, state):
        """Choose an action using Minimax, or a random legal one with the level's random_chance."""

        settings = DIFFICULTY_LEVELS[self.difficulty]

        if random.random() < settings.get("random_chance", 0.0):
            return random.choice(game.actions(state))

        return minimax_decision(
            game,
            state,
            settings["depth"],
            evaluate
        )