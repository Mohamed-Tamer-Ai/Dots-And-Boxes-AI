"""Game loop: runs one full game between two players, talking to the user only through the UI."""

# ==============================================================================
# [EN] Module: controller/game_loop.py — Controller orchestrating a single match
# [AR] الملف: وحدة التحكم المسؤولة عن إدارة دورة حياة مباراة كاملة بين لاعبين
# ==============================================================================


# [EN] Custom signal exception raised by GUI "New Game" button to abort back to menu.
# [AR] استثناء مخصص ترفعه الواجهة عند ضغط زر لعبة جديدة للعودة فوراً إلى القائمة الرئيسية
class GameRestart(Exception):
    """Raised by a UI when the user asks for a new game in the middle of a game."""


# [EN] Runs one complete game using only the 6 Game methods and the shared UI protocol.
# [AR] تشغيل مباراة كاملة بالتواصل مع اللعبة عبر العقد فقط ومع المستخدم عبر الواجهة فقط
def play_game(game, player1, player2, ui):
    """Play one game and return the final state.

    player1, player2: objects with choose_action(game, state).
    ui: a module or object with show_state, show_message and show_winner.
    """
    # [EN] Lookup dictionary mapping player ID (1 or 2) -> player object.
    # [AR] قاموس يربط رقم اللاعب بكائن اللاعب المقابل له لسهولة التبديل الديناميكي
    players = {1: player1, 2: player2}
    state = game.initial_state()
    ui.show_state(state)

    # [EN] Main turn loop: repeat until all 9 boxes are captured (terminal state).
    # [AR] الحلقة الرئيسية للمباراة: تستمر حتى تنتهي اللعبة بإغلاق جميع الصناديق
    while not game.is_terminal(state):
        # Never assume turns alternate: a player who completes a box moves again.
        # [EN] Query active player from game, request their move, and apply transition.
        # [AR] سؤال اللعبة عن صاحب الدور الفعلي ثم طلب حركته وتطبيقها للحصول على الحالة الجديدة
        current = game.player(state)
        action = players[current].choose_action(game, state)
        state = game.result(state, action)

        # [EN] Unpack edge tuple ('H'|'V', row, col) to display a readable status message.
        # [AR] تفكيك بيانات الضلع المرسوم لعرض رسالة واضحة تصف الحركة التي تم تنفيذها
        kind, row, col = action
        ui.show_message(f"Player {current} plays {kind} {row} {col}")
        # [EN] Stop immediately if this move completed the last box on the board.
        # [AR] الخروج فوراً من الحلقة إذا أنهت هذه الحركة المباراة بإغلاق آخر صندوق
        if game.is_terminal(state):
            break
        # [EN] Notify players when a box completion awards an immediate bonus turn.
        # [AR] إشعار اللاعبين عند احتفاظ اللاعب الحالي بدوره نتيجة إغلاق صندوق
        if game.player(state) == current:
            ui.show_message(f"Player {current} completed a box and plays again.")
        ui.show_state(state)

    # [EN] Announce final scores and winner, then return the terminal State.
    # [AR] عرض النتيجة النهائية وإعلان الفائز أو التعادل ثم إرجاع الحالة الأخيرة
    ui.show_winner(state)
    return state
