"""Heuristic evaluation of a Dots and Boxes state, used by Minimax at the depth limit.

Talks to the game only through the Game interface (see CONTRACT.md).

Score convention (matches ai/minimax.py):
- The score is measured in boxes, the same unit as game.utility().
- Higher = better for `player`, lower = better for the opponent.
"""

# ==============================================================================
# [EN] Module: ai/evaluation.py — Contract-only heuristic evaluation function
# [AR] الملف: دالة التقييم الاستدلالية لحالة اللعبة عند الوصول إلى حد العمق في البحث
# ==============================================================================

# A box that can be completed right now is counted as half a box:
# the player to move will usually take it, but it is not certain yet.
# [EN] Weight (0.5 box) given to each 3-sided box that can be captured immediately.
# [AR] الوزن المعطى لكل صندوق جاهز للإغلاق الفوري؛ يُحتسب بنصف صندوق لأنه فرصة قريبة وليست محسومة بعد
CAPTURABLE_BOX_WEIGHT = 0.5


# [EN] Counts capturable 3-sided boxes using ONLY the 6 Game contract methods.
# [AR] حساب عدد الصناديق المكتملة من ثلاثة أضلاع باستخدام واجهة اللعبة فقط دون قراءة تفاصيل الرقعة
def count_capturable_boxes(game, state):
    """Return how many boxes the player to move could complete right now (boxes with 3 sides drawn)."""
    mover = game.player(state)
    current_utility = game.utility(state, mover)
    count = 0
    # [EN] Try every legal move virtually; any gain in mover's utility equals boxes closed by it.
    # [AR] تجربة كل حركة متاحة افتراضياً؛ الزيادة في منفعة اللاعب تساوي عدد الصناديق التي يغلقها ذلك الضلع
    for action in game.actions(state):
        next_state = game.result(state, action)
        # The mover's utility goes up by the number of boxes this edge completes (0, 1 or 2).
        # Each box with 3 sides is completed by exactly one missing edge, so it is counted once.
        count += game.utility(next_state, mover) - current_utility
    return count


# [EN] Heuristic: current box difference +/- 0.5 * capturable boxes depending on whose turn it is.
# [AR] دالة التقييم: فارق الصناديق الحالي مضافاً إليه أو مطروحاً منه نصف عدد الصناديق الجاهزة حسب صاحب الدور
def evaluate(game, state, player):
    """Return a score for `state` from the point of view of `player` (higher = better for `player`).

    score = (own boxes - opponent boxes) + 0.5 * boxes the player to move can complete now
    The capturable boxes count as a plus if `player` moves next, and as a minus otherwise.
    """
    score = game.utility(state, player)
    # [EN] For finished games the exact utility is already final (no pending threats remain).
    # [AR] إذا انتهت اللعبة تكون النتيجة الفعلية نهائية ولا داعي لحساب أي تهديدات مستقبلية
    if game.is_terminal(state):
        return score

    capturable = count_capturable_boxes(game, state)
    # Never assume turns alternate: ask the game whose turn it is.
    # [EN] Add bonus if `player` can capture them next; subtract if the opponent gets them.
    # [AR] نضيف القيمة لصالحنا إذا كان الدور لنا ونطرحها كعقوبة إذا كان الدور للخصم لمنع إهدائه صناديق جاهزة
    if game.player(state) == player:
        score += CAPTURABLE_BOX_WEIGHT * capturable
    else:
        score -= CAPTURABLE_BOX_WEIGHT * capturable
    return score
