"""
plot_figure1.py
---------------
Generates Figure 1 for sub-issue #20:
Two-panel visualization of #Assault (homicide) mortality rates per 100,000
(with 95% CIs) and Black-to-White Rate Ratios (RRs) across ages 0-24
(CDC WONDER Single-Race, 2018-2024).

Output: outputs/figures/fig1_homicide_disparity_0_24.png
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
PROC_DIR = REPO_ROOT / "data" / "processed"
OUT_DIR = REPO_ROOT / "outputs" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

RATES_CSV = PROC_DIR / "layer1_age_specific_rates.csv"
RRS_CSV = PROC_DIR / "layer1_black_white_rate_ratios.csv"
OUT_PNG = OUT_DIR / "fig1_homicide_disparity_0_24.png"

AGE_ORDER = [
    "< 1 year",
    "1-4 years",
    "5-9 years",
    "10-14 years",
    "15-19 years",
    "20-24 years",
]

def main() -> None:
    rates = pd.read_csv(RATES_CSV)
    rrs = pd.read_csv(RRS_CSV)

    # Filter to rankable #Assault (homicide), ages 0-24
    mask_rates = (
        rates["cause_name_clean"].str.lower().str.contains(r"assault \(homicide\)")
        & rates["is_rankable"].astype(bool)
        & rates["age_group"].isin(AGE_ORDER)
    )
    hom_rates = rates[mask_rates].copy()

    mask_rrs = (
        rrs["cause_name_clean"].str.lower().str.contains(r"assault \(homicide\)")
        & rrs["is_rankable"].astype(bool)
        & rrs["age_group"].isin(AGE_ORDER)
    )
    hom_rrs = rrs[mask_rrs].copy()

    hom_rrs["age_group"] = pd.Categorical(hom_rrs["age_group"], categories=AGE_ORDER, ordered=True)
    hom_rrs = hom_rrs.sort_values("age_group")

    x = np.arange(len(AGE_ORDER))
    width = 0.36

    # Extract Black & White rows aligned to AGE_ORDER
    black = (
        hom_rates[hom_rates["cohort"] == "Black Female"]
        .set_index("age_group")
        .reindex(AGE_ORDER)
    )
    white = (
        hom_rates[hom_rates["cohort"] == "White Female"]
        .set_index("age_group")
        .reindex(AGE_ORDER)
    )

    black_err = np.vstack([
        black["crude_rate_100k"] - black["ci_low_100k"],
        black["ci_high_100k"] - black["crude_rate_100k"],
    ])
    white_err = np.vstack([
        white["crude_rate_100k"] - white["ci_low_100k"],
        white["ci_high_100k"] - white["crude_rate_100k"],
    ])

    rr_err = np.vstack([
        hom_rrs["rate_ratio_bw"] - hom_rrs["rr_ci_low"],
        hom_rrs["rr_ci_high"] - hom_rrs["rate_ratio_bw"],
    ])

    # Styling
    plt.rcParams.update({
        "font.family": "sans-serif",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.6), dpi=300)
    fig.patch.set_facecolor("white")

    # Palette (Sisters in Purple-aligned plum + muted slate)
    c_black = "#5B2C6F"   # Deep purple
    c_white = "#95A5A6"   # Neutral slate gray
    c_rr = "#884EA0"      # Accent purple

    # --- Panel A: Rates per 100,000 ---
    b1 = ax1.bar(
        x - width / 2,
        black["crude_rate_100k"],
        width,
        yerr=black_err,
        capsize=3.5,
        color=c_black,
        edgecolor="white",
        linewidth=0.6,
        label="Black Female",
        error_kw={"elinewidth": 1.1, "ecolor": "#2C1635"},
    )
    b2 = ax1.bar(
        x + width / 2,
        white["crude_rate_100k"],
        width,
        yerr=white_err,
        capsize=3.5,
        color=c_white,
        edgecolor="white",
        linewidth=0.6,
        label="White Female",
        error_kw={"elinewidth": 1.1, "ecolor": "#566573"},
    )

    # Annotate values above Black bars
    for bar, val in zip(b1, black["crude_rate_100k"]):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.55,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            fontsize=8,
            fontweight="bold",
            color=c_black,
        )

    ax1.set_title("A. Homicide Rate per 100,000 (95% CI)", fontsize=12, fontweight="bold", pad=12, loc="left")
    ax1.set_ylabel("Crude Mortality Rate per 100,000", fontsize=10.5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(AGE_ORDER, fontsize=9.5)
    ax1.set_ylim(0, max(black["ci_high_100k"].max(), white["ci_high_100k"].max()) * 1.18)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.set_axisbelow(True)
    ax1.legend(frameon=False, fontsize=9.5, loc="upper left")

    # --- Panel B: Black-to-White Rate Ratios ---
    ax2.axhline(1.0, color="#7F8C8D", linestyle="--", linewidth=1.1, label="Parity (RR = 1.0)")
    ax2.errorbar(
        x,
        hom_rrs["rate_ratio_bw"],
        yerr=rr_err,
        fmt="o-",
        color=c_rr,
        ecolor="#4A235A",
        elinewidth=1.4,
        capsize=4,
        markersize=7.5,
        linewidth=2.2,
        label="Black-to-White RR (95% CI)",
    )

    for xi, rr_val, hi in zip(x, hom_rrs["rate_ratio_bw"], hom_rrs["rr_ci_high"]):
        ax2.text(
            xi,
            hi + 0.2,
            f"{rr_val:.2f}×",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
            color="#4A235A",
        )

    ax2.set_title("B. Black-to-White Rate Ratio (Ages 0–24)", fontsize=12, fontweight="bold", pad=12, loc="left")
    ax2.set_ylabel("Rate Ratio (Black / White)", fontsize=10.5)
    ax2.set_xticks(x)
    ax2.set_xticklabels(AGE_ORDER, fontsize=9.5)
    ax2.set_ylim(0, hom_rrs["rr_ci_high"].max() * 1.18)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.set_axisbelow(True)
    ax2.legend(frameon=False, fontsize=9.5, loc="upper left")

    fig.suptitle(
        "U.S. Female Homicide Mortality & Racial Disparity, Ages 0–24 (2018–2024)",
        fontsize=14,
        fontweight="bold",
        y=0.98,
    )
    fig.text(
        0.5,
        0.01,
        "Source: CDC WONDER Underlying Cause of Death (Single-Race, 2018–2024), #Assault (homicide). Error bars show 95% confidence intervals.",
        ha="center",
        fontsize=8.5,
        color="#566573",
    )

    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(OUT_PNG, dpi=300, facecolor="white")
    print(f"Saved Figure 1: {OUT_PNG}")


if __name__ == "__main__":
    main()