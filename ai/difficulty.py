"""Difficulty levels for the AI player.

Each level has two settings:
- depth: how many moves Minimax looks ahead. A bonus move after completing a box
  also counts as one move of depth.
- random_chance: probability of playing a random legal move instead of the Minimax move.

- easy:   depth 1, 40% random moves -> takes free boxes but makes mistakes
- medium: depth 3 -> also looks at the opponent's reply and its own answer
- hard:   depth 5 -> looks deeper, about 1 second per move on the 3x3 board

Each level is a dict so more settings can be added later without changing AIPlayer.
"""

DIFFICULTY_LEVELS = {
    "easy": {"depth": 1, "random_chance": 0.4},
    "medium": {"depth": 3, "random_chance": 0.0},
    "hard": {"depth": 5, "random_chance": 0.0},
}
