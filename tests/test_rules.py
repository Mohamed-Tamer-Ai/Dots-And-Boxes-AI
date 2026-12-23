"""Tests for the game rules (game/dots_and_boxes.py). Run: python tests/test_rules.py"""

# ==============================================================================
# [EN] Module: tests/test_rules.py — Automated rule tests + 200 random full games
# [AR] الملف: اختبارات آلية للتحقق من صحة قواعد اللعبة وثبات الحالة ومحاكاة مئتي مباراة عشوائية
# ==============================================================================

import os
import random
import sys

# [EN] Add project root to sys.path so this script runs cleanly from any working directory.
# [AR] إضافة المجلد الرئيسي لمسار البحث حتى يعمل ملف الاختبار من أي مكان
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.constants import COLS, EMPTY, HORIZONTAL, ROWS, VERTICAL
from game.dots_and_boxes import DotsAndBoxes
from game.game_interface import Game

# [EN] Total edges on a 3x3 box grid: 4*3 horizontal (12) + 3*4 vertical (12) = 24.
# [AR] إجمالي عدد الأضلاع في لوحة ثلاثة في ثلاثة: اثنا عشر ضلعاً أفقياً واثنا عشر رأسياً
TOTAL_EDGES = (ROWS + 1) * COLS + ROWS * (COLS + 1)   # 24 for a 3x3 board
TOTAL_BOXES = ROWS * COLS


# [EN] Test helper applying a sequence of moves sequentially to reach a target board state.
# [AR] دالة مساعدة لتنفيذ سلسلة من الحركات المتتالية للوصول لحالة اختبار محددة
def play(game, state, moves):
    """Apply a list of actions one after another and return the final state."""
    for action in moves:
        state = game.result(state, action)
    return state


# [EN] Verify DotsAndBoxes satisfies the abstract Game contract via isinstance().
# [AR] التأكد من أن صنف اللعبة يطبق الواجهة المجردة بشكل صحيح
def test_is_a_game():
    assert isinstance(DotsAndBoxes(), Game)


# [EN] Verify initial board starts empty, player 1 goes first, and all 24 edges are legal.
# [AR] التحقق من أن الحالة الابتدائية فارغة وتبدأ عند اللاعب الأول مع توفر كل الأضلاع القانونية
def test_initial_state():
    game = DotsAndBoxes()
    state = game.initial_state()
    assert game.player(state) == 1
    assert state.scores == (0, 0)
    assert len(game.actions(state)) == TOTAL_EDGES
    assert not game.is_terminal(state)
    assert all(owner == EMPTY for row in state.boxes for owner in row)


# [EN] Verify every generated action is unique, correctly typed, and inside board bounds.
# [AR] التحقق من عدم تكرار الحركات القانونية وأن كل حركة داخل الحدود الصحيحة للوحة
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


# [EN] Verify State immutability: result() returns a new object without modifying the old one.
# [AR] التحقق من ثبات الحالة: تنفيذ أي حركة ينتج كائناً جديداً دون أي تعديل على الحالة القديمة
def test_result_does_not_change_the_old_state():
    game = DotsAndBoxes()
    start = game.initial_state()
    before = (start.h_edges, start.v_edges, start.boxes, start.scores, start.player)
    new = game.result(start, (HORIZONTAL, 0, 0))
    assert (start.h_edges, start.v_edges, start.boxes, start.scores, start.player) == before
    assert new is not start
    assert len(game.actions(new)) == TOTAL_EDGES - 1
    assert (HORIZONTAL, 0, 0) not in game.actions(new)


# [EN] Verify turn switches from player 1 to player 2 when no box is completed.
# [AR] التحقق من انتقال الدور للاعب الثاني عندما لا يتم إغلاق أي صندوق
def test_turn_passes_when_no_box_is_completed():
    game = DotsAndBoxes()
    state = game.result(game.initial_state(), (HORIZONTAL, 0, 0))
    assert game.player(state) == 2
    assert state.scores == (0, 0)


# [EN] Verify closing the 4th side of one box awards +1 score and grants a bonus turn.
# [AR] التحقق من أن إغلاق الضلع الرابع لصندوق يمنح نقطة ويبقي الدور عند نفس اللاعب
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


# [EN] Verify a shared middle edge can close two adjacent boxes simultaneously (+2 and extra turn).
# [AR] التحقق من أن رسم ضلع مشترك واحد يمكنه إغلاق صندوقين معاً ومنح نقطتين ودور إضافي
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


# [EN] Verify duplicate edges, out-of-bounds coordinates, and unknown kinds raise ValueError.
# [AR] التحقق من رفض الحركات المكررة أو الخارجة عن الحدود أو ذات النوع المجهول عبر رفع خطأ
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


# [EN] Verify utility(s, p) = own_boxes - opponent_boxes (strictly zero-sum).
# [AR] التحقق من أن دالة المنفعة تحسب فرق الصناديق وأنها صفرية المجموع بين اللاعبين
def test_utility_is_own_boxes_minus_opponent_boxes():
    game = DotsAndBoxes()
    state = play(game, game.initial_state(), [(HORIZONTAL, 0, 0), (VERTICAL, 0, 0), (HORIZONTAL, 1, 0)])
    mover = game.player(state)
    state = game.result(state, (VERTICAL, 0, 1))
    assert game.utility(state, mover) == 1
    assert game.utility(state, 3 - mover) == -1


# [EN] Fuzz test: play 200 seeded random full games and assert all invariants hold every turn.
# [AR] اختبار شامل: محاكاة مئتي مباراة عشوائية كاملة للتأكد من ثبات جميع القواعد في كل خطوة حتى النهاية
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
        # [EN] Final assertions: 24 edges drawn, 9 boxes owned, 0 legal moves, zero-sum utility.
        # [AR] تحقق نهائي: رسم جميع الأضلاع وامتلاك كل الصناديق وعدم بقاء حركات متاحة وتطابق المنفعة المتعاكسة
        assert moves == TOTAL_EDGES                      # every edge is drawn exactly once
        assert sum(state.scores) == TOTAL_BOXES
        assert len(game.actions(state)) == 0
        assert game.utility(state, 1) == -game.utility(state, 2)
        for r in range(ROWS):                            # every box has an owner and all 4 sides
            for c in range(COLS):
                assert state.boxes[r][c] in (1, 2)
                assert state.h_edges[r][c] and state.h_edges[r + 1][c]
                assert state.v_edges[r][c] and state.v_edges[r][c + 1]


# [EN] Standalone test runner executing every function starting with 'test_'.
# [AR] مشغل اختبارات تلقائي يستدعي جميع دوال الاختبار ويطبع نتيجة كل منها
if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_") and callable(fn)]
    for name, fn in tests:
        fn()
        print(f"OK   {name}")
    print(f"\nAll {len(tests)} tests passed.")
