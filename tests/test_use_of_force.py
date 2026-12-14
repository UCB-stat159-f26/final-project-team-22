import pandas as pd
import pytest

from src.use_of_force import bonferroni_residual_comparisons, unique_subject_incidents


def test_bonferroni_residuals_use_two_sided_p_values():
    """Check equal p-values for opposite signs and adjustment across all groups."""
    residuals = pd.Series({"A": 3.0, "B": -3.0, "C": 0.0})
    result = bonferroni_residual_comparisons(residuals)

    assert result.loc["A", "Two-sided p-value"] == pytest.approx(0.002699796)
    assert result.loc["B", "Two-sided p-value"] == pytest.approx(0.002699796)
    assert result.loc["A", "Bonferroni p-value"] == pytest.approx(0.008099388)
    assert result.loc["C", "Bonferroni p-value"] == 1


def test_bonferroni_decisions_use_adjusted_p_values():
    """Check that a comparison can lose significance after correction."""
    residuals = pd.Series([2.1, -3.5] + [0.0] * 6, index=list("ABCDEFGH"))
    result = bonferroni_residual_comparisons(residuals)

    assert result.loc["A", "Two-sided p-value"] < 0.05
    assert not result.loc["A", "Significant at 0.05"]
    assert result.loc["B", "Significant at 0.05"]


def test_subject_ids_can_repeat_in_different_incidents():
    """Retain distinct incidents and exclude rows without a complete pair."""
    records = pd.DataFrame({
        "Incident_Number": ["A", "A", "B", None, "C"],
        "Subject_Incident_Number": ["831", "831", "831", "831", None],
    })
    assert unique_subject_incidents(records).index.tolist() == [0, 2]
