# Balance-Sheet Resilience in Emerging Adulthood: Quantifying Liquidity Buffers, Early Equity Participation, and Shock Absorption Among Young Black Women (Ages 18–25)

**Author:** Tanesha Fuller  
**Program:** Justice for Black Girls — Black Girlhood Studies Fellowship  
**Institution:** New York University  
**Date:** February 2027  

---

## I. Introduction

Household financial economics and quantitative risk management increasingly examine how early balance-sheet composition shapes long-term economic mobility and downside resilience. Yet young Black women transitioning from late adolescence into emerging adulthood (ages 18–25) face acute liquidity fragility—with 73.2% lacking a three-month emergency cash reserve and 52.8% unable to cover an unexpected $400 expense using cash or cash equivalents—leaving them disproportionately exposed to macroeconomic inflation and income disruptions. This study aims to evaluate the comparative protective effects of liquid emergency cash reserves versus early retirement and equity market participation, establishing empirical asset-building thresholds that minimize financial vulnerability by age 25. Following a review of the historical and theoretical background, this prospectus outlines the core problem statement, research rationale, methodological scope and quantitative risk pipeline, and academic and community significance of the study.

## II. Background

Historically, structural barriers in labor markets, credit access, and intergenerational wealth transfers have prevented Black households from accumulating liquid financial buffers at the same rate as white peers—a dynamic early Black women economists such as Dr. Sadie Tanner Mossell Alexander documented as central to Black economic self-determination. In recent years, post-pandemic inflation spikes, rising rent burdens, and student loan repayment resumption have intensified financial strain among young adults entering the workforce. Foundational scholarship in stratification economics (Darity & Hamilton, 2012) demonstrates that racial wealth disparities stem primarily from structural asset deficits rather than individual consumption choices, while Black Girlhood Studies scholarship (Brown, 2013; Morris, 2016) highlights how adultification bias and the "Strong Black Woman" schema pressure young Black women to absorb familial and economic shocks without institutional support.

In this study, *emergency cash reserves* refer to liquid, non-penalty savings held in checking, savings, or cash accounts sufficient to cover unexpected expenses or three months of living costs; *early retirement and equity participation* refers to ownership of tax-advantaged employer-sponsored plans (401(k)/403(b)), Individual Retirement Accounts (IRAs/Roth IRAs), or taxable brokerage investments; and *financial vulnerability* denotes a composite state of subjective financial strain, monthly bill-payment delinquency, or inability to absorb a $400 liquidity shock without borrowing. While existing Federal Reserve and academic studies document aggregate racial-gender wealth gaps among mid-career adults, current literature rarely isolates the 18–25 transition window or quantifies the exact dollar thresholds at which liquid reserves and early investment accounts protect young Black women against income and inflation shocks.

## III. Problem Statement

Young Black women ages 18–25 navigate the transition from girlhood into independent adulthood with minimal margin for financial error. Empirical baseline analysis of the 2025 Federal Reserve Survey of Household Economics and Decisionmaking (SHED) indicates that 87.3% of Black women in this age cohort who hold neither a three-month emergency reserve nor investment accounts experience financial vulnerability, and 58.2% are unable to pay all monthly bills in full. Because mainstream financial literacy initiatives frequently offer generalized saving advice without stress-testing household balance sheets against real-world earnings volatility or cost-of-living spikes, young Black women and community organizations lack concrete, data-driven benchmarks for prioritizing emergency cash versus early equity compounding.

## IV. Rationale

The overarching goal of this research is to bridge quantitative financial risk modeling with Black Girlhood Studies to produce actionable, solution-oriented wealth-building benchmarks for young Black women. Specifically, this study pursues three primary objectives: (1) to measure baseline balance-sheet vulnerability across asset-holding tiers among Black women ages 18–25; (2) to estimate the marginal risk-reducing effects of liquid emergency savings and early retirement/equity participation while controlling for educational attainment, student debt, and income volatility; and (3) to simulate 12-month macroeconomic shock scenarios to identify minimum asset thresholds for financial stability. Accordingly, this study investigates the following research question:

> **Research Question:** *Under simulated income or inflation shocks, what specific asset-building thresholds (emergency cash reserves vs. early retirement/equity participation) minimize financial vulnerability by age 25?*

## V. Scope and Methodology

### Scope
This study investigates the U.S. household personal finance and retail wealth-building sector across the United States. The empirical analysis covers the 2025 wave of the Federal Reserve Survey of Household Economics and Decisionmaking (SHED), fielded in October 2025 (with optional multi-wave pooling across 2023–2025 for robustness checks). The target demographic is young Black women ages 18–25 ($n = 123$ in the 2025 wave), benchmarked against the broader U.S. young-adult cohort ages 18–25 ($N = 1,209$). Substantively, the study addresses household liquidity buffers, retirement and equity account ownership, monthly income volatility, and shock resilience during emerging adulthood.

### Methodology
This research employs a two-stage **quantitative econometric and stochastic simulation methodology**, combining survey-weighted Generalized Linear Modeling (binomial logistic regression) with a 10,000-trial Monte Carlo balance-sheet stress test. This methodology is uniquely suited to the research question because cross-sectional econometric regressions isolate the empirical association between current asset ownership and financial distress, while Monte Carlo stress testing—adapted from institutional credit and liquidity risk management—translates those structural relationships into concrete dollar thresholds under counterfactual income and inflation shocks.

**Data Collection Process:** Secondary, de-identified microdata were obtained directly from the public-use data repository of the Board of Governors of the Federal Reserve System (`public2025.csv`, $N = 12,934$ total respondents). Using a reproducible Python ingestion pipeline (`01_sample_check.ipynb`), the raw dataset was filtered by age (`ppage` 18–25), gender (`ppgender`), and race/ethnicity (`ppracem` and `ppethm`) to construct clean, documented analytical extracts (`shed2025_black_women_18_25.csv` and `shed2025_young_18_25.csv`), verifying zero missingness across core liquidity (`EF1`, `EF3_a`, `EF3_c`, `EF5C`) and investment (`K21_a`, `K21_b`, `K21_d`) indicators. Because the study relies exclusively on publicly available, de-identified federal survey data, it qualifies as non-human-subjects secondary research.

**Data Analysis Process:** Data analysis proceeds in three computational stages using Python (`pandas`, `numpy`, `statsmodels`, and `matplotlib`). First, survey-weighted descriptive profiling compares vulnerability rates and bill-payment distress across four mutually exclusive balance-sheet tiers (neither reserve nor investments, investments only, emergency cash only, and both combined). Second, a survey-weighted binomial logistic regression with heteroskedasticity-robust (HC1) standard errors (`02_baseline_risk_model.ipynb`) estimates odds ratios for financial vulnerability as a function of emergency fund ownership, retirement/investment participation, their interaction term, college attainment (`ED0`), student loan status (`SL21`), and month-to-month income volatility (`I9`). Third, a 10,000-trial Monte Carlo simulation (`03_monte_carlo_stress_test.ipynb`) subjects a median 18–25 balance sheet to stochastic earnings disruptions (1–3 months of lost income) and essential-cost inflation spikes (5%–12% plus unexpected $600 emergency expenses) across emergency cash levels from $0 to $10,000, identifying the exact reserve and early Roth/equity backstop thresholds required to keep distress probability below a 15% target risk ceiling.

## VI. Significance and Conclusion

Academically, this study contributes to stratification economics, household finance, and Black Girlhood Studies by demonstrating how quantitative risk-modeling techniques can center young Black women's material autonomy during the critical 18–25 transition. Practically, the findings provide concrete, evidence-based benchmarks for community financial empowerment initiatives—such as Delta Sigma Theta Sorority, Inc.’s *Financial Fortitude* programming, collegiate financial wellness workshops, and youth savings initiatives—showing that pairing liquid emergency reserves with early Roth IRA or equity participation reduces shock vulnerability far more effectively than either vehicle alone. Immediate next steps include finalizing robustness checks across pooled SHED waves, refining the visual threshold curves, and preparing the completed manuscript for undergraduate economics journal submission and conference presentation.

---

## References (APA 7th Edition)

Board of Governors of the Federal Reserve System. (2026). *Economic well-being of U.S. households in 2025*. Federal Reserve Board. https://www.federalreserve.gov/consumerscommunities/shed.htm

Brown, R. N. (2013). *Hear our truths: The creative potential of Black girlhood*. University of Illinois Press.

Darity, W., Jr., & Hamilton, D. (2012). Bold policies for economic justice. *The Review of Black Political Economy*, 39(1), 79–85. https://doi.org/10.1007/s12114-011-9129-8

Morris, M. W. (2016). *Pushout: The criminalization of Black girls in schools*. The New Press.
