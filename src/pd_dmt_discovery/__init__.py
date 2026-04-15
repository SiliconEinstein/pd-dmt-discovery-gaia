"""PD DMT Discovery — Formalization of So et al. (2026).

TPP1 as a novel disease-modifying therapeutic target for Parkinson's disease,
identified via KG-based AI prediction and validated by transcriptomic,
functional, and structural analyses.
"""

from .motivation import *  # noqa: F401,F403
from .s2_methods import *  # noqa: F401,F403
from .s3_results import *  # noqa: F401,F403
from .s4_discussion import *  # noqa: F401,F403

__all__ = [
    "tpp1_is_novel_pd_dmt",
    "tpp1_has_proteolytic_mechanism",
    "tpp1_protective_role",
    "framework_is_generalizable",
]
