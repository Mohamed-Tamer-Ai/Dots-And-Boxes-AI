# ==============================================================================
# [EN] Module: players/ai_player.py — AI player connecting difficulty to Minimax
# [AR] الملف: وكيل الذكاء الاصطناعي الذي يربط مستوى الصعوبة بخوارزمية البحث التنافسي
# ==============================================================================

import random

from players.base_player import BasePlayer
from ai.minimax import minimax_decision
from ai.evaluation import evaluate
from ai.difficulty import DIFFICULTY_LEVELS


# [EN] AI agent implementing BasePlayer; uses Alpha-Beta Minimax with optional randomness.
# [AR] وكيل ذكاء اصطناعي يتبع نفس واجهة اللاعبين ويستخدم البحث التنافسي مع إمكانية إضافة عشوائية
class AIPlayer(BasePlayer):
    """Represent an AI player using the Minimax algorithm."""

    # [EN] Validate and store the chosen difficulty tier ('easy', 'medium', or 'hard').
    # [AR] التحقق من صحة مستوى الصعوبة المختار وتخزينه داخل الوكيل
    def __init__(self, difficulty="medium"):
        """Initialize the AI player with a difficulty level."""

        if difficulty not in DIFFICULTY_LEVELS:
            raise ValueError("Invalid difficulty level.")

        self.difficulty = difficulty

    # [EN] Pick a random legal move with probability random_chance; otherwise run Minimax.
    # [AR] اختيار حركة عشوائية حسب نسبة الخطأ المحددة للمستوى وإلا تشغيل خوارزمية البحث لاختيار أفضل حركة
    def choose_action(self, game, state):
        """Choose an action using Minimax, or a random legal one with the level's random_chance."""

        settings = DIFFICULTY_LEVELS[self.difficulty]

        # [EN] Random move branch used by Easy mode so beginners can win sometimes.
        # [AR] مسار الحركة العشوائية المستخدم في المستوى السهل لإعطاء اللاعبين الجدد فرصة للفوز
        if random.random() < settings.get("random_chance", 0.0):
            return random.choice(game.actions(state))

        # [EN] Run depth-limited Minimax with Alpha-Beta pruning and move ordering (defaults).
        # [AR] استدعاء خوارزمية البحث التنافسي محددة العمق مع التقليم وترتيب الحركات ودالة التقييم
        return minimax_decision(
            game,
            state,
            settings["depth"],
            evaluate
        )
