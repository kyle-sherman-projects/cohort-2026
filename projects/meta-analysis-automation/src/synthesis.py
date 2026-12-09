"""Statistical synthesis: pooled effect sizes and forest plots.

This module operates on the extracted DataFrame. For Option A (hackweek scope),
synthesis is deliberately minimal:
    1. Filter to studies with comparable effect size types
    2. Compute random-effects pooled estimate
    3. Generate a forest plot
    4. Report heterogeneity (I^2)

We are NOT building a full meta-analytic toolkit. For anything beyond a basic
random-effects model, defer to PyMARE, metafor (R), or RevMan.
"""

from __future__ import annotations

import pandas as pd


def filter_comparable_studies(
    df: pd.DataFrame,
    outcome_domain: str,
    effect_size_type: str = "Cohen's d",
) -> pd.DataFrame:
    """Subset to studies with the same outcome domain and effect size metric."""
    raise NotImplementedError("Implement during hackweek")


def random_effects_pool(
    effect_sizes: pd.Series,
    standard_errors: pd.Series,
) -> dict:
    """Random-effects (DerSimonian-Laird) pooled estimate.

    Returns:
        dict with keys: pooled_es, pooled_se, ci_lower, ci_upper, i_squared, n_studies
    """
    raise NotImplementedError("Implement during hackweek")


def forest_plot(
    df: pd.DataFrame,
    pooled: dict,
    save_path: str = "outputs/forest_plot.png",
) -> None:
    """Generate and save a forest plot."""
    raise NotImplementedError("Implement during hackweek")
