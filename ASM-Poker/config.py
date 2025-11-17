from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class PokerMASEnvConfig:
    """
    Configuration for the PokerMAS PettingZoo environment.

    Parameters
    ----------
    num_players:
        Number of players at the table. For PokerMAS we typically use heads-up
        games (num_players=2), but PettingZoo's Texas Hold'em also supports
        small tables (e.g., 3–5 players).
    render_mode:
        Rendering mode passed to PettingZoo (e.g. "human" for GUI or None).
    seed:
        Optional random seed for environment initialization.
    """

    num_players: int = 2
    render_mode: Optional[str] = None
    seed: Optional[int] = None
