# ==============================================================================
# [EN] Module: game/dots_and_boxes.py — DotsAndBoxes rules implementing Game contract
# [AR] الملف: التطبيق الفعلي لقواعد لعبة النقاط والصناديق وفق عقد اللعبة المجرد
# ==============================================================================

# dots and boxes rules
# [EN] Import the abstract contract, immutable State, and shared board constants.
# [AR] استيراد الواجهة المجردة والحالة الثابتة والثوابت المشتركة للعبة
from game.game_interface import Game
from game.state import State
from game.constants import ROWS, COLS, HORIZONTAL, VERTICAL, EMPTY


# [EN] Concrete game engine: handles legality, box completion, bonus turns, and scoring.
# [AR] محرك قواعد اللعبة المسؤول عن شرعية الحركات وإغلاق الصناديق والأدوار الإضافية والنتيجة
class DotsAndBoxes(Game):
    # constructor
    # [EN] Store board dimensions (defaults to 3x3 boxes from constants.py).
    # [AR] حفظ أبعاد لوحة الصناديق وتبدأ افتراضياً بحجم ثلاثة في ثلاثة
    def __init__(self, rows = ROWS, cols = COLS):
        """Store the board size."""
        self.rows = rows
        self.cols = cols

    # contract method
    # [EN] Build an empty board of nested tuples with scores (0, 0) and player 1 first.
    # [AR] إنشاء لوحة فارغة تماماً بنتيجة صفرية لكل لاعب وبدء الدور عند اللاعب الأول
    def initial_state(self):
        """Return the empty board, player 1 to move."""
        # [EN] Horizontal edges: (rows + 1) rows x cols columns, all initialized to 0.
        # [AR] تهيئة مصفوفة الأضلاع الأفقية كلها بأصفار أي غير مرسومة
        h = tuple(tuple(0 for _ in range(self.cols)) for _ in range(self.rows + 1))
        # [EN] Vertical edges: rows rows x (cols + 1) columns, all initialized to 0.
        # [AR] تهيئة مصفوفة الأضلاع الرأسية كلها بأصفار أي غير مرسومة
        v = tuple(tuple(0 for _ in range(self.cols + 1)) for _ in range(self.rows))
        # [EN] Box owners grid: rows x cols, all initialized to EMPTY (0).
        # [AR] تهيئة شبكة ملكية الصناديق كلها بقيمة الفراغ
        b = tuple(tuple(EMPTY for _ in range(self.cols)) for _ in range(self.rows))
        return State(h_edges = h, v_edges = v, boxes = b, scores = (0, 0), player = 1)
        
    # contract method
    # [EN] Always queried by AI and game loop because completing a box grants a bonus turn.
    # [AR] إرجاع صاحب الدور الحالي؛ يعتمد عليه الذكاء الاصطناعي لأن إغلاق صندوق يمنح دوراً إضافياً
    def player(self, state):
        """Return the player whose turn it is (1 or 2)."""
        return state.player

    # internal method
    # [EN] Validate edge kind, grid bounds, and that the edge has not been drawn yet (== 0).
    # [AR] التحقق من أن نوع الضلع صحيح وأنه داخل حدود الرقعة ولم يُرسم بعد
    def _is_legal(self, state, action):
        """Return True if the edge is inside the board and not drawn yet."""
        kind, r, c = action
        # [EN] Horizontal edge bounds: 0 <= r <= rows and 0 <= c < cols.
        # [AR] فحص حدود الضلع الأفقي والتأكد من أنه غير مرسوم حالياً
        if kind == HORIZONTAL:
            return (0 <= r <= self.rows and 0 <= c < self.cols
                    and state.h_edges[r][c] == 0)
        # [EN] Vertical edge bounds: 0 <= r < rows and 0 <= c <= cols.
        # [AR] فحص حدود الضلع الرأسي والتأكد من أنه غير مرسوم حالياً
        if kind == VERTICAL:
            return (0 <= r < self.rows and 0 <= c <= self.cols
                    and state.v_edges[r][c] == 0)
        # [EN] Reject any unknown edge orientation.
        # [AR] رفض أي حركة ذات نوع غير معروف
        return False

    # contract method
    # [EN] Scan all horizontal and vertical edge positions and collect every undrawn edge.
    # [AR] مسح كل الأضلاع الأفقية والرأسية وجمع الأضلاع غير المرسومة في قائمة الحركات القانونية
    def actions(self, state):
        """Return all legal actions: every edge that is not drawn yet."""
        moves = []
        # [EN] Collect all empty horizontal edges ('H', r, c).
        # [AR] جمع كل الأضلاع الأفقية الفارغة
        for r in range(self.rows + 1):
            for c in range(self.cols):
                if state.h_edges[r][c] == 0:
                    moves.append((HORIZONTAL, r, c))
        # [EN] Collect all empty vertical edges ('V', r, c).
        # [AR] جمع كل الأضلاع الرأسية الفارغة
        for r in range(self.rows):
            for c in range(self.cols + 1):
                if state.v_edges[r][c] == 0:
                    moves.append((VERTICAL, r, c))
        return moves

    # [EN] Pure helper: returns a brand-new tuple-of-tuples with cell (r, c) flipped to 1.
    # [AR] دالة مساعدة تحافظ على ثبات الحالة؛ تنشئ نسخة جديدة من الشبكة مع رسم الضلع المطلوب فقط
    @staticmethod
    def _set(grid, r, c):
        """ Return new grid with cell (r, c) set to 1."""
        return tuple(
            tuple(1 if(i == r and j == c) else val for j, val in enumerate(row))
            for i, row in enumerate(grid))
    

    # internal method
    # [EN] Find the 1 (border edge) or 2 (interior edge) boxes touching edge (kind, r, c).
    # [AR] تحديد الصندوق أو الصندوقين المجاورين لهذا الضلع فقط بدلاً من فحص اللوحة كلها
    def _adjacent_boxes(self, kind, r, c):
        """Return the boxes (row, col) that share this edge (1 or 2 boxes)."""
        boxes = []
        # [EN] A horizontal edge borders the box above (r-1, c) and the box below (r, c).
        # [AR] الضلع الأفقي يشترك فيه الصندوق الذي فوقه والصندوق الذي تحته إن وُجدا
        if kind == HORIZONTAL:
            if r > 0:
                boxes.append((r-1, c))
            if r < self.rows:
                boxes.append((r, c))
        # [EN] A vertical edge borders the box on the left (r, c-1) and on the right (r, c).
        # [AR] الضلع الرأسي يشترك فيه الصندوق الذي على يساره والذي على يمينه إن وُجدا
        if kind == VERTICAL:
            if c > 0:
                boxes.append((r, c-1))
            if c < self.cols:
                boxes.append((r, c))
        return boxes

    # [EN] Check the 4 sides of box (r, c): top, bottom, left, and right edges must all be 1.
    # [AR] التحقق من اكتمال الأضلاع الأربعة المحيطة بالصندوق: العلوي والسفلي والأيسر والأيمن
    @staticmethod
    def _box_full(h, v, r, c):
        """Return True if all 4 edges around box (r, c) are drawn."""
        return (h[r][c] == 1 and h[r + 1][c] == 1 and
                v[r][c] == 1 and v[r][c + 1] == 1)
        
    # contract method
    # [EN] Transition model: validate move, copy edge grid, assign completed boxes, update turn.
    # [AR] نموذج الانتقال: التحقق من الحركة ورسم الضلع وفحص الصناديق المكتملة وتحديث النتيجة والدور
    def result(self, state, action):
        """Return a NEW state after drawing the edge. The old state is not changed."""
        kind, r, c = action
        # [EN] Defensive guard: reject illegal or already-drawn edges immediately.
        # [AR] حماية من الحركات الخاطئة عبر رفع خطأ إذا كان الضلع غير قانوني أو مرسوماً مسبقاً
        if not self._is_legal(state, action):
            raise ValueError(f"Illegal action {action}")
        # [EN] Mark the drawn edge in a new immutable tuple grid without altering the old state.
        # [AR] تسجيل الضلع المرسوم في شبكة جديدة ثابتة دون تعديل الحالة السابقة
        h, v = state.h_edges, state.v_edges    
        if kind == HORIZONTAL:
            h = self._set(h, r, c)
        else:
            v = self._set(v, r, c)
        # [EN] Temporarily copy boxes to mutable lists so newly captured boxes can be assigned.
        # [AR] نسخ شبكة الصناديق مؤقتاً لتعديلها وتسجيل أي صندوق اكتمل بهذه الحركة
        boxes = [list(row) for row in state.boxes]
        completed = 0
        # [EN] Only adjacent boxes can be completed by this edge (0, 1, or 2 boxes).
        # [AR] فحص الصناديق المجاورة فقط لمعرفة إن كان اللاعب أغلق صفراً أو صندوقاً أو صندوقين
        for br, bc in self._adjacent_boxes(kind, r, c):
            if boxes[br][bc] == EMPTY and self._box_full(h, v, br, bc):
                boxes[br][bc] = state.player
                completed += 1
        # [EN] Add newly captured boxes to the current player's score (index 0 for P1, 1 for P2).
        # [AR] إضافة عدد الصناديق المكتملة إلى نقاط اللاعب الحالي
        scores = list(state.scores)
        scores[state.player - 1] += completed
        # [EN] Bonus-turn rule: keep the turn if completed > 0; otherwise switch (3 - player).
        # [AR] قاعدة الدور الإضافي: يحتفظ اللاعب بدوره إذا أغلق صندوقاً وإلا ينتقل الدور للخصم
        next_player = state.player if completed > 0 else 3 - state.player

        # [EN] Convert temporary lists back to immutable tuples when building the new State.
        # [AR] تحويل القوائم المؤقتة إلى هياكل ثابتة وإرجاع الحالة الجديدة كاملة
        return State(
            h_edges = h,
            v_edges = v,
            boxes = tuple(tuple(row) for row in boxes),
            scores = tuple(scores),
            player = next_player
        )
        
    # contract method
    # [EN] Game ends when total captured boxes equals rows * cols (all 9 boxes on a 3x3 board).
    # [AR] تنتهي اللعبة عندما يتساوى مجموع نقاط اللاعبين مع إجمالي عدد الصناديق في اللوحة
    def is_terminal(self, state):
        """Return True when every box has an owner (all edges are drawn)."""
        return (state.scores[0] + state.scores[1] == self.rows * self.cols)
        
    # contract method
    # [EN] Zero-sum payoff: own_boxes - opponent_boxes (range -9 to +9 on a 3x3 board).
    # [AR] دالة المنفعة الصفرية: عدد صناديق اللاعب ناقص عدد صناديق الخصم
    def utility(self, state, player):
        """Return (player's boxes - opponent's boxes)."""
        # [EN] Index mapping: player 1 -> own=scores[0], opp=scores[1]; player 2 -> reversed.
        # [AR] استخراج نقاط اللاعب المطلوب ثم نقاط الخصم وحساب الفرق بينهما
        own = state.scores[player - 1]
        opp = state.scores[2 - player]
        return own - opp
