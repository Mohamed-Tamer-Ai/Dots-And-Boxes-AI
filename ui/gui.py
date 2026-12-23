"""Graphical interface for Dots and Boxes (tkinter), styled like a mobile game.

It offers the same methods as ui/cli.py (show_state, show_message, show_winner, get_move),
so HumanPlayer and play_game work with it unchanged. It contains no game rules: it only
draws the State it is given and returns the edge the user clicked.
"""

# ==============================================================================
# [EN] Module: ui/gui.py — Mobile-style Tkinter GUI (Burgundy & Beige theme)
# [AR] الملف: الواجهة الرسومية بتصميم يشبه ألعاب الموبايل دون أي منطق لقواعد اللعبة بداخلها
# ==============================================================================

import time
import tkinter as tk

from controller.game_loop import GameRestart
from game.constants import COLS, EMPTY, HORIZONTAL, ROWS, VERTICAL

# ---- layout (pixels) ----
# [EN] Window geometry, grid spacing, hit detection radius, and AI redraw pause.
# [AR] أبعاد النافذة والمسافة بين النقاط ونطاق التقاط الماوس وزمن التوقف لمشاهدة حركات الذكاء الاصطناعي
WIDTH, HEIGHT = 420, 690
CELL = 100                          # distance between two dots
PANEL = (20, 125, 400, 505)         # white board card (x1, y1, x2, y2)
BOARD_X, BOARD_Y = 60, 165          # position of the top-left dot
HIT_DISTANCE = 16                   # how close the mouse must be to an edge to select it
AI_DELAY = 0.4                      # pause after each redraw so AI moves can be followed

# ---- colors (burgundy and beige) ----
# [EN] Theme palette constants separating styling from drawing logic.
# [AR] ثوابت ألوان التصميم لفصل المظهر البصري عن كود الرسم نفسه
BURGUNDY = "#6e1423"
BURGUNDY_DARK = "#4a0d18"
BEIGE = "#e8d9bc"
CREAM = "#fbf5e9"
GOLD = "#b8934f"
SHADOW = "#cbb790"

# [EN] Top and bottom RGB tuples interpolated to render the smooth background gradient.
# [AR] لوني التدرج الخلفي العلوي والسفلي لرسم خلفية ناعمة للنافذة
BG_TOP, BG_BOTTOM = (241, 231, 210), (222, 204, 170)
PANEL_COLOR = CREAM
SLOT_COLOR = BEIGE                  # an edge nobody has drawn yet
NEUTRAL_EDGE = "#4a2a2e"
DOT_COLOR = BURGUNDY_DARK
TEXT_DARK = BURGUNDY_DARK
# [EN] Distinct player colors for drawn edges, hover ghost previews, and captured boxes.
# [AR] ألوان مميزة لكل لاعب لتمييز أضلاعه ومعاينة الحركة والصناديق التي كسبها
PLAYER_COLORS = {1: "#8c1c32", 2: "#9a6b1f"}     # burgundy vs. dark gold
GHOST_COLORS = {1: "#d39aa4", 2: "#dcc08a"}      # hover preview
BOX_COLORS = {1: "#f1d9d9", 2: "#f2e3bd"}
PILL_IDLE = BEIGE


# [EN] Linearly interpolate between RGB tuples c1 and c2 at factor t in [0, 1].
# [AR] دالة مزج خطي بين لونين لإنتاج تدرج لوني سلس في الخلفية
def _mix(c1, c2, t):
    return "#%02x%02x%02x" % tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


# [EN] Stateful Tkinter window wrapper implementing the exact UI protocol plus menus.
# [AR] صنف النافذة الرسومية الذي يعرض الحالة وينتظر نقرات المستخدم ويدعم القوائم المدمجة
class GUI:
    """A tkinter window that draws the board and waits for the user's clicks."""

    # [EN] Build window, bind mouse events, initialize UI tracking fields, draw static frame.
    # [AR] إنشاء النافذة وربط أحداث الماوس وتهيئة متغيرات التتبع ورسم العناصر الثابتة
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Dots and Boxes")
        self.root.resizable(False, False)
        # [EN] Route window close button (X) through _on_close to wake waiting loops cleanly.
        # [AR] توجيه زر إغلاق النافذة لدالة الإغلاق الآمن لإيقاظ أي انتظار نشط
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, highlightthickness=0)
        self.canvas.pack()
        # [EN] Bind hover motion, pointer exit, and left-click events to handlers.
        # [AR] ربط حركة الماوس ومغادرته والنقر بالزر الأيسر بالدوال المسؤولة عن الاستجابة
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda event: self._set_hover(None))
        self.canvas.bind("<Button-1>", self._on_click)

        # [EN] Internal view state (no game rules stored here).
        # [AR] متغيرات داخلية لتتبع ما يظهر على الشاشة فقط دون حفظ أي قواعد للعبة
        self.state = None
        self.legal_actions = set()   # edges the user may click right now (empty when not waiting)
        self.hover = None
        self.edge_owner = {}         # edge -> player who drew it (to color the lines)
        self.message = ""
        self.winner_text = None      # (title, subtitle, color) once the game is over
        # [EN] Tkinter variable used with wait_variable() to block cleanly until user clicks.
        # [AR] متغير خاص بالواجهة لإيقاف التنفيذ مؤقتاً دون تجميد النافذة حتى ينقر المستخدم
        self.chosen = tk.StringVar(value="")
        self.closed = False
        self.new_game_requested = False
        self.screen = "game"         # "game" or "menu"
        self.menu_boxes = {}         # menu option key -> (x1, y1, x2, y2) while a menu is shown

        # [EN] Hitboxes for the persistent bottom buttons (New Game and Quit).
        # [AR] إحداثيات مناطق النقر لزر لعبة جديدة وزر الخروج أسفل النافذة
        self.buttons = {"new": (20, 590, 205, 650), "quit": (215, 590, 400, 650)}
        self._draw_static()

    # ---- interface used by play_game and HumanPlayer (same names as ui/cli.py) ----

    # [EN] Redraw the latest state, animate any newly captured boxes, and pause AI_DELAY seconds.
    # [AR] إعادة رسم الحالة الجديدة مع تحريك الصناديق المكتملة والتوقف لحظة لمتابعة حركة الذكاء الاصطناعي
    def show_state(self, state):
        """Redraw the board and the scores (captured boxes pop in)."""
        self._check_open()
        self._set_state(state)
        self.winner_text = None
        self._redraw()
        self.root.update()
        time.sleep(AI_DELAY)
        self._check_open()

    # [EN] Update and redraw the status message pill below the board.
    # [AR] تحديث نص الرسالة التوضيحية أسفل اللوحة وإعادة الرسم فوراً
    def show_message(self, text):
        """Show a line of text under the board."""
        self._check_open()
        self.message = text
        self._redraw()
        self.root.update()

    # [EN] Prepare winner overlay tuple (title, score summary, color) and draw final state.
    # [AR] تجهيز بطاقة النتيجة النهائية وإعلان الفائز أو التعادل فوق اللوحة
    def show_winner(self, state):
        """Draw the final board and announce the result."""
        self._check_open()
        self._set_state(state)
        s1, s2 = state.scores
        if s1 == s2:
            self.winner_text = ("It's a draw!", f"{s1} - {s2}", TEXT_DARK)
        else:
            winner = 1 if s1 > s2 else 2
            self.winner_text = (f"Player {winner} wins!", f"{max(s1, s2)} - {min(s1, s2)}", PLAYER_COLORS[winner])
        self.message = "Tap New Game to play again"
        self._redraw()
        self.root.update()

    # [EN] Enable clicking on legal edges, wait via wait_variable(), then decode chosen edge.
    # [AR] تفعيل النقر على الأضلاع المتاحة والانتظار حتى يختار المستخدم ضلعاً ثم إرجاعه
    def get_move(self, state, legal_actions):
        """Wait until the user clicks a free edge, then return it as an action."""
        self._check_open()
        self._set_state(state)
        self.legal_actions = set(legal_actions)
        self.message = f"Player {state.player}: tap an edge"
        self._redraw()
        self.chosen.set("")
        # [EN] wait_variable keeps Tkinter event loop responsive while blocking Python flow.
        # [AR] هذا السطر يبقي النافذة متفاعلة مع الماوس أثناء انتظار نقرة اللاعب
        try:
            self.root.wait_variable(self.chosen)   # keeps the window alive while we wait
        except tk.TclError:
            raise SystemExit("Game ended.")
        self.legal_actions = set()
        self.hover = None
        self._check_open()
        return self._decode(self.chosen.get())

    # [EN] Draw a full-screen button menu and block until the user taps one option key.
    # [AR] عرض قائمة خيارات بملء النافذة والانتظار حتى يضغط المستخدم أحد الأزرار وإرجاع مفتاحه
    def ask_choice(self, title, options):
        """Show a menu screen and return the key of the option the user taps. options: {key: label}."""
        self._check_open()
        self._draw_menu(title, options)
        self.chosen.set("")
        try:
            self.root.wait_variable(self.chosen)
        except tk.TclError:
            raise SystemExit("Game ended.")
        self.menu_boxes = {}
        self._check_open()
        # [EN] Strip the 'menu:' prefix added by _on_click to recover the original option key.
        # [AR] إزالة البادئة المضافة داخلياً لاستخراج مفتاح الخيار الأصلي
        return self.chosen.get()[len("menu:"):]

    # [EN] Keep the winner card displayed after a match until New Game or Quit is clicked.
    # [AR] إبقاء بطاقة النتيجة ظاهرة بعد انتهاء المباراة حتى يختار المستخدم لعبة جديدة أو الخروج
    def wait_for_new_game(self):
        """After a game: keep the result on screen until the user taps New Game (Quit ends the program)."""
        if self.closed:
            raise SystemExit("Game ended.")
        if not self.new_game_requested:          # New Game may already have been tapped
            self.chosen.set("")
            try:
                self.root.wait_variable(self.chosen)
            except tk.TclError:
                raise SystemExit("Game ended.")
        if self.closed:
            raise SystemExit("Game ended.")
        self.new_game_requested = False

    # [EN] Safely destroy the Tkinter root window if it has not been closed already.
    # [AR] إغلاق النافذة الرسومية بأمان إذا كانت لا تزال مفتوحة
    def close(self):
        """Close the window (used by main.py when the program ends)."""
        if not self.closed:
            self.closed = True
            self.root.destroy()

    # ---- buttons and events ----

    # [EN] Mark closed, release any blocked wait_variable(), and destroy the window.
    # [AR] تسجيل إغلاق النافذة وإيقاظ أي دالة منتظرة ثم إنهاء النافذة
    def _on_close(self):
        """Quit button or window close: stop the program."""
        if not self.closed:
            self.closed = True
            self.chosen.set("closed")   # wakes up get_move if it is waiting
            self.root.destroy()

    # [EN] Flag restart request and wake wait_variable() so _check_open raises GameRestart.
    # [AR] تفعيل طلب لعبة جديدة وإيقاظ حلقة الانتظار ليتم الرجوع إلى القائمة الرئيسية
    def _on_new_game(self):
        """New Game button: abandon the current game and go back to the menu."""
        self.new_game_requested = True
        self.chosen.set("new game")     # wakes up get_move if it is waiting

    # [EN] Convert pending close/restart flags into SystemExit or GameRestart exceptions.
    # [AR] فحص حالة النافذة وتحويل طلب الإغلاق أو إعادة اللعب إلى الاستثناء المناسب
    def _check_open(self):
        if self.closed:
            raise SystemExit("Game ended.")
        if self.new_game_requested:
            self.new_game_requested = False
            self.legal_actions = set()
            self.message, self.winner_text, self.state = "", None, None
            self.edge_owner = {}
            raise GameRestart()

    # [EN] Track mouse movement to highlight the nearest legal edge as a ghost preview.
    # [AR] متابعة حركة مؤشر الماوس لتظليل أقرب ضلع متاح كمعاينة قبل النقر
    def _on_motion(self, event):
        self._set_hover(self._edge_at(event.x, event.y))

    # [EN] Route left-click to menu option, bottom control button, or nearest legal edge.
    # [AR] توجيه النقرة حسب الشاشة الحالية سواء لخيار قائمة أو زر تحكم أو ضلع متاح على اللوحة
    def _on_click(self, event):
        if self.screen == "menu":
            for key, (x1, y1, x2, y2) in self.menu_boxes.items():
                if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                    self.chosen.set("menu:" + key)
            return
        for name, (x1, y1, x2, y2) in self.buttons.items():
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                self._on_new_game() if name == "new" else self._on_close()
                return
        action = self._edge_at(event.x, event.y)
        if action is not None:
            self._submit(action)

    # [EN] Encode action as text into self.chosen to unblock wait_variable() inside get_move.
    # [AR] تخزين الحركة المختارة كنص داخل المتغير المنتظر لتسليمها إلى دالة أخذ الحركة
    def _submit(self, action):
        """Give the chosen action to the waiting get_move."""
        self.chosen.set(self._encode(action))

    # [EN] Redraw only when the hovered edge actually changes to avoid unnecessary flicker.
    # [AR] إعادة الرسم فقط عند تغير الضلع المظلل لتجنب الوميض والحفاظ على سلاسة العرض
    def _set_hover(self, action):
        if action != self.hover:
            self.hover = action
            self._redraw()

    # ---- state tracking ----

    # [EN] Return a set of all currently drawn ('H'|'V', r, c) edges in state.
    # [AR] استخراج مجموعة بكل الأضلاع المرسومة حالياً لمقارنتها بالحالة السابقة
    @staticmethod
    def _drawn_edges(state):
        edges = set()
        for r in range(ROWS + 1):
            for c in range(COLS):
                if state.h_edges[r][c]:
                    edges.add((HORIZONTAL, r, c))
        for r in range(ROWS):
            for c in range(COLS + 1):
                if state.v_edges[r][c]:
                    edges.add((VERTICAL, r, c))
        return edges

    # [EN] Diff old vs new state to record who drew the latest edge and animate new boxes.
    # [AR] مقارنة الحالة الجديدة بالسابقة لمعرفة من رسم الضلع الأخير وتشغيل حركة ظهور الصناديق الجديدة
    def _set_state(self, state):
        """Remember the new state: color the new edge with the mover's color, animate new boxes."""
        old = self.state
        new_edges = self._drawn_edges(state)
        old_edges = self._drawn_edges(old) if old is not None else set()
        # [EN] Reset edge color history whenever a brand-new game starts.
        # [AR] تصفير سجل ألوان الأضلاع عند بدء مباراة جديدة
        if old is None or not old_edges <= new_edges:      # first state or a new game
            self.edge_owner = {}
            old, old_edges = None, set()
        # [EN] Record the previous turn's player as owner of the newly added edge.
        # [AR] نسب الضلع المرسوم حديثاً للاعب الذي كان دوره في الخطوة السابقة لتلوينه بلونه
        for edge in new_edges - old_edges:
            if old is not None:
                self.edge_owner[edge] = old.player          # the player who was to move drew it
        # [EN] Detect boxes that just flipped from EMPTY to owned so they pop in smoothly.
        # [AR] رصد الصناديق التي أُغلقت في هذه الحركة لتنفيذ حركة تكبير سريعة لها
        captured = [(r, c) for r in range(ROWS) for c in range(COLS)
                    if state.boxes[r][c] != EMPTY and (old is None or old.boxes[r][c] == EMPTY)]
        self.state = state
        if old is not None and captured:
            for scale in (0.3, 0.6, 0.85, 1.1, 1.0):         # small "pop" animation
                self._redraw(pop={box: scale for box in captured})
                self.root.update()
                time.sleep(0.03)

    # ---- geometry ----

    # [EN] Serialize action tuple ('H', r, c) <-> string 'H r c' for Tkinter StringVar.
    # [AR] تحويل الحركة من وإلى نص لتمريرها بأمان عبر متغير الواجهة النصي
    @staticmethod
    def _encode(action):
        return f"{action[0]} {action[1]} {action[2]}"

    @staticmethod
    def _decode(text):
        kind, row, col = text.split()
        return kind, int(row), int(col)

    # [EN] Convert grid dot coordinates (row, col) to canvas pixel coordinates (x, y).
    # [AR] تحويل إحداثيات النقطة على الشبكة إلى إحداثيات بكسل على مساحة الرسم
    @staticmethod
    def _dot(row, col):
        """Pixel position of the dot at (row, col)."""
        return BOARD_X + col * CELL, BOARD_Y + row * CELL

    # [EN] Compute start and end pixel endpoints of a horizontal or vertical edge.
    # [AR] حساب نقطتي البداية والنهاية بالبكسل لأي ضلع أفقي أو رأسي
    def _edge_points(self, action):
        """Pixel endpoints (x1, y1, x2, y2) of an edge."""
        kind, row, col = action
        x1, y1 = self._dot(row, col)
        if kind == HORIZONTAL:
            return x1, y1, x1 + CELL, y1
        return x1, y1, x1, y1 + CELL

    # [EN] Find the nearest legal edge within HIT_DISTANCE pixels of mouse position (x, y).
    # [AR] البحث عن أقرب ضلع قانوني لمؤشر الماوس ضمن مسافة الالتقاط المسموحة
    def _edge_at(self, x, y):
        """The legal edge closest to the mouse (within HIT_DISTANCE), or None."""
        best, best_distance = None, HIT_DISTANCE
        for action in self.legal_actions:
            x1, y1, x2, y2 = self._edge_points(action)
            # every edge is horizontal or vertical, so the distance to its segment is simple
            # [EN] Shortest Euclidean distance from point (x, y) to axis-aligned segment.
            # [AR] حساب أقصر مسافة هندسية من موقع الماوس إلى القطعة المستقيمة الأفقية أو الرأسية
            dx = max(min(x1, x2) - x, 0, x - max(x1, x2))
            dy = max(min(y1, y2) - y, 0, y - max(y1, y2))
            distance = (dx * dx + dy * dy) ** 0.5
            if distance < best_distance:
                best, best_distance = action, distance
        return best

    # ---- drawing ----

    # [EN] Draw a rounded rectangle using a smoothed 12-point polygon on Tkinter Canvas.
    # [AR] رسم مستطيل بحواف دائرية باستخدام مضلع ناعم على لوحة الرسم
    def _rrect(self, x1, y1, x2, y2, radius, **options):
        """A rounded rectangle."""
        points = [x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius,
                  x2, y2 - radius, x2, y2, x2 - radius, y2, x1 + radius, y2,
                  x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1]
        return self.canvas.create_polygon(points, smooth=True, **options)

    # [EN] Toggle visibility between game board widgets and full-screen menu screen.
    # [AR] التبديل بين إظهار عناصر شاشة اللعب وبين إخفائها لعرض شاشة القائمة
    def _switch(self, screen):
        """Show the game widgets (board card, buttons) or hide them for a menu."""
        if screen == self.screen:
            return
        self.screen = screen
        self.canvas.itemconfigure("game_ui", state="normal" if screen == "game" else "hidden")
        self.canvas.delete("dyn")

    # [EN] Render menu title and large clickable rounded buttons, recording their hitboxes.
    # [AR] رسم عنوان القائمة وأزرار الخيارات الكبيرة مع حفظ حدود كل زر لاستقبال النقرات
    def _draw_menu(self, title, options):
        """A full-screen menu: a title and one big rounded button per option."""
        self._switch("menu")
        self.canvas.delete("dyn")
        self.canvas.create_text(WIDTH / 2, 80, text="Dots and Boxes", fill=BURGUNDY,
                                font=("Arial", 30, "bold"), tags="dyn")
        self.canvas.create_text(WIDTH / 2, 150, text=title, fill=TEXT_DARK,
                                font=("Arial", 16, "bold"), tags="dyn")
        styles = [(BURGUNDY, GOLD, CREAM), (CREAM, BURGUNDY, BURGUNDY)]   # fill, border, text
        self.menu_boxes = {}
        top = 210
        for i, (key, label) in enumerate(options.items()):
            y1 = top + i * 88
            box = (40, y1, 380, y1 + 68)
            self.menu_boxes[key] = box
            fill, border, ink = styles[i % len(styles)]
            self._button(*box, fill, border, "dyn")
            self.canvas.create_text((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, text=label, fill=ink,
                                    font=("Arial", 19, "bold"), tags="dyn")
        self.root.update()

    # [EN] Draw permanent canvas layers once: gradient strips, board card shadow, control buttons.
    # [AR] رسم الطبقات الثابتة مرة واحدة: الخلفية المتدرجة وبطاقة اللوحة وأزرار التحكم السفلية
    def _draw_static(self):
        """Things that never change: gradient background, board card, buttons."""
        steps = 90
        for i in range(steps):
            y1, y2 = HEIGHT * i // steps, HEIGHT * (i + 1) // steps + 1
            self.canvas.create_rectangle(0, y1, WIDTH, y2, fill=_mix(BG_TOP, BG_BOTTOM, i / steps), outline="")
        x1, y1, x2, y2 = PANEL
        self._rrect(x1 + 2, y1 + 6, x2 + 2, y2 + 6, 28, fill=SHADOW, outline="", tags="game_ui")   # shadow
        self._rrect(x1, y1, x2, y2, 28, fill=PANEL_COLOR, outline=BURGUNDY, width=3, tags="game_ui")
        for name, (bx1, by1, bx2, by2) in self.buttons.items():
            if name == "new":
                fill, border, ink, label = BURGUNDY, GOLD, CREAM, "New Game"
            else:
                fill, border, ink, label = CREAM, BURGUNDY, BURGUNDY, "Quit"
            self._button(bx1, by1, bx2, by2, fill, border, "game_ui")
            self.canvas.create_text((bx1 + bx2) / 2, (by1 + by2) / 2, text=label, fill=ink,
                                    font=("Arial", 17, "bold"), tags="game_ui")

    # [EN] Draw a stylized layered button with drop shadow, outer border, and inner accent line.
    # [AR] رسم زر متعدد الطبقات يحتوي على ظل وحد خارجي وإطار داخلي رفيع
    def _button(self, x1, y1, x2, y2, fill, border, tag):
        """A button with a shadow, a thick border and a thin inner line."""
        self._rrect(x1, y1 + 5, x2, y2 + 5, 20, fill=SHADOW, outline="", tags=tag)
        self._rrect(x1, y1, x2, y2, 20, fill=fill, outline=border, width=3, tags=tag)
        self._rrect(x1 + 6, y1 + 6, x2 - 6, y2 - 6, 15, fill="", outline=border, width=1, tags=tag)

    # [EN] Clear and redraw all dynamic elements tagged 'dyn': header, board, message pill, winner.
    # [AR] مسح وإعادة رسم كل العناصر المتغيرة: بطاقتي اللاعبين واللوحة ورسالة الحالة وبطاقة الفوز
    def _redraw(self, pop=None):
        """Redraw everything that changes."""
        self._switch("game")
        state = self.state
        self.canvas.delete("dyn")
        self._draw_header(state)
        if state is not None:
            self._draw_board(state, pop or {})
        self._rrect(20, 525, 400, 568, 20, fill=BURGUNDY, outline=GOLD, width=2, tags="dyn")      # message pill
        self.canvas.create_text(WIDTH / 2, 546, text=self.message, fill=CREAM,
                                font=("Arial", 13, "bold"), tags="dyn")
        if self.winner_text is not None:
            self._draw_winner_card()

    # [EN] Draw the two player score cards at the top, highlighting whoever moves next.
    # [AR] رسم بطاقتي اللاعبين في الأعلى مع إبراز حدود بطاقة اللاعب صاحب الدور الحالي
    def _draw_header(self, state):
        for player, (x1, x2) in ((1, (20, 205)), (2, (215, 400))):
            active = state is not None and self.winner_text is None and state.player == player
            score = state.scores[player - 1] if state is not None else 0
            if active:
                self._rrect(x1, 20, x2, 100, 22, fill=CREAM, outline=PLAYER_COLORS[player], width=5, tags="dyn")
                name_color, score_color = TEXT_DARK, PLAYER_COLORS[player]
            else:
                self._rrect(x1, 20, x2, 100, 22, fill=PILL_IDLE, outline=GOLD, width=1, tags="dyn")
                name_color, score_color = TEXT_DARK, TEXT_DARK
            cx, cy = x1 + 36, 60
            self.canvas.create_oval(cx - 22, cy - 22, cx + 22, cy + 22, fill=PLAYER_COLORS[player],
                                    outline="", tags="dyn")
            self.canvas.create_text(cx, cy, text=str(player), fill=CREAM, font=("Arial", 20, "bold"), tags="dyn")
            self.canvas.create_text(x2 - 38, 46, text=f"Player {player}", fill=name_color,
                                    font=("Arial", 11, "bold"), tags="dyn")
            self.canvas.create_text(x2 - 38, 74, text=str(score), fill=score_color,
                                    font=("Arial", 24, "bold"), tags="dyn")

    # [EN] Layer order: captured boxes first, then edges, then dots on top for clean corners.
    # [AR] ترتيب الطبقات البصرية: رسم الصناديق المكتملة أولاً ثم الأضلاع ثم النقاط في الأعلى
    def _draw_board(self, state, pop):
        for r in range(ROWS):                                   # captured boxes
            for c in range(COLS):
                owner = state.boxes[r][c]
                if owner == EMPTY:
                    continue
                x, y = self._dot(r, c)
                cx, cy = x + CELL / 2, y + CELL / 2
                half = (CELL / 2 - 9) * pop.get((r, c), 1.0)
                self._rrect(cx - half, cy - half, cx + half, cy + half, 14,
                            fill=BOX_COLORS[owner], outline="", tags="dyn")
                self.canvas.create_text(cx, cy, text=str(owner), fill=PLAYER_COLORS[owner],
                                        font=("Arial", int(30 * pop.get((r, c), 1.0)) or 1, "bold"), tags="dyn")
        current = state.player
        for r in range(ROWS + 1):                               # edges
            for c in range(COLS):
                self._draw_edge((HORIZONTAL, r, c), state.h_edges[r][c], current)
        for r in range(ROWS):
            for c in range(COLS + 1):
                self._draw_edge((VERTICAL, r, c), state.v_edges[r][c], current)
        for r in range(ROWS + 1):                               # dots on top
            for c in range(COLS + 1):
                x, y = self._dot(r, c)
                self.canvas.create_oval(x - 8, y - 8, x + 8, y + 8, fill=DOT_COLOR, outline="", tags="dyn")

    # [EN] Render one edge as drawn (owner color), hover preview (ghost color), or empty slot.
    # [AR] رسم ضلع واحد بلون صاحبه إذا كان مرسوماً أو بلون شفاف عند المعاينة أو بلون باهت إذا كان فارغاً
    def _draw_edge(self, action, drawn, current_player):
        x1, y1, x2, y2 = self._edge_points(action)
        if drawn:
            color, width = PLAYER_COLORS.get(self.edge_owner.get(action), NEUTRAL_EDGE), 9
        elif action == self.hover:
            color, width = GHOST_COLORS[current_player], 11
        else:
            color, width = SLOT_COLOR, 8
        self.canvas.create_line(x1, y1, x2, y2, fill=color, width=width, capstyle="round", tags="dyn")

    # [EN] Draw centered modal result card overlaying the board when the match finishes.
    # [AR] رسم بطاقة إعلان الفائز أو التعادل في منتصف اللوحة عند انتهاء المباراة
    def _draw_winner_card(self):
        title, subtitle, color = self.winner_text
        cx, cy = WIDTH / 2, (PANEL[1] + PANEL[3]) / 2
        self._rrect(cx - 150 + 3, cy - 70 + 7, cx + 150 + 3, cy + 70 + 7, 28, fill=SHADOW, outline="", tags="dyn")
        self._rrect(cx - 150, cy - 70, cx + 150, cy + 70, 28, fill=CREAM, outline=color, width=5, tags="dyn")
        self.canvas.create_text(cx, cy - 18, text=title, fill=color, font=("Arial", 28, "bold"), tags="dyn")
        self.canvas.create_text(cx, cy + 28, text=subtitle, fill=TEXT_DARK, font=("Arial", 22, "bold"), tags="dyn")
