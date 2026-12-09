"""Validation: accuracy metrics for extracted fields vs gold-standard.

The gold standard is a hand-coded CSV with the same schema as StudyExtraction,
produced by two reviewers (Oluwaseun + Amanda) with disagreements resolved
by discussion. See data/gold/README.md (TODO) for coding protocol.

Validation breaks down by field type:
    - Categorical fields (design_type, grade_level): exact match, Cohen's kappa
    - Numeric fields (sample size, effect size): exact match within tolerance
    - Free-text fields (intervention_description): manual review or LLM-as-judge
"""

from __future__ import annotations

from typing import Optional

import pandas as pd


def load_gold_standard(path: str = "data/gold/gold_standard.csv") -> pd.DataFrame:
    """Load the hand-coded gold-standard CSV."""
    raise NotImplementedError("Implement once gold standard is coded")


def field_accuracy(
    predicted: pd.Series,
    gold: pd.Series,
    field_type: str = "categorical",
    tolerance: Optional[float] = None,
) -> dict:
    """Compute accuracy for a single field.

    Args:
        predicted: extracted values
        gold: gold-standard values
        field_type: 'categorical', 'numeric', or 'text'
        tolerance: for numeric fields, relative tolerance for "close enough"

    Returns:
        dict with keys: accuracy, n_compared, n_missing, kappa (if categorical)
    """
    raise NotImplementedError("Implement during hackweek")


def cohens_kappa(predicted: pd.Series, gold: pd.Series) -> float:
    """Cohen's kappa for inter-rater agreement on categorical fields."""
    raise NotImplementedError("Implement during hackweek")


def validation_report(
    extracted: pd.DataFrame,
    gold: pd.DataFrame,
) -> pd.DataFrame:
    """Produce per-field accuracy table for the full extraction run."""
    raise NotImplementedError("Implement during hackweek")
