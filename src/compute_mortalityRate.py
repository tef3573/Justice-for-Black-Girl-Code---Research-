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