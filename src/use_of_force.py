"""Residual comparisons used in Question 02."""

import numpy as np
import pandas as pd
from scipy.stats import norm


def bonferroni_residual_comparisons(female_residual: pd.Series) -> pd.DataFrame:
    """Compute approximate two-sided p-values and Bonferroni decisions.

    Parameters
    ----------
    female_residual : pandas.Series
        One unrounded adjusted residual per racial group, indexed by race.

    Returns
    -------
    pandas.DataFrame
        Residuals, unadjusted and adjusted p-values, and decisions at a
        family-wise significance level of 0.05, ordered by adjusted p-value.
    """
    p_value = 2 * norm.sf(female_residual.abs())
    # Treat the race-level comparisons as one family and cap adjusted p-values at one.
    p_adjusted = np.minimum(1, len(female_residual) * p_value)
    return pd.DataFrame({
        "Female residual": female_residual,
        "Two-sided p-value": p_value,
        "Bonferroni p-value": p_adjusted,
        "Significant at 0.05": p_adjusted < 0.05,
    }).sort_values("Bonferroni p-value")
