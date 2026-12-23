# ==============================================================================
# [EN] Module: game/state.py — Immutable State data structure (Value Object)
# [AR] الملف: تمثيل حالة اللعبة ككائن بيانات ثابت غير قابل للتعديل
# ==============================================================================

# [EN] dataclass decorator auto-generates __init__, __repr__, and __eq__ cleanly.
# [AR] استيراد أداة إنشاء أصناف البيانات التي تولد الدوال الأساسية تلقائياً
from dataclasses import dataclass


# [EN] frozen=True makes State immutable so Minimax search cannot mutate older states.
# [AR] تفعيل وضع التجميد يجعل الحالة غير قابلة للتعديل حتى لا يفسد البحث التراجعي الحالات السابقة
@dataclass(frozen=True)
class State:
    """Game state (immutable). Data only, no logic."""
    # [EN] h_edges: (ROWS+1) x COLS nested tuple of 0 (missing) or 1 (drawn).
    # [AR] الأضلاع الأفقية: صف واحد زائد عن عدد صفوف الصناديق؛ صفر يعني غير مرسوم وواحد يعني مرسوم
    h_edges: tuple   # (R+1) x C, each item is 0 or 1
    # [EN] v_edges: ROWS x (COLS+1) nested tuple of 0 (missing) or 1 (drawn).
    # [AR] الأضلاع الرأسية: عمود واحد زائد عن عدد أعمدة الصناديق؛ صفر يعني غير مرسوم وواحد يعني مرسوم
    v_edges: tuple   # R x (C+1), each item is 0 or 1
    # [EN] boxes: ROWS x COLS nested tuple storing EMPTY (0), player 1, or player 2.
    # [AR] الصناديق: شبكة تخزن صفر للصندوق الفارغ أو رقم اللاعب المالك للصندوق
    boxes: tuple     # R x C, 0 = empty, 1 or 2 = owner of the box
    # [EN] scores: 2-tuple (score_p1, score_p2) tracking captured box counts.
    # [AR] النتيجة: زوج أرقام يحفظ عدد الصناديق التي كسبها اللاعب الأول ثم اللاعب الثاني
    scores: tuple    # (score_p1, score_p2)
    # [EN] player: int (1 or 2) indicating whose turn it is to move next.
    # [AR] اللاعب الحالي: رقم اللاعب الذي حان دوره في اللعب الآن
    player: int      # 1 or 2, the player whose turn it is
