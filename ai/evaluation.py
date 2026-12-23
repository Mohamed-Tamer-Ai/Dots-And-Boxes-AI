"""Heuristic evaluation of a Dots and Boxes state, used by Minimax at the depth limit.

Talks to the game only through the Game interface (see CONTRACT.md).

Score convention (matches ai/minimax.py):
- The score is measured in boxes, the same unit as game.utility().
- Higher = better for `player`, lower = better for the opponent.
"""

# A box that can be completed right now is counted as half a box:
# the player to move will usually take it, but it is not certain yet.
CAPTURABLE_BOX_WEIGHT = 0.5


def count_capturable_boxes(game, state):
    """Return how many boxes the player to move could complete right now (boxes with 3 sides drawn)."""
    mover = game.player(state)
    current_utility = game.utility(state, mover)
    count = 0
    for action in game.actions(state):
        next_state = game.result(state, action)
        # The mover's utility goes up by the number of boxes this edge completes (0, 1 or 2).
        # Each box with 3 sides is completed by exactly one missing edge, so it is counted once.
        count += game.utility(next_state, mover) - current_utility
    return count


def evaluate(game, state, player):
    """Return a score for `state` from the point of view of `player` (higher = better for `player`).

    score = (own boxes - opponent boxes) + 0.5 * boxes the player to move can complete now
    The capturable boxes count as a plus if `player` moves next, and as a minus otherwise.
    """
    score = game.utility(state, player)
    if game.is_terminal(state):
        return score

    capturable = count_capturable_boxes(game, state)
    # Never assume turns alternate: ask the game whose turn it is.
    if game.player(state) == player:
        score += CAPTURABLE_BOX_WEIGHT * capturable
    else:
        score -= CAPTURABLE_BOX_WEIGHT * capturable
    return score
