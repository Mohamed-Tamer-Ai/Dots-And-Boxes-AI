# ==============================================================================
# [EN] Module: game/game_interface.py — Abstract Game Contract (6 required methods)
# [AR] الملف: الواجهة المجردة التي تمثل عقد اللعبة المكون من ست دوال أساسية
# ==============================================================================

# [EN] ABC (Abstract Base Class) enforces that subclasses implement every contract method.
# [AR] استيراد أدوات الصنف المجرد لضمان التزام أي لعبة بتنفيذ جميع الدوال المطلوبة في العقد
from abc import ABC, abstractmethod


# [EN] AI search and game loop depend ONLY on this interface (Dependency Inversion).
# [AR] يعتمد محرك الذكاء الاصطناعي وحلقة اللعب على هذه الواجهة فقط لفصل المنطق عن القواعد
class Game(ABC):
    """Interface between a game and the AI. The AI talks to the game only through these methods."""

    # [EN] Contract 1: Create and return the starting State of the game.
    # [AR] الدالة الأولى: إنشاء وإرجاع حالة البداية الفارغة للعبة
    @abstractmethod
    def initial_state(self):
        """Return the starting state of the game."""

    # [EN] Contract 2: Return the active player ID (1 or 2) for the given state.
    # [AR] الدالة الثانية: إرجاع رقم اللاعب صاحب الدور الحالي في هذه الحالة
    @abstractmethod
    def player(self, state):
        """Return the player whose turn it is in this state (1 or 2)."""

    # [EN] Contract 3: Return a list of all legal actions available from state.
    # [AR] الدالة الثالثة: إرجاع قائمة بكل الحركات القانونية المتاحة حالياً
    @abstractmethod
    def actions(self, state):
        """Return a list of all legal actions in this state."""

    # [EN] Contract 4: Transition model — apply action and return a brand-new State.
    # [AR] الدالة الرابعة: نموذج الانتقال؛ تطبيق الحركة وإرجاع حالة جديدة تماماً دون تعديل القديمة
    @abstractmethod
    def result(self, state, action):
        """Return a NEW state after applying the action. Never modify the old state."""

    # [EN] Contract 5: Terminal test — check whether the game has ended.
    # [AR] الدالة الخامسة: اختبار النهاية لمعرفة هل انتهت المباراة أم لا
    @abstractmethod
    def is_terminal(self, state):
        """Return True if the game is over."""

    # [EN] Contract 6: Utility function — numeric payoff for `player` in this state.
    # [AR] الدالة السادسة: دالة المنفعة التي تحسب الفارق في الصناديق لصالح اللاعب المطلوب
    @abstractmethod
    def utility(self, state, player):
        """Return the box difference from the point of view of `player` (own boxes - opponent boxes)."""
