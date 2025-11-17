"""
PokerMAS: PettingZoo-based multi-agent poker environment and utilities.

This package provides:
- A thin wrapper around PettingZoo's Texas Hold'em environment.
- Abstract policy interfaces and simple baseline policies.
- Training / self-play utilities.
- Tournament and logging tools suitable for MAS/ABM analysis.
"""

from .config import PokerMASEnvConfig
from .env import PokerMASEnv, make_env, make_parallel_env
from .policies import BasePolicy, RandomPolicy, FirstLegalPolicy
from .logging_utils import LoggingManager, RunSummary

__all__ = [
    "PokerMASEnvConfig",
    "PokerMASEnv",
    "make_env",
    "make_parallel_env",
    "BasePolicy",
    "RandomPolicy",
    "FirstLegalPolicy",
    "LoggingManager",
    "RunSummary",
]
