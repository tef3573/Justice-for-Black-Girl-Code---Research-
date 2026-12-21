"""
compute_mortality_rates.py
--------------------------
Computes age-specific crude mortality rates per 100,000, 95% confidence
intervals (exact Poisson for D < 100; normal approximation for D >= 100),
and Black-to-White Rate Ratios (RRs) with 95% CIs across target age groups
using parsed CDC WONDER D158 outputs from clean_wonder.py.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import chi2

REPO_ROOT = Path(__file__).resolve().parents[1]
PROC_DIR = REPO_ROOT / "data" / "processed"
INPUT_CSV = PROC_DIR / "wonder_d158_causes_all.csv"
OUT_RATES = PROC_DIR / "layer1_age_specific_rates.csv"
OUT_RRS = PROC_DIR / "layer1_black_white_rate_ratios.csv"

AGE_COL_CANDIDATES = [
    "Five-Year Age Groups",
    "Ten-Year Age Groups",
    "Age Group",
]

def _pick_col(df: pd.DataFrame, candidates: list[str]) -> str:
    for col in candidates:
        if col in df.columns:
            return col
    raise KeyError(f"None of {candidates} found in columns: {list(df.columns)}")


def compute_rate_ci(deaths: float, population: float, per: float = 100_000.0):
    """Return (crude_rate, ci_low, ci_high) per 100,000."""
    if pd.isna(deaths) or pd.isna(population) or population <= 0:
        return np.nan, np.nan, np.nan

    rate = (deaths / population) * per
    if deaths == 0:
        upper = (chi2.ppf(0.975, 2) / 2.0) / population * per
        return 0.0, 0.0, upper
    if deaths < 100:
        lower = (chi2.ppf(0.025, 2 * deaths) / 2.0) / population * per
        upper = (chi2.ppf(0.975, 2 * (deaths + 1)) / 2.0) / population * per
        return rate, lower, upper

    se = (np.sqrt(deaths) / population) * per
    return rate, max(0.0, rate - 1.96 * se), rate + 1.96 * se


def compute_rr_ci(d_black: float, p_black: float, d_white: float, p_white: float):
    """Return (rate_ratio, rr_ci_low, rr_ci_high) comparing Black vs. White."""
    if (
        pd.isna(d_black) or pd.isna(p_black) or p_black <= 0
        or pd.isna(d_white) or pd.isna(p_white) or p_white <= 0
        or d_black <= 0 or d_white <= 0
    ):
        return np.nan, np.nan, np.nan

    r_black = d_black / p_black
    r_white = d_white / p_white
    rr = r_black / r_white
    se_log = np.sqrt((1.0 / d_black) + (1.0 / d_white))
    return rr, np.exp(np.log(rr) - 1.96 * se_log), np.exp(np.log(rr) + 1.96 * se_log)


def main() -> None:
    if not INPUT_CSV.exists():
        raise FileNotFoundError(f"Run src/clean_wonder.py first. Missing: {INPUT_CSV}")

    df = pd.read_csv(INPUT_CSV)
    age_col = _pick_col(df, AGE_COL_CANDIDATES)
    df["age_group"] = df[age_col].astype(str).str.strip()

    df["deaths"] = pd.to_numeric(df["deaths"], errors="coerce")
    df["population"] = pd.to_numeric(df["population"], errors="coerce")

    ci_vals = df.apply(lambda r: compute_rate_ci(r["deaths"], r["population"]), axis=1)
    df["crude_rate_100k"] = [v[0] for v in ci_vals]
    df["ci_low_100k"] = [v[1] for v in ci_vals]
    df["ci_high_100k"] = [v[2] for v in ci_vals]

    df.to_csv(OUT_RATES, index=False)
    print(f"Saved age-specific rates: {OUT_RATES} ({len(df):,} rows)")

    keys = ["age_group", "cause_code", "cause_name_clean", "is_rankable", "cause_type"]
    black = df[df["cohort"] == "Black Female"][keys + ["deaths", "population", "crude_rate_100k"]].rename(
        columns={
            "deaths": "deaths_black",
            "population": "pop_black",
            "crude_rate_100k": "rate_black_100k",
        }
    )
    white = df[df["cohort"] == "White Female"][keys + ["deaths", "population", "crude_rate_100k"]].rename(
        columns={
            "deaths": "deaths_white",
            "population": "pop_white",
            "crude_rate_100k": "rate_white_100k",
        }
    )

    merged = pd.merge(black, white, on=keys, how="inner")
    rr_vals = merged.apply(
        lambda r: compute_rr_ci(r["deaths_black"], r["pop_black"], r["deaths_white"], r["pop_white"]),
        axis=1,
    )
    merged["rate_ratio_bw"] = [v[0] for v in rr_vals]
    merged["rr_ci_low"] = [v[1] for v in rr_vals]
    merged["rr_ci_high"] = [v[2] for v in rr_vals]

    merged.to_csv(OUT_RRS, index=False)
    print(f"Saved Black-to-White rate ratios: {OUT_RRS} ({len(merged):,} rows)")

    homicide = merged[merged["cause_name_clean"].str.lower().str.contains(r"assault \(homicide\)") & merged["is_rankable"]]
    if not homicide.empty:
        cols = ["age_group", "deaths_black", "rate_black_100k", "deaths_white", "rate_white_100k", "rate_ratio_bw", "rr_ci_low", "rr_ci_high"]
        print("\nPreview — #Assault (homicide) Black-to-White Rate Ratios:")
        print(homicide[cols].sort_values("age_group").to_string(index=False))


if __name__ == "__main__":
    main()