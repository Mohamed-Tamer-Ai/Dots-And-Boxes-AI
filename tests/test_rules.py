"""Tests for the game rules (game/dots_and_boxes.py). Run: python tests/test_rules.py"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.constants import COLS, EMPTY, HORIZONTAL, ROWS, VERTICAL
from game.dots_and_boxes import DotsAndBoxes
from game.game_interface import Game

TOTAL_EDGES = (ROWS + 1) * COLS + ROWS * (COLS + 1)   # 24 for a 3x3 board
TOTAL_BOXES = ROWS * COLS


def play(game, state, moves):
    """Apply a list of actions one after another and return the final state."""
    for action in moves:
        state = game.result(state, action)
    return state


def test_is_a_game():
    assert isinstance(DotsAndBoxes(), Game)


def test_initial_state():
    game = DotsAndBoxes()
    state = game.initial_state()
    assert game.player(state) == 1
    assert state.scores == (0, 0)
    assert len(game.actions(state)) == TOTAL_EDGES
    assert not game.is_terminal(state)
    assert all(owner == EMPTY for row in state.boxes for owner in row)


def test_actions_are_unique_and_well_formed():
    game = DotsAndBoxes()
    actions = game.actions(game.initial_state())
    assert len(set(actions)) == len(actions)
    for kind, row, col in actions:
        assert kind in (HORIZONTAL, VERTICAL)
        if kind == HORIZONTAL:
            assert 0 <= row <= ROWS and 0 <= col < COLS
        else:
            assert 0 <= row < ROWS and 0 <= col <= COLS


def test_result_does_not_change_the_old_state():
    game = DotsAndBoxes()
    start = game.initial_state()
    before = (start.h_edges, start.v_edges, start.boxes, start.scores, start.player)
    new = game.result(start, (HORIZONTAL, 0, 0))
    assert (start.h_edges, start.v_edges, start.boxes, start.scores, start.player) == before
    assert new is not start
    assert len(game.actions(new)) == TOTAL_EDGES - 1
    assert (HORIZONTAL, 0, 0) not in game.actions(new)


def test_turn_passes_when_no_box_is_completed():
    game = DotsAndBoxes()
    state = game.result(game.initial_state(), (HORIZONTAL, 0, 0))
    assert game.player(state) == 2
    assert state.scores == (0, 0)


def test_completing_a_box_scores_and_keeps_the_turn():
    game = DotsAndBoxes()
    # three sides of box (0, 0) are drawn, nobody has completed anything yet
    state = play(game, game.initial_state(), [(HORIZONTAL, 0, 0), (VERTICAL, 0, 0), (HORIZONTAL, 1, 0)])
    assert state.scores == (0, 0)
    mover = game.player(state)
    state = game.result(state, (VERTICAL, 0, 1))          # 4th side
    assert state.boxes[0][0] == mover
    assert state.scores[mover - 1] == 1
    assert game.player(state) == mover                    # extra turn


def test_one_move_can_complete_two_boxes():
    game = DotsAndBoxes()
    # boxes (0,0) and (0,1) both miss only the edge between them: V 0 1
    setup = [(HORIZONTAL, 0, 0), (VERTICAL, 0, 0), (HORIZONTAL, 1, 0),
             (HORIZONTAL, 0, 1), (VERTICAL, 0, 2), (HORIZONTAL, 1, 1)]
    state = play(game, game.initial_state(), setup)
    assert state.scores == (0, 0)
    mover = game.player(state)
    state = game.result(state, (VERTICAL, 0, 1))
    assert state.boxes[0][0] == mover and state.boxes[0][1] == mover
    assert state.scores[mover - 1] == 2
    assert game.player(state) == mover


def test_illegal_moves_raise_value_error():
    game = DotsAndBoxes()
    state = game.result(game.initial_state(), (HORIZONTAL, 0, 0))
    bad_actions = [
        (HORIZONTAL, 0, 0),             # already drawn
        (HORIZONTAL, ROWS + 1, 0),      # row out of range
        (HORIZONTAL, 0, COLS),          # column out of range for H
        (VERTICAL, ROWS, 0),            # row out of range for V
        (VERTICAL, 0, COLS + 1),        # column out of range
        ("X", 0, 0),                    # unknown kind
    ]
    for action in bad_actions:
        try:
            game.result(state, action)
        except ValueError:
            continue
        raise AssertionError(f"{action} should be illegal")


def test_utility_is_own_boxes_minus_opponent_boxes():
    game = DotsAndBoxes()
    state = play(game, game.initial_state(), [(HORIZONTAL, 0, 0), (VERTICAL, 0, 0), (HORIZONTAL, 1, 0)])
    mover = game.player(state)
    state = game.result(state, (VERTICAL, 0, 1))
    assert game.utility(state, mover) == 1
    assert game.utility(state, 3 - mover) == -1


def test_random_games_follow_the_rules():
    game = DotsAndBoxes()
    rng = random.Random(0)
    for _ in range(200):
        state = game.initial_state()
        moves = 0
        while not game.is_terminal(state):
            before_total = sum(state.scores)
            player = game.player(state)
            action = rng.choice(game.actions(state))
            state = game.result(state, action)
            moves += 1
            gained = sum(state.scores) - before_total
            # a player who gained boxes moves again, otherwise the turn passes
            assert game.player(state) == (player if gained > 0 else 3 - player) or game.is_terminal(state)
            assert gained in (0, 1, 2)
        assert moves == TOTAL_EDGES                      # every edge is drawn exactly once
        assert sum(state.scores) == TOTAL_BOXES
        assert len(game.actions(state)) == 0
        assert game.utility(state, 1) == -game.utility(state, 2)
        for r in range(ROWS):                            # every box has an owner and all 4 sides
            for c in range(COLS):
                assert state.boxes[r][c] in (1, 2)
                assert state.h_edges[r][c] and state.h_edges[r + 1][c]
                assert state.v_edges[r][c] and state.v_edges[r][c + 1]


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_") and callable(fn)]
    for name, fn in tests:
        fn()
        print(f"OK   {name}")
    print(f"\nAll {len(tests)} tests passed.")
