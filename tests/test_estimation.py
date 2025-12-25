import pytest
import pandas as pd
from popest.estimation import estimate_population, total_population


def test_estimate_population_default():
    df = pd.DataFrame({"id": [1], "area": [100]})
    out = estimate_population(df)
    assert "pop_est" in out.columns
    assert out.loc[0, "pop_est"] == 100 * 0.002


def test_total_population():
    df = pd.DataFrame({"id": [1,2], "area": [50, 50]})
    df2 = estimate_population(df)
    assert total_population(df2) == pytest.approx(100 * 0.002)


def test_fixed_statistic():
    df = pd.DataFrame({"id": [1,2,3], "area": [10, 20, 30]})
    df2 = estimate_population(df, method='fixed', statistic=3)
    assert (df2['pop_est'] == 3).all()
    assert total_population(df2) == 9
