"""New portfolio audit helper, not part of the original STAC67 submission.

Independently verify the archived model comparison from the authorized local
CSV with QR-based ordinary least squares and backward AIC selection.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "private-data" / "Life Expectancy Data.csv"


def prepare():
    df = pd.read_csv(DATA)
    df.columns = df.columns.str.strip().str.lower()
    df = df.rename(columns={
        "life expectancy": "life.expectancy", "adult mortality": "adult.mortality",
        "infant deaths": "infant.deaths", "percentage expenditure": "percentage.expenditure",
        "hepatitis b": "hepatitis.b", "under-five deaths": "under.five.deaths",
        "total expenditure": "total.expenditure", "hiv/aids": "hiv.aids",
        "thinness  1-19 years": "thinness.1.19.years",
        "thinness 5-9 years": "thinness.5.9.years",
        "income composition of resources": "income.composition.of.resources",
    })
    raw = (len(df), len(df.columns), df.country.nunique(), df.year.min(), df.year.max())
    d = df.dropna(subset=["alcohol", "thinness.5.9.years", "gdp",
                         "total.expenditure", "population", "hepatitis.b"])
    d = d[(d.schooling > 0) & (d.population > 100000) &
          (d["under.five.deaths"] > 0) &
          (d["income.composition.of.resources"] > 0) &
          (d["income.composition.of.resources"] <= 1)].copy()
    for new, old in [("log_under5", "under.five.deaths"),
                     ("log_pctexp", "percentage.expenditure"),
                     ("log_pop", "population"), ("log_hiv", "hiv.aids")]:
        d[new] = np.log1p(d[old])
    d["statusDeveloping"] = (d.status == "Developing").astype(int)
    d["adult2"] = d["adult.mortality"] ** 2
    d["alcohol:thinness.5.9.years"] = d.alcohol * d["thinness.5.9.years"]
    d["adult.mortality:log_hiv"] = d["adult.mortality"] * d.log_hiv
    d["log_under5:income.composition.of.resources"] = (
        d.log_under5 * d["income.composition.of.resources"])
    return d, raw


def fit(cols, d):
    a = d[["life.expectancy"] + cols].dropna()
    y = a["life.expectancy"].to_numpy()
    X = np.column_stack([np.ones(len(a)), a[cols].to_numpy()])
    q, r = np.linalg.qr(X)
    coef = np.linalg.solve(r, q.T @ y)
    e = y - X @ coef
    n, p = X.shape
    rss = e @ e
    r2 = 1 - rss / np.sum((y - y.mean()) ** 2)
    adj = 1 - (1 - r2) * (n - 1) / (n - p)
    deviance = n * (np.log(2 * np.pi) + 1 + np.log(rss / n))
    press = np.sum((e / (1 - (q * q).sum(axis=1))) ** 2)
    return {
        "n": n, "predictors": p - 1, "r_squared": r2,
        "adjusted_r_squared": adj, "mse": rss / n,
        "aic": deviance + 2 * (p + 1), "bic": deviance + np.log(n) * (p + 1),
        "press": press, "press_per_observation": press / n,
        "residual_variance": rss / (n - p),
    }


def backward_aic(cols, d):
    while True:
        current = fit(cols, d)
        candidates = []
        for c in cols:
            # Preserve interaction hierarchy and the lower-order adult mortality term.
            if any(c in t.split(":") for t in cols if ":" in t):
                continue
            if c == "adult.mortality" and "adult2" in cols:
                continue
            reduced = [t for t in cols if t != c]
            result = fit(reduced, d)
            if result["n"] == current["n"]:
                candidates.append((result["aic"], reduced))
        if not candidates:
            return current
        best_aic, best_cols = min(candidates, key=lambda x: x[0])
        if best_aic >= current["aic"]:
            return current
        cols = best_cols


def main():
    d, raw = prepare()
    assert tuple(raw) == (2938, 22, 193, 2000, 2015)
    assert len(d) == 1107 and d.country.nunique() == 105
    base = ["alcohol", "thinness.5.9.years", "adult.mortality", "log_under5",
            "total.expenditure", "diphtheria", "income.composition.of.resources",
            "log_pctexp", "log_pop", "log_hiv"]
    # Starting specifications are taken from the supplied R Markdown source.
    specs = {
        "Main effects": base + ["statusDeveloping", "measles"],
        "Reduced interaction": base + ["statusDeveloping", "alcohol:thinness.5.9.years",
                                      "adult.mortality:log_hiv",
                                      "log_under5:income.composition.of.resources"],
        "Polynomial interaction": base + ["adult2", "alcohol:thinness.5.9.years",
                                          "adult.mortality:log_hiv"],
    }
    actual = pd.DataFrame([{"model": name, **backward_aic(cols, d)}
                           for name, cols in specs.items()]).set_index("model")
    archived = pd.read_csv(ROOT / "results/model_comparison.csv").set_index("model")
    for col in archived.columns:
        np.testing.assert_allclose(actual[col], archived[col], rtol=0, atol=0.000002)
    print(actual.round(6).to_string())
    print("\nVerified all archived comparison metrics against the supplied data.")


if __name__ == "__main__":
    main()
