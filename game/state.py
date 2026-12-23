from dataclasses import dataclass


@dataclass(frozen=True)
class State:
    """Game state (immutable). Data only, no logic."""
    h_edges: tuple   # (R+1) x C, each item is 0 or 1
    v_edges: tuple   # R x (C+1), each item is 0 or 1
    boxes: tuple     # R x C, 0 = empty, 1 or 2 = owner of the box
    scores: tuple    # (score_p1, score_p2)
    player: int      # 1 or 2, the player whose turn it is
