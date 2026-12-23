"""Shared constants for the whole project."""

# ==============================================================================
# [EN] Module: game/constants.py — Shared board dimensions, edge kinds, and cell values
# [AR] الملف: الثوابت المشتركة لأبعاد اللوحة وأنواع الأضلاع وقيم الخانات في المشروع كله
# ==============================================================================

# [EN] Number of box rows and columns (a 3x3 box grid has 4x4 dots and 24 edges).
# [AR] عدد صفوف وأعمدة الصناديق؛ شبكة ثلاثة في ثلاثة تحتوي على أربع نقاط في أربع نقاط وأربعة وعشرين ضلعاً
ROWS = 3   # number of box rows
COLS = 3   # number of box columns

# Edge kind used in actions (kind,r,c)
# kind -> H or V
# [EN] Edge orientation tokens used inside action tuples: ('H', r, c) or ('V', r, c).
# [AR] رموز اتجاه الضلع المستخدمة داخل كل حركة؛ الأول للأفقي والثاني للرأسي
HORIZONTAL = 'H'
VERTICAL = 'V'

# Box owner values -> 0 = empty  1 or 2 the player who own the box
# [EN] Marker for an unowned box; owned boxes store player number 1 or 2.
# [AR] قيمة تمثل الصندوق الفارغ الذي لم يملكه أي لاعب بعد؛ بينما الصندوق المكتمل يخزن رقم اللاعب
EMPTY = 0
