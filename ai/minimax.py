"""Minimax with Alpha-Beta pruning and move ordering. Uses only the Game interface."""


def minimax_value(game, state, depth, my_player, evaluate):
    """Plain depth-limited minimax value of `state` for `my_player` (no pruning)."""
    if game.is_terminal(state):
        return game.utility(state, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    values = [
        minimax_value(game, game.result(state, action), depth - 1, my_player, evaluate)
        for action in game.actions(state)
    ]
    # Ask the game whose turn it is (a player who completes a box moves again).
    if game.player(state) == my_player:
        return max(values)
    return min(values)


def order_actions(game, state, actions, my_player):
    """Sort actions so the most promising ones are tried first.

    Promising = best immediate utility for the player who moves in `state`.
    The order never changes the minimax value, it only lets Alpha-Beta prune earlier.
    """
    def score(action):
        return game.utility(game.result(state, action), my_player)

    maximizing = game.player(state) == my_player
    return sorted(actions, key=score, reverse=maximizing)


def alphabeta_value(game, state, depth, alpha, beta, my_player, evaluate, order=True):
    """Same value as minimax_value, but skips branches that cannot change the result.

    alpha: best value MAX can already guarantee on the current path.
    beta:  best value MIN can already guarantee on the current path.
    """
    if game.is_terminal(state):
        return game.utility(state, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    actions = game.actions(state)
    if order:
        actions = order_actions(game, state, actions, my_player)

    if game.player(state) == my_player:  # MAX node
        value = float("-inf")
        for action in actions:
            child = alphabeta_value(game, game.result(state, action), depth - 1,
                                    alpha, beta, my_player, evaluate, order)
            value = max(value, child)
            alpha = max(alpha, value)
            if value >= beta:  # MIN above will never allow this branch
                break
        return value

    value = float("inf")  # MIN node
    for action in actions:
        child = alphabeta_value(game, game.result(state, action), depth - 1,
                                alpha, beta, my_player, evaluate, order)
        value = min(value, child)
        beta = min(beta, value)
        if value <= alpha:  # MAX above will never allow this branch
            break
    return value


def minimax_decision(game, state, depth, evaluate, prune=True, order=True):
    """Return the best action for the player whose turn it is in `state`.

    prune=True uses Alpha-Beta, prune=False uses plain minimax (for comparison).
    order=True tries the most promising actions first.
    """
    my_player = game.player(state)
    actions = game.actions(state)
    if order:
        actions = order_actions(game, state, actions, my_player)

    best_action = None
    best_value = float("-inf")
    for action in actions:
        next_state = game.result(state, action)
        if prune:
            value = alphabeta_value(game, next_state, depth - 1, best_value,
                                    float("inf"), my_player, evaluate, order)
        else:
            value = minimax_value(game, next_state, depth - 1, my_player, evaluate)
        if value > best_value:
            best_value, best_action = value, action
    return best_action