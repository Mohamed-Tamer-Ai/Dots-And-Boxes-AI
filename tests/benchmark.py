"""Benchmark: speed of the AI levels and strength of each level against the others.

Run: python tests/benchmark.py          (default 10 games per pairing)
     python tests/benchmark.py 20       (20 games per pairing)
"""

# ==============================================================================
# [EN] Module: tests/benchmark.py — Speed profiler, pruning speedup & level tournament
# [AR] الملف: أداة قياس سرعة مستويات الذكاء الاصطناعي وأثر التقليم وقوة كل مستوى ضد الآخر
# ==============================================================================

import os
import sys
import time

# [EN] Add project root to sys.path so benchmark.py can run from any directory.
# [AR] إضافة مجلد المشروع الرئيسي لمسار البحث لتشغيل أداة القياس من أي مكان
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai.difficulty import DIFFICULTY_LEVELS
from ai.evaluation import evaluate
from ai.minimax import minimax_decision
from game.dots_and_boxes import DotsAndBoxes
from players.ai_player import AIPlayer


# [EN] Measure wall-clock seconds (perf_counter) required to choose the opening move.
# [AR] قياس الزمن الفعلي اللازم لاختيار أول حركة في المباراة بدقة عالية
def time_first_move(game, depth, prune):
    """Seconds needed to choose the first move of the game."""
    state = game.initial_state()
    start = time.perf_counter()
    minimax_decision(game, state, depth, evaluate, prune=prune)
    return time.perf_counter() - start


# [EN] Play one self-play game per difficulty level and report average/slowest move latency.
# [AR] لعب مباراة كاملة لكل مستوى ضد نفسه وحساب متوسط وأبطأ زمن لكل حركة
def speed_per_level(game):
    """Time per move of each level over one full game against itself (average and slowest)."""
    print("== Time per move (one full game, level vs itself) ==")
    for level in DIFFICULTY_LEVELS:
        player = AIPlayer(level)
        state, times = game.initial_state(), []
        while not game.is_terminal(state):
            start = time.perf_counter()
            action = player.choose_action(game, state)
            times.append(time.perf_counter() - start)
            state = game.result(state, action)
        print(f"{level:7s} depth {DIFFICULTY_LEVELS[level]['depth']}: "
              f"average {sum(times) / len(times):.3f}s, slowest {max(times):.3f}s, moves {len(times)}")


# [EN] Compare plain Minimax vs Alpha-Beta + move ordering at the same search depth.
# [AR] مقارنة زمن البحث الصريح ضد التقليم مع ترتيب الحركات عند نفس العمق لقياس معامل التسريع
def pruning_effect(game, depth=3):
    """Same depth, same answer quality: plain Minimax against Alpha-Beta with move ordering."""
    print(f"\n== Alpha-Beta effect (first move, depth {depth}) ==")
    plain = time_first_move(game, depth, prune=False)
    pruned = time_first_move(game, depth, prune=True)
    print(f"plain Minimax : {plain:.2f}s")
    print(f"Alpha-Beta    : {pruned:.2f}s   ({plain / pruned:.1f}x faster)")


# [EN] Headless match runner returning final (score_p1, score_p2) tuple with no UI delays.
# [AR] تشغيل مباراة كاملة بدون واجهة رسومية أو تأخير زمني وإرجاع النتيجة النهائية للاعبين
def play_one(game, player1, player2):
    """Play one game and return (score of player 1, score of player 2)."""
    players = {1: player1, 2: player2}
    state = game.initial_state()
    while not game.is_terminal(state):
        state = game.result(state, players[game.player(state)].choose_action(game, state))
    return state.scores


# [EN] Play `games` matches alternating who moves first to eliminate first-mover bias.
# [AR] إقامة عدة مباريات بين مستويين مع تبادل البداية في كل جولة لضمان عدالة المقارنة
def match(game, level_a, level_b, games):
    """level_a against level_b; they swap who moves first every game. Returns (wins a, wins b, draws)."""
    a, b = AIPlayer(level_a), AIPlayer(level_b)
    wins_a = wins_b = draws = 0
    for i in range(games):
        if i % 2 == 0:
            s1, s2 = play_one(game, a, b)
            score_a, score_b = s1, s2
        else:
            s1, s2 = play_one(game, b, a)
            score_a, score_b = s2, s1
        if score_a > score_b:
            wins_a += 1
        elif score_b > score_a:
            wins_b += 1
        else:
            draws += 1
    return wins_a, wins_b, draws


# [EN] Round-robin tournament printing win-loss-draw counts for every pair of AI levels.
# [AR] دوري كامل بين جميع مستويات الصعوبة لطباعة عدد مرات الفوز والخسارة والتعادل لكل مواجهة
def strength(game, games):
    levels = list(DIFFICULTY_LEVELS)
    print(f"\n== Strength ({games} games per pairing, sides swapped) ==")
    for i in range(len(levels)):
        for j in range(i + 1, len(levels)):
            start = time.perf_counter()
            wa, wb, d = match(game, levels[j], levels[i], games)
            print(f"{levels[j]:7s} vs {levels[i]:7s}: {wa}-{wb} (draws {d})   [{time.perf_counter() - start:.0f}s]")


# [EN] Entry point accepting optional CLI argument for games per pairing (default 10).
# [AR] نقطة تشغيل أداة القياس مع إمكانية تمرير عدد المباريات لكل مواجهة من سطر الأوامر
if __name__ == "__main__":
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    game = DotsAndBoxes()
    speed_per_level(game)
    pruning_effect(game)
    strength(game, games)
