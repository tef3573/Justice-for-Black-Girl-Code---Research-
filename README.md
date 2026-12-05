# Balance-Sheet Resilience & Shock Absorption Among Young Black Women (Ages 18–25)

**Research Question:** Under simulated income or inflation shocks, what specific asset-building thresholds (emergency cash reserves vs. early retirement/equity participation) minimize financial vulnerability by age 25?

## Key Empirical & Simulation Findings (2025 Federal Reserve SHED, $n = 123$)
| Asset-Building Tier | Sample ($n$) | Vulnerability Rate | Unable to Pay All Monthly Bills |
| :--- | :---: | :---: | :---: |
| **1. Neither Reserve nor Investments** | 55 | 87.3% | 58.2% |
| **2. Retirement / Investments Only** | 35 | 77.1% | 25.7% |
| **3. Emergency Cash Reserve Only** | 10 | 80.0% | 40.0% |
| **4. Both Reserve + Investments** | 23 | **52.2%** | **26.1%** |

- **12-Month Stress-Test Crossover (<15% Distress Ceiling):** Under simulated earnings disruptions and cost-of-living inflation spikes, young Black women holding **emergency cash alone** require **$7,000** to push distress probability below 15% (`10.7%`), whereas pairing **$4,000 in liquid cash** with a **$3,000 early Roth IRA / equity backstop** achieves comparable protection (`11.5%`) while preserving long-term compounding.

## Repository Structure
- `data/raw/` — Unmodified 2025 Federal Reserve SHED microdata (`public2025.csv`, ignored by Git)
- `data/processed/` — Cleaned cohort extracts (`shed2025_black_women_18_25.csv`, `shed2025_young_18_25.csv`)
- `notebooks/` — Cohort extraction (`01`), survey-weighted GLM risk regression (`02`), and 10,000-trial Monte Carlo stress test (`03`)
- `paper/` — APA 7th Edition truncated prospectus (`prospectus.md`) and figures (`figures/shock_threshold_curve.png`)
