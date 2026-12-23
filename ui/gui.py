"""Graphical interface for Dots and Boxes (tkinter), styled like a mobile game.

It offers the same methods as ui/cli.py (show_state, show_message, show_winner, get_move),
so HumanPlayer and play_game work with it unchanged. It contains no game rules: it only
draws the State it is given and returns the edge the user clicked.
"""

import time
import tkinter as tk

from controller.game_loop import GameRestart
from game.constants import COLS, EMPTY, HORIZONTAL, ROWS, VERTICAL

# ---- layout (pixels) ----
WIDTH, HEIGHT = 420, 690
CELL = 100                          # distance between two dots
PANEL = (20, 125, 400, 505)         # white board card (x1, y1, x2, y2)
BOARD_X, BOARD_Y = 60, 165          # position of the top-left dot
HIT_DISTANCE = 16                   # how close the mouse must be to an edge to select it
AI_DELAY = 0.4                      # pause after each redraw so AI moves can be followed

# ---- colors (burgundy and beige) ----
BURGUNDY = "#6e1423"
BURGUNDY_DARK = "#4a0d18"
BEIGE = "#e8d9bc"
CREAM = "#fbf5e9"
GOLD = "#b8934f"
SHADOW = "#cbb790"

BG_TOP, BG_BOTTOM = (241, 231, 210), (222, 204, 170)
PANEL_COLOR = CREAM
SLOT_COLOR = BEIGE                  # an edge nobody has drawn yet
NEUTRAL_EDGE = "#4a2a2e"
DOT_COLOR = BURGUNDY_DARK
TEXT_DARK = BURGUNDY_DARK
PLAYER_COLORS = {1: "#8c1c32", 2: "#9a6b1f"}     # burgundy vs. dark gold
GHOST_COLORS = {1: "#d39aa4", 2: "#dcc08a"}      # hover preview
BOX_COLORS = {1: "#f1d9d9", 2: "#f2e3bd"}
PILL_IDLE = BEIGE


def _mix(c1, c2, t):
    return "#%02x%02x%02x" % tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


class GUI:
    """A tkinter window that draws the board and waits for the user's clicks."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Dots and Boxes")
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, highlightthickness=0)
        self.canvas.pack()
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda event: self._set_hover(None))
        self.canvas.bind("<Button-1>", self._on_click)

        self.state = None
        self.legal_actions = set()   # edges the user may click right now (empty when not waiting)
        self.hover = None
        self.edge_owner = {}         # edge -> player who drew it (to color the lines)
        self.message = ""
        self.winner_text = None      # (title, subtitle, color) once the game is over
        self.chosen = tk.StringVar(value="")
        self.closed = False
        self.new_game_requested = False
        self.screen = "game"         # "game" or "menu"
        self.menu_boxes = {}         # menu option key -> (x1, y1, x2, y2) while a menu is shown

        self.buttons = {"new": (20, 590, 205, 650), "quit": (215, 590, 400, 650)}
        self._draw_static()

    # ---- interface used by play_game and HumanPlayer (same names as ui/cli.py) ----

    def show_state(self, state):
        """Redraw the board and the scores (captured boxes pop in)."""
        self._check_open()
        self._set_state(state)
        self.winner_text = None
        self._redraw()
        self.root.update()
        time.sleep(AI_DELAY)
        self._check_open()

    def show_message(self, text):
        """Show a line of text under the board."""
        self._check_open()
        self.message = text
        self._redraw()
        self.root.update()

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

    def get_move(self, state, legal_actions):
        """Wait until the user clicks a free edge, then return it as an action."""
        self._check_open()
        self._set_state(state)
        self.legal_actions = set(legal_actions)
        self.message = f"Player {state.player}: tap an edge"
        self._redraw()
        self.chosen.set("")
        try:
            self.root.wait_variable(self.chosen)   # keeps the window alive while we wait
        except tk.TclError:
            raise SystemExit("Game ended.")
        self.legal_actions = set()
        self.hover = None
        self._check_open()
        return self._decode(self.chosen.get())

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
        return self.chosen.get()[len("menu:"):]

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

    def close(self):
        """Close the window (used by main.py when the program ends)."""
        if not self.closed:
            self.closed = True
            self.root.destroy()

    # ---- buttons and events ----

    def _on_close(self):
        """Quit button or window close: stop the program."""
        if not self.closed:
            self.closed = True
            self.chosen.set("closed")   # wakes up get_move if it is waiting
            self.root.destroy()

    def _on_new_game(self):
        """New Game button: abandon the current game and go back to the menu."""
        self.new_game_requested = True
        self.chosen.set("new game")     # wakes up get_move if it is waiting

    def _check_open(self):
        if self.closed:
            raise SystemExit("Game ended.")
        if self.new_game_requested:
            self.new_game_requested = False
            self.legal_actions = set()
            self.message, self.winner_text, self.state = "", None, None
            self.edge_owner = {}
            raise GameRestart()

    def _on_motion(self, event):
        self._set_hover(self._edge_at(event.x, event.y))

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

    def _submit(self, action):
        """Give the chosen action to the waiting get_move."""
        self.chosen.set(self._encode(action))

    def _set_hover(self, action):
        if action != self.hover:
            self.hover = action
            self._redraw()

    # ---- state tracking ----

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

    def _set_state(self, state):
        """Remember the new state: color the new edge with the mover's color, animate new boxes."""
        old = self.state
        new_edges = self._drawn_edges(state)
        old_edges = self._drawn_edges(old) if old is not None else set()
        if old is None or not old_edges <= new_edges:      # first state or a new game
            self.edge_owner = {}
            old, old_edges = None, set()
        for edge in new_edges - old_edges:
            if old is not None:
                self.edge_owner[edge] = old.player          # the player who was to move drew it
        captured = [(r, c) for r in range(ROWS) for c in range(COLS)
                    if state.boxes[r][c] != EMPTY and (old is None or old.boxes[r][c] == EMPTY)]
        self.state = state
        if old is not None and captured:
            for scale in (0.3, 0.6, 0.85, 1.1, 1.0):         # small "pop" animation
                self._redraw(pop={box: scale for box in captured})
                self.root.update()
                time.sleep(0.03)

    # ---- geometry ----

    @staticmethod
    def _encode(action):
        return f"{action[0]} {action[1]} {action[2]}"

    @staticmethod
    def _decode(text):
        kind, row, col = text.split()
        return kind, int(row), int(col)

    @staticmethod
    def _dot(row, col):
        """Pixel position of the dot at (row, col)."""
        return BOARD_X + col * CELL, BOARD_Y + row * CELL

    def _edge_points(self, action):
        """Pixel endpoints (x1, y1, x2, y2) of an edge."""
        kind, row, col = action
        x1, y1 = self._dot(row, col)
        if kind == HORIZONTAL:
            return x1, y1, x1 + CELL, y1
        return x1, y1, x1, y1 + CELL

    def _edge_at(self, x, y):
        """The legal edge closest to the mouse (within HIT_DISTANCE), or None."""
        best, best_distance = None, HIT_DISTANCE
        for action in self.legal_actions:
            x1, y1, x2, y2 = self._edge_points(action)
            # every edge is horizontal or vertical, so the distance to its segment is simple
            dx = max(min(x1, x2) - x, 0, x - max(x1, x2))
            dy = max(min(y1, y2) - y, 0, y - max(y1, y2))
            distance = (dx * dx + dy * dy) ** 0.5
            if distance < best_distance:
                best, best_distance = action, distance
        return best

    # ---- drawing ----

    def _rrect(self, x1, y1, x2, y2, radius, **options):
        """A rounded rectangle."""
        points = [x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius,
                  x2, y2 - radius, x2, y2, x2 - radius, y2, x1 + radius, y2,
                  x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1]
        return self.canvas.create_polygon(points, smooth=True, **options)

    def _switch(self, screen):
        """Show the game widgets (board card, buttons) or hide them for a menu."""
        if screen == self.screen:
            return
        self.screen = screen
        self.canvas.itemconfigure("game_ui", state="normal" if screen == "game" else "hidden")
        self.canvas.delete("dyn")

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

    def _button(self, x1, y1, x2, y2, fill, border, tag):
        """A button with a shadow, a thick border and a thin inner line."""
        self._rrect(x1, y1 + 5, x2, y2 + 5, 20, fill=SHADOW, outline="", tags=tag)
        self._rrect(x1, y1, x2, y2, 20, fill=fill, outline=border, width=3, tags=tag)
        self._rrect(x1 + 6, y1 + 6, x2 - 6, y2 - 6, 15, fill="", outline=border, width=1, tags=tag)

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

    def _draw_edge(self, action, drawn, current_player):
        x1, y1, x2, y2 = self._edge_points(action)
        if drawn:
            color, width = PLAYER_COLORS.get(self.edge_owner.get(action), NEUTRAL_EDGE), 9
        elif action == self.hover:
            color, width = GHOST_COLORS[current_player], 11
        else:
            color, width = SLOT_COLOR, 8
        self.canvas.create_line(x1, y1, x2, y2, fill=color, width=width, capstyle="round", tags="dyn")

    def _draw_winner_card(self):
        title, subtitle, color = self.winner_text
        cx, cy = WIDTH / 2, (PANEL[1] + PANEL[3]) / 2
        self._rrect(cx - 150 + 3, cy - 70 + 7, cx + 150 + 3, cy + 70 + 7, 28, fill=SHADOW, outline="", tags="dyn")
        self._rrect(cx - 150, cy - 70, cx + 150, cy + 70, 28, fill=CREAM, outline=color, width=5, tags="dyn")
        self.canvas.create_text(cx, cy - 18, text=title, fill=color, font=("Arial", 28, "bold"), tags="dyn")
        self.canvas.create_text(cx, cy + 28, text=subtitle, fill=TEXT_DARK, font=("Arial", 22, "bold"), tags="dyn")
