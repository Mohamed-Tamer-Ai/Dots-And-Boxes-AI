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

# ==============================================================================
# [EN] Module: ai/difficulty.py — Tuned search depth and randomness per AI tier
# [AR] الملف: إعدادات عمق البحث ونسبة العشوائية لكل مستوى صعوبة في الذكاء الاصطناعي
# ==============================================================================

# [EN] Dictionary mapping difficulty name -> {search depth, random move probability}.
# [AR] قاموس يربط كل مستوى صعوبة بعمق البحث الأمامي واحتمالية لعب حركة عشوائية لإحداث تفاوت طبيعي في القوة
DIFFICULTY_LEVELS = {
    # [EN] Easy: shallow lookahead (1 ply) and 40% random mistakes for beginners.
    # [AR] المستوى السهل: ينظر خطوة واحدة للأمام مع احتمال خطأ عشوائي مرتفع يناسب المبتدئين
    "easy": {"depth": 1, "random_chance": 0.4},
    # [EN] Medium: 3-ply deterministic Alpha-Beta search.
    # [AR] المستوى المتوسط: بحث حتمي لثلاث خطوات للأمام دون أي عشوائية
    "medium": {"depth": 3, "random_chance": 0.0},
    # [EN] Hard: 5-ply deterministic Alpha-Beta search (captures bonus-turn chains).
    # [AR] المستوى الصعب: بحث عميق لخمس خطوات متتالية للأمام يشمل سلاسل الأدوار الإضافية
    "hard": {"depth": 5, "random_chance": 0.0},
}
