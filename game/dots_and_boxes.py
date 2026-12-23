# dots and boxes rules
from game.game_interface import Game
from game.state import State
from game.constants import ROWS, COLS, HORIZONTAL, VERTICAL, EMPTY


class DotsAndBoxes(Game):
    # constructor
    def __init__(self, rows = ROWS, cols = COLS):
        """Store the board size."""
        self.rows = rows
        self.cols = cols

    # contract method
    def initial_state(self):
        """Return the empty board, player 1 to move."""
        h = tuple(tuple(0 for _ in range(self.cols)) for _ in range(self.rows + 1))
        v = tuple(tuple(0 for _ in range(self.cols + 1)) for _ in range(self.rows))
        b = tuple(tuple(EMPTY for _ in range(self.cols)) for _ in range(self.rows))
        return State(h_edges = h, v_edges = v, boxes = b, scores = (0, 0), player = 1)
        
    # contract method
    def player(self, state):
        """Return the player whose turn it is (1 or 2)."""
        return state.player

    # internal method
    def _is_legal(self, state, action):
        """Return True if the edge is inside the board and not drawn yet."""
        kind, r, c = action
        if kind == HORIZONTAL:
            return (0 <= r <= self.rows and 0 <= c < self.cols
                    and state.h_edges[r][c] == 0)
        if kind == VERTICAL:
            return (0 <= r < self.rows and 0 <= c <= self.cols
                    and state.v_edges[r][c] == 0)
        return False

    # contract method
    def actions(self, state):
        """Return all legal actions: every edge that is not drawn yet."""
        moves = []
        for r in range(self.rows + 1):
            for c in range(self.cols):
                if state.h_edges[r][c] == 0:
                    moves.append((HORIZONTAL, r, c))
        for r in range(self.rows):
            for c in range(self.cols + 1):
                if state.v_edges[r][c] == 0:
                    moves.append((VERTICAL, r, c))
        return moves

    @staticmethod
    def _set(grid, r, c):
        """ Return new grid with cell (r, c) set to 1."""
        return tuple(
            tuple(1 if(i == r and j == c) else val for j, val in enumerate(row))
            for i, row in enumerate(grid))
    

    # internal method
    def _adjacent_boxes(self, kind, r, c):
        """Return the boxes (row, col) that share this edge (1 or 2 boxes)."""
        boxes = []
        if kind == HORIZONTAL:
            if r > 0:
                boxes.append((r-1, c))
            if r < self.rows:
                boxes.append((r, c))
        if kind == VERTICAL:
            if c > 0:
                boxes.append((r, c-1))
            if c < self.cols:
                boxes.append((r, c))
        return boxes

    @staticmethod
    def _box_full(h, v, r, c):
        """Return True if all 4 edges around box (r, c) are drawn."""
        return (h[r][c] == 1 and h[r + 1][c] == 1 and
                v[r][c] == 1 and v[r][c + 1] == 1)
        
    # contract method
    def result(self, state, action):
        """Return a NEW state after drawing the edge. The old state is not changed."""
        kind, r, c = action
        if not self._is_legal(state, action):
            raise ValueError(f"Illegal action {action}")
        h, v = state.h_edges, state.v_edges    
        if kind == HORIZONTAL:
            h = self._set(h, r, c)
        else:
            v = self._set(v, r, c)
        boxes = [list(row) for row in state.boxes]
        completed = 0
        for br, bc in self._adjacent_boxes(kind, r, c):
            if boxes[br][bc] == EMPTY and self._box_full(h, v, br, bc):
                boxes[br][bc] = state.player
                completed += 1
        scores = list(state.scores)
        scores[state.player - 1] += completed
        next_player = state.player if completed > 0 else 3 - state.player

        return State(
            h_edges = h,
            v_edges = v,
            boxes = tuple(tuple(row) for row in boxes),
            scores = tuple(scores),
            player = next_player
        )
        
    # contract method
    def is_terminal(self, state):
        """Return True when every box has an owner (all edges are drawn)."""
        return (state.scores[0] + state.scores[1] == self.rows * self.cols)
        
    # contract method
    def utility(self, state, player):
        """Return (player's boxes - opponent's boxes)."""
        own = state.scores[player - 1]
        opp = state.scores[2 - player]
        return own - opp
