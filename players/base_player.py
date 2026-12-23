# ==============================================================================
# [EN] Module: players/base_player.py — Abstract-style BasePlayer interface
# [AR] الملف: الصنف الأساسي الذي يشترك فيه جميع اللاعبين سواء كانوا بشراً أو ذكاءً اصطناعياً
# ==============================================================================


# [EN] Polymorphic base class so play_game() treats human and AI players identically.
# [AR] صنف أب يسمح لحلقة اللعب بالتعامل مع اللاعب البشري والذكاء الاصطناعي بنفس الطريقة دون تفرقة
class BasePlayer:
    """Base class for all players."""

    # [EN] Subclasses must override this method and return a legal action for state.
    # [AR] يجب على كل صنف يرث من هذا الصنف أن يعيد تنفيذ هذه الدالة لإرجاع حركة قانونية
    def choose_action(self, game, state):
        """Choose an action from the available legal actions."""
        # [EN] Guard ensuring BasePlayer is never used directly without overriding.
        # [AR] رفع خطأ لتنبيه المبرمج بأن هذه الدالة يجب تنفيذها داخل الأصناف الفرعية فقط
        raise NotImplementedError
