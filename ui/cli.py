"""Command-line interface for Dots and Boxes."""

# ==============================================================================
# [EN] Module: ui/cli.py — Terminal text interface sharing the same protocol as GUI
# [AR] الملف: واجهة الطرفية النصية التي تشترك في نفس دوال التواصل مع الواجهة الرسومية
# ==============================================================================

from game.constants import COLS, EMPTY, HORIZONTAL, ROWS, VERTICAL


# [EN] Render the board grid using Unicode dots, horizontal lines, vertical bars, and owners.
# [AR] تنسيق لوحة اللعب كنص منظم باستخدام نقاط وخطوط أفقية ورأسية وإظهار مالك كل صندوق
def format_board(state):
    """Return the board as a printable string."""
    # [EN] Top header printing column indices 0..COLS spaced by 4 characters.
    # [AR] السطر العلوي لطباعة أرقام الأعمدة بمحاذاة ثابتة
    lines = ["    " + "".join(f"{c:<4}" for c in range(COLS + 1)).rstrip()]

    for r in range(ROWS + 1):
        # [EN] Draw dot row with horizontal edges between adjacent dots.
        # [AR] رسم صف النقاط مع الخطوط الأفقية المرسومة أو المسافات الفارغة بينها
        dots = f"{r:<4}"
        for c in range(COLS):
            dots += "•" + ("───" if state.h_edges[r][c] else "   ")
        lines.append(dots + "•")

        # [EN] After the last row of dots there are no boxes or vertical edges below.
        # [AR] بعد آخر صف من النقاط لا توجد صناديق أو أضلاع رأسية أسفله فنتوقف عن الرسم
        if r == ROWS:
            break
        # [EN] Draw vertical edges alternating with each box's owner number (or blank).
        # [AR] رسم الأضلاع الرأسية وبينها رقم مالك كل صندوق أو مسافة إن كان الصندوق فارغاً
        middle = "    "
        for c in range(COLS + 1):
            middle += "│" if state.v_edges[r][c] else " "
            if c < COLS:
                owner = state.boxes[r][c]
                middle += f" {' ' if owner == EMPTY else owner} "
        lines.append(middle.rstrip())

    return "\n".join(lines)


# [EN] Print the formatted board alongside both players' current scores.
# [AR] طباعة لوحة اللعب الحالية مع عرض نقاط اللاعبين
def show_state(state):
    """Print the board and the current score."""
    score_1, score_2 = state.scores
    print()
    print(format_board(state))
    print(f"\nScore  Player 1: {score_1}   Player 2: {score_2}")


# [EN] Display a single informational message line in the terminal.
# [AR] عرض رسالة نصية توضيحية للمستخدم في الطرفية
def show_message(text):
    """Print a message to the user."""
    print(text)


# [EN] Display the final board state and declare the winner or a draw.
# [AR] عرض اللوحة النهائية وإعلان اللاعب الفائز أو حالة التعادل
def show_winner(state):
    """Print the final board and announce the result."""
    show_state(state)
    score_1, score_2 = state.scores
    if score_1 == score_2:
        print("Game over: it's a draw!")
    else:
        print(f"Game over: Player {1 if score_1 > score_2 else 2} wins!")


# [EN] Parse user text 'h 0 1' or 'v 2 3' into tuple ('H'|'V', row, col), else None.
# [AR] تحليل النص الذي كتبه المستخدم وتحويله إلى حركة من نوع الضلع والصف والعمود أو قيمة فارغة عند الخطأ
def parse_action(text):
    """Turn text like 'h 0 1' into ('H', 0, 1), or return None if malformed."""
    parts = text.split()
    # [EN] Require exactly 3 tokens where the first token is 'H' or 'V'.
    # [AR] التحقق من إدخال ثلاثة عناصر بالضبط وأن أول عنصر يمثل اتجاه الضلع
    if len(parts) != 3 or parts[0].upper() not in (HORIZONTAL, VERTICAL):
        return None
    # [EN] Safely convert row and column tokens to integers.
    # [AR] تحويل رقم الصف ورقم العمود إلى أعداد صحيحة مع معالجة أي إدخال غير رقمي
    try:
        return parts[0].upper(), int(parts[1]), int(parts[2])
    except ValueError:
        return None


# [EN] Print move syntax instructions and quit command.
# [AR] طباعة شرح مبسط لكيفية إدخال الحركات الأفقية والرأسية وأمر الخروج
def show_help():
    """Explain how to enter a move."""
    print("h ROW COL : line going right from dot (ROW, COL)")
    print("v ROW COL : line going down from dot (ROW, COL)")
    print("q         : quit")


# [EN] Input validation loop: keeps prompting until a legal action is entered.
# [AR] حلقة التحقق من الإدخال: تستمر في سؤال المستخدم حتى يدخل حركة صحيحة وقانونية
def get_move(state, legal_actions):
    """Ask the current player until a legal action is entered."""
    while True:
        text = input(f"Player {state.player}, your move (help/q): ").strip().lower()
        # [EN] Handle special commands 'q' (exit) and 'help' (instructions).
        # [AR] التعامل مع أوامر الخروج وعرض المساعدة قبل محاولة تحليل الحركة
        if text == "q":
            raise SystemExit("Game ended.")
        if text == "help":
            show_help()
            continue

        action = parse_action(text)
        # [EN] Differentiate format errors from illegal/occupied edge choices.
        # [AR] التمييز بين خطأ الصيغة وبين اختيار ضلع مرسوم مسبقاً أو خارج حدود اللوحة
        if action is None:
            print("Invalid format. Example: h 0 1")
        elif action not in legal_actions:
            print("Illegal move: out of range or already drawn.")
        else:
            return action
        
# [EN] Standalone CLI demo allowing ui/cli.py to be tested directly without main.py.
# [AR] عرض تجريبي مستقل لاختبار واجهة الطرفية وحدها دون تشغيل المشروع كله
if __name__ == "__main__":
    # Standalone demo with a sample state, so the UI can be tested on its own.
    from game.state import State

    demo = State(
        h_edges=((1, 0, 0), (1, 0, 0), (0, 0, 0), (0, 0, 0)),
        v_edges=((1, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)),
        boxes=((1, 0, 0), (0, 0, 0), (0, 0, 0)),
        scores=(1, 0),
        player=2,
    )
    show_state(demo)
    print("You entered:", get_move(demo, [(HORIZONTAL, 0, 1), (VERTICAL, 2, 3)]))
