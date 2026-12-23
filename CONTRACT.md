# CONTRACT: Shared names for the whole project

Everyone must follow these names exactly.
Do not change anything here without telling the whole team.

Read these two files first (they are the source of truth):
- `game/game_interface.py`  -> class `Game` and its 6 methods
- `game/state.py`           -> class `State` and its fields

## 1. Game basics

- Board: 3x3 boxes (4x4 dots), 24 edges. Constants live in `game/constants.py`: `ROWS`, `COLS`, `HORIZONTAL = 'H'`, `VERTICAL = 'V'`, `EMPTY = 0`. Import them, never hard-code 3, 'H', 'V' or 0.
- Players: `1` and `2`. Player 1 starts.
- Completing a box gives it to the current player, and the same player moves again.
- Winner: the player with more boxes. Equal boxes = draw.

## 2. Action (one edge)

```python
('H', r, c)   # horizontal edge, starts at dot (r, c), goes right
('V', r, c)   # vertical edge, starts at dot (r, c), goes down
```

## 3. State fields (game/state.py)

```python
h_edges   # (R+1) x C tuple of 0/1
v_edges   # R x (C+1) tuple of 0/1
boxes     # R x C tuple: 0 = empty, 1 or 2 = owner
scores    # (score_p1, score_p2)
player    # 1 or 2, whose turn it is
```

## 4. Game interface (game/game_interface.py)

```python
initial_state()
player(state)
actions(state)
result(state, action)
is_terminal(state)
utility(state, player)   # player's boxes - opponent's boxes
```

Implementation class: `DotsAndBoxes(Game)` in `game/dots_and_boxes.py`.

## 5. Golden rules

1. 1. AI code and game loop talk to the game ONLY through the 6 methods above.
   Never read `state.h_edges` etc. outside `game/`, `ui/cli.py` and `ui/gui.py`.
   The UI may read the State only to draw the board and to announce the winner
   (`state.scores`, `state.player`).
2. Never assume turns alternate. Always ask `game.player(state)`.
   (A player who completes a box moves again.)
3. `State` is immutable. `result()` returns a NEW state.

## 6. Names between modules

| Module | Names |
|---|---|
| `players/base_player.py` | `class BasePlayer` with `choose_action(self, game, state)` -> Action |
| `players/human_player.py` | `class HumanPlayer(BasePlayer)`: `HumanPlayer(ui)`, reads the move with `ui.get_move(state, legal_actions)` |
| `players/ai_player.py` | `class AIPlayer(BasePlayer)` |
| `ai/minimax.py` | `minimax_decision(game, state, depth, evaluate)` -> best Action |
| `ai/evaluation.py` | `evaluate(game, state, player)` -> number (higher = better for `player`) |
| `ai/difficulty.py` | `DIFFICULTY_LEVELS = {"easy": {"depth": 1, "random_chance": 0.4}, "medium": {...}, "hard": {...}}` (`random_chance` = probability of a random move) |
| `controller/game_loop.py` | `play_game(game, player1, player2, ui)` |
| `ui/cli.py`, `ui/gui.py` | `show_state(state)`, `get_move(state, legal_actions)`, `show_message(text)`, `show_winner(state)` |
| `tests/mock_nim.py` | `class NimGame(Game)`: a simple mock game for testing AI before the real game is ready (owner of task 6 writes it and pushes early) |
| `main.py` | menu for mode and difficulty, then `play_game(game, player1, player2, cli)` |
Owners of minimax and evaluation: agree together on the exact signatures above.
`get_move(state, legal_actions)`: the UI reads `state.player` to show whose turn it is.
## 7. Code style

- Code, comments and docstrings in English.
- Files, functions, variables: `snake_case`. Classes: `PascalCase`. Constants: `UPPER_CASE`.
- Every function has a short docstring.
- Everyone must understand and be able to explain their code and their teammates' code.

## 8. Git rules

- Never commit directly to `main`. One branch per task: `feature/<task-name>`.
- Only edit your own task files.
- Need a change in the contract or in `State`/`Game`? Tell the group first.
