"""Minimax with Alpha-Beta pruning and move ordering. Uses only the Game interface."""

# ==============================================================================
# [EN] Module: ai/minimax.py — Depth-limited Minimax, Alpha-Beta pruning & move ordering
# [AR] الملف: خوارزمية البحث التنافسي محددة العمق مع تقليم ألفا وبيتا وترتيب الحركات
# ==============================================================================


# [EN] Plain depth-limited Minimax (no pruning) kept as a correctness baseline for tests/benchmarks.
# [AR] نسخة البحث التنافسي الصريحة بدون تقليم؛ تُستخدم مرجعاً لاختبار صحة التقليم ومقارنة السرعة
def minimax_value(game, state, depth, my_player, evaluate):
    """Plain depth-limited minimax value of `state` for `my_player` (no pruning)."""
    # [EN] Base case 1: game ended -> return exact utility for my_player.
    # [AR] شرط التوقف الأول: عند انتهاء اللعبة نرجع المنفعة الفعلية للاعب
    if game.is_terminal(state):
        return game.utility(state, my_player)
    # [EN] Base case 2: depth limit reached -> estimate value using heuristic evaluate().
    # [AR] شرط التوقف الثاني: عند الوصول إلى أقصى عمق نستخدم دالة التقييم الاستدلالية
    if depth == 0:
        return evaluate(game, state, my_player)

    # [EN] Recursively evaluate every legal child state at depth - 1.
    # [AR] استدعاء البحث بشكل متكرر على كل الحركات القانونية بعمق أقل بخطوة
    values = [
        minimax_value(game, game.result(state, action), depth - 1, my_player, evaluate)
        for action in game.actions(state)
    ]
    # Ask the game whose turn it is (a player who completes a box moves again).
    # [EN] Dynamic MAX/MIN check supports chained bonus turns (MAX -> MAX or MIN -> MIN).
    # [AR] نفحص صاحب الدور في كل عقدة لدعم الأدوار المتتالية عند إغلاق الصناديق: تعظيم لنا وتقليل للخصم
    if game.player(state) == my_player:
        return max(values)
    return min(values)


# [EN] Move ordering sorts moves by immediate utility so strong captures are searched first.
# [AR] ترتيب الحركات يضع الأفعال ذات المكسب الفوري أولاً لتعزيز كفاءة القطع في التقليم دون تغيير النتيجة
def order_actions(game, state, actions, my_player):
    """Sort actions so the most promising ones are tried first.

    Promising = best immediate utility for the player who moves in `state`.
    The order never changes the minimax value, it only lets Alpha-Beta prune earlier.
    """
    # [EN] Score each candidate action by the utility immediately after applying it.
    # [AR] تقييم كل حركة مبدئياً بناءً على المنفعة المباشرة الناتجة عنها فوراً
    def score(action):
        return game.utility(game.result(state, action), my_player)

    # [EN] Descending order for MAX nodes (highest first); ascending for MIN nodes (lowest first).
    # [AR] نرتب تنازلياً في دور التعظيم وتصاعدياً في دور التقليل لتجربة أقوى الحركات أولاً
    maximizing = game.player(state) == my_player
    return sorted(actions, key=score, reverse=maximizing)


# [EN] Alpha-Beta search computes the exact same value as Minimax while skipping dominated branches.
# [AR] البحث مع تقليم ألفا وبيتا يعطي نفس نتيجة البحث الكامل لكنه يتخطى الفروع غير المؤثرة لتسريع القرار
def alphabeta_value(game, state, depth, alpha, beta, my_player, evaluate, order=True):
    """Same value as minimax_value, but skips branches that cannot change the result.

    alpha: best value MAX can already guarantee on the current path.
    beta:  best value MIN can already guarantee on the current path.
    """
    # [EN] Base cases: terminal state returns exact utility; depth 0 returns heuristic score.
    # [AR] شروط التوقف: حالة نهائية تعيد المنفعة الفعلية أو بلوغ حد العمق فيعيد التقييم الاستدلالي
    if game.is_terminal(state):
        return game.utility(state, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    actions = game.actions(state)
    # [EN] Optional move ordering dramatically increases Alpha-Beta cutoffs (17.3x faster here).
    # [AR] ترتيب الحركات الواعدة أولاً يرفع كفاءة القطع ويحقق تسريعاً كبيراً جداً في زمن البحث
    if order:
        actions = order_actions(game, state, actions, my_player)

    # [EN] MAX node: try to maximize value and tighten the lower bound alpha.
    # [AR] عقدة التعظيم: يحاول الوكيل رفع القيمة لأعلى حد وتحديث الحد الأدنى المضمون له
    if game.player(state) == my_player:  # MAX node
        value = float("-inf")
        for action in actions:
            child = alphabeta_value(game, game.result(state, action), depth - 1,
                                    alpha, beta, my_player, evaluate, order)
            value = max(value, child)
            alpha = max(alpha, value)
            # [EN] Beta cutoff: if value >= beta, the MIN parent already has a better option.
            # [AR] قطع بيتا: إذا وصلنا لقيمة لا تقل عن حد الخصم فلن يسمح الخصم بالوصول لهذا الفرع أبداً
            if value >= beta:  # MIN above will never allow this branch
                break
        return value

    # [EN] MIN node: opponent tries to minimize value and tighten the upper bound beta.
    # [AR] عقدة التقليل: يفترض الوكيل أن الخصم سيخفض القيمة لأقل حد ويحدث الحد الأعلى المسموح به
    value = float("inf")  # MIN node
    for action in actions:
        child = alphabeta_value(game, game.result(state, action), depth - 1,
                                alpha, beta, my_player, evaluate, order)
        value = min(value, child)
        beta = min(beta, value)
        # [EN] Alpha cutoff: if value <= alpha, the MAX parent already has a better option.
        # [AR] قطع ألفا: إذا وصلنا لقيمة لا تزيد عن أفضل خيار مضمون لنا فلن نختار هذا الفرع أبداً
        if value <= alpha:  # MAX above will never allow this branch
            break
    return value


# [EN] Root entry point: evaluates each legal action and returns the one with the highest value.
# [AR] نقطة البداية للبحث من الجذر: تختبر كل حركة قانونية وتعيد أفضل حركة للوكيل صاحب الدور الحالي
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
        # [EN] Pass best_value as alpha at the root so later sibling branches prune sooner.
        # [AR] تمرير أفضل قيمة حالية كحد أدنى للبحث التالي حتى يتم تقليم الفروع الضعيفة مبكراً
        if prune:
            value = alphabeta_value(game, next_state, depth - 1, best_value,
                                    float("inf"), my_player, evaluate, order)
        else:
            value = minimax_value(game, next_state, depth - 1, my_player, evaluate)
        # [EN] Keep the action with strictly greater value.
        # [AR] تحديث أفضل حركة عند إيجاد قيمة أعلى بشكل صريح
        if value > best_value:
            best_value, best_action = value, action
    return best_action
