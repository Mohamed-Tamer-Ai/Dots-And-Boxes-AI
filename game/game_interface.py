from abc import ABC, abstractmethod


class Game(ABC):
    """Interface between a game and the AI. The AI talks to the game only through these methods."""

    @abstractmethod
    def initial_state(self):
        """Return the starting state of the game."""

    @abstractmethod
    def player(self, state):
        """Return the player whose turn it is in this state (1 or 2)."""

    @abstractmethod
    def actions(self, state):
        """Return a list of all legal actions in this state."""

    @abstractmethod
    def result(self, state, action):
        """Return a NEW state after applying the action. Never modify the old state."""

    @abstractmethod
    def is_terminal(self, state):
        """Return True if the game is over."""

    @abstractmethod
    def utility(self, state, player):
        """Return the box difference from the point of view of `player` (own boxes - opponent boxes)."""
