"""Game loop: runs one full game between two players, talking to the user only through the UI."""


class GameRestart(Exception):
    """Raised by a UI when the user asks for a new game in the middle of a game."""


def play_game(game, player1, player2, ui):
    """Play one game and return the final state.

    player1, player2: objects with choose_action(game, state).
    ui: a module or object with show_state, show_message and show_winner.
    """
    players = {1: player1, 2: player2}
    state = game.initial_state()
    ui.show_state(state)

    while not game.is_terminal(state):
        # Never assume turns alternate: a player who completes a box moves again.
        current = game.player(state)
        action = players[current].choose_action(game, state)
        state = game.result(state, action)

        kind, row, col = action
        ui.show_message(f"Player {current} plays {kind} {row} {col}")
        if game.is_terminal(state):
            break
        if game.player(state) == current:
            ui.show_message(f"Player {current} completed a box and plays again.")
        ui.show_state(state)

    ui.show_winner(state)
    return state