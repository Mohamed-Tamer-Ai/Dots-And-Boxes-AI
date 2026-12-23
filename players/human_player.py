# ==============================================================================
# [EN] Module: players/human_player.py — Human player delegating input to the UI
# [AR] الملف: تمثيل اللاعب البشري الذي يحصل على حركته من واجهة المستخدم سواء رسومية أو نصية
# ==============================================================================

from players.base_player import BasePlayer


# [EN] Concrete player that asks whichever UI is plugged in (CLI or GUI) for a move.
# [AR] صنف يمثل اللاعب البشري ويطلب الحركة من الواجهة النشطة حالياً دون الارتباط بنوع محدد منها
class HumanPlayer(BasePlayer):
    """Represent a human player. The move is read through the UI."""

    # [EN] Inject the UI dependency (ui.cli module or ui.gui.GUI instance).
    # [AR] تمرير كائن الواجهة وتخزينه لاستخدامه لاحقاً عند طلب حركة اللاعب
    def __init__(self, ui):
        """Store the UI used to ask the human for a move."""
        self.ui = ui

    # [EN] Fetch legal actions via Game contract and forward them to ui.get_move().
    # [AR] جلب الحركات القانونية من اللعبة ثم إرسالها إلى الواجهة ليختار الإنسان واحدة منها
    def choose_action(self, game, state):
        """Ask the UI for a move among the legal actions."""
        legal_actions = game.actions(state)

        # [EN] Defensive check: never prompt the user if no moves exist.
        # [AR] تحقق احترازي لعدم سؤال المستخدم إذا لم تتبق أي حركات متاحة
        if not legal_actions:
            raise ValueError("No legal actions available.")

        # [EN] Delegate input reading and validation to the active UI frontend.
        # [AR] تفويض قراءة الحركة والتحقق من صحتها إلى الواجهة النشطة
        return self.ui.get_move(state, legal_actions)
