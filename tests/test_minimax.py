"""Quick check of ai/minimax.py on Nim (a simple mock game using the same Game interface)."""
import os
import sys


# Allow running this file directly from anywhere.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.game_interface import Game
from ai.minimax import minimax_decision, minimax_value


class NimGame(Game):
    """One pile, take 1-3 stones, whoever takes the last stone wins.

    State: (stones_left, player_to_move).
    """

    def __init__(self, stones=10):
        self.stones = stones

    def initial_state(self):
        return (self.stones, 1)

    def player(self, state):
        return state[1]

    def actions(self, state):
        return [n for n in (1, 2, 3) if n <= state[0]]

    def result(self, state, action):
        return (state[0] - action, 3 - state[1])

    def is_terminal(self, state):
        return state[0] == 0

    def utility(self, state, player):
        # At the end the player to move has no stones left to take, so the other one won.
        return -1 if state[1] == player else 1


def evaluate(game, state, player):
    """No heuristic needed: Nim is small enough to search to the end."""
    return 0

class CountingNim(NimGame):
    """Nim that counts how many positions the search generates."""

    def __init__(self, stones=15):
        super().__init__(stones)
        self.calls = 0

    def result(self, state, action):
        self.calls += 1
        return super().result(state, action)


def action_value(game, state, action, depth=20):
    """Minimax value of taking `action` in `state`, for the player to move."""
    my_player = game.player(state)
    return minimax_value(game, game.result(state, action), depth - 1, my_player, evaluate)


def compare_pruning():
    """Alpha-Beta must pick the same action as plain minimax; ordering must keep the value."""
    game = CountingNim(15)
    for stones in range(1, 16):
        state = (stones, 1)
        game.calls = 0
        plain = minimax_decision(game, state, 20, evaluate, prune=False, order=False)
        plain_calls = game.calls
        game.calls = 0
        pruned = minimax_decision(game, state, 20, evaluate, prune=True, order=False)
        pruned_calls = game.calls
        ordered = minimax_decision(game, state, 20, evaluate, prune=True, order=True)

        same_action = "SAME" if plain == pruned else "DIFFERENT !!!"
        same_value = action_value(game, state, plain) == action_value(game, state, ordered)
        ordering = "SAME VALUE" if same_value else "DIFFERENT VALUE !!!"
        print(f"stones={stones:2d}  plain={plain_calls:5d}  alpha-beta={pruned_calls:5d}  "
              f"action: {same_action}  ordering: {ordering}")

if __name__ == "__main__":
    game = NimGame()
    for stones in range(1, 11):
        action = minimax_decision(game, (stones, 1), depth=20, evaluate=evaluate)
        if stones % 4 != 0:
            expected = stones % 4  # leave a multiple of 4 for the opponent
            status = "OK" if action == expected else f"WRONG (expected {expected})"
        else:
            status = "losing position, any move is fine"
        print(f"stones={stones:2d} -> take {action}  {status}")
    print()
    compare_pruning()