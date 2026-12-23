"""Command-line interface for Dots and Boxes."""

from game.constants import COLS, EMPTY, HORIZONTAL, ROWS, VERTICAL


def format_board(state):
    """Return the board as a printable string."""
    lines = ["    " + "".join(f"{c:<4}" for c in range(COLS + 1)).rstrip()]

    for r in range(ROWS + 1):
        dots = f"{r:<4}"
        for c in range(COLS):
            dots += "•" + ("───" if state.h_edges[r][c] else "   ")
        lines.append(dots + "•")

        if r == ROWS:
            break
        middle = "    "
        for c in range(COLS + 1):
            middle += "│" if state.v_edges[r][c] else " "
            if c < COLS:
                owner = state.boxes[r][c]
                middle += f" {' ' if owner == EMPTY else owner} "
        lines.append(middle.rstrip())

    return "\n".join(lines)


def show_state(state):
    """Print the board and the current score."""
    score_1, score_2 = state.scores
    print()
    print(format_board(state))
    print(f"\nScore  Player 1: {score_1}   Player 2: {score_2}")


def show_message(text):
    """Print a message to the user."""
    print(text)


def show_winner(state):
    """Print the final board and announce the result."""
    show_state(state)
    score_1, score_2 = state.scores
    if score_1 == score_2:
        print("Game over: it's a draw!")
    else:
        print(f"Game over: Player {1 if score_1 > score_2 else 2} wins!")


def parse_action(text):
    """Turn text like 'h 0 1' into ('H', 0, 1), or return None if malformed."""
    parts = text.split()
    if len(parts) != 3 or parts[0].upper() not in (HORIZONTAL, VERTICAL):
        return None
    try:
        return parts[0].upper(), int(parts[1]), int(parts[2])
    except ValueError:
        return None


def show_help():
    """Explain how to enter a move."""
    print("h ROW COL : line going right from dot (ROW, COL)")
    print("v ROW COL : line going down from dot (ROW, COL)")
    print("q         : quit")


def get_move(state, legal_actions):
    """Ask the current player until a legal action is entered."""
    while True:
        text = input(f"Player {state.player}, your move (help/q): ").strip().lower()
        if text == "q":
            raise SystemExit("Game ended.")
        if text == "help":
            show_help()
            continue

        action = parse_action(text)
        if action is None:
            print("Invalid format. Example: h 0 1")
        elif action not in legal_actions:
            print("Illegal move: out of range or already drawn.")
        else:
            return action
        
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
