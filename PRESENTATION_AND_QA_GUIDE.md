# Presentation & Q&A Master Guide
**Project:** *Spatial, Seasonal, and Meteorological Drivers of Air Quality (PM2.5) Across Major Cambodian Cities (2023–2025)*  
**Format:** 10-minute presentation + 5-minute Q&A (4–5 team members)

---

## Part 1: 10-Minute Slide-by-Slide Plan (10 Slides)

Use **1 minute per slide** so you finish cleanly at **9:30–10:00** with zero rushing.

| Slide | Time | Suggested Speaker (5-person / 4-person) | Visual / Chart to Paste | Core Message to Say Out Loud |
| :--- | :---: | :--- | :--- | :--- |
| **1. Title & Research Questions** | 0:45 | Member 1 (PM) | Clean title + Cambodia map/3 cities | Introduce the 3 cities (Phnom Penh, Siem Reap, Sihanoukville) and your **3 Research Questions (RQ1–RQ3)**. |
| **2. Dataset & Cleaning (L02)** | 0:50 | Member 2 (Data Eng.) | Summary box: `3,288 rows × 19 cols`, `0 missing`, `0 duplicates` | Real public data from Open-Meteo (CAMS + ERA5), 3 full years (2023–2025). Mention we **retained** 157 PM2.5 outliers because they are real Dry-season haze events, not sensor errors. |
| **3. Descriptive Stats & Seasonal Cycle (L01–L02)** | 1:10 | Member 2 (Data Eng.) | `figures/checkpoint1/02_boxplots_pm25_city_season.png` + `06_monthly_seasonal_profile.png` | **Strictly descriptive:** Phnom Penh averages **19.0 µg/m³** (51% of days above WHO's 15 µg/m³ limit), Siem Reap **13.3**, Sihanoukville **11.9**. Dry season (**18.9**) is nearly **double** Wet season (**10.6**), peaking in **March–April**. |
| **4. Distributions & Probability Risk (L03)** | 1:00 | Member 3 (Statistician) | `figures/checkpoint1/07_qq_plots_normality.png` + `08_probability_models.png` | Raw PM2.5 is right-skewed ($W = 0.837$); `log(PM2.5)` is nearly Normal ($W = 0.988$). Binomial model: Phnom Penh has a **70.5%** chance of $\ge 5$ unhealthy days in a 30-day Dry month vs. **4.1%** (Siem Reap) and **0.3%** (Sihanoukville). |
| **5. Hypothesis Testing — RQ1 (L04)** | 1:05 | Member 3 (Statistician) | `figures/checkpoint2/01_hypothesis_tests.png` | **Inferential starts here:** Dry > Wet (+8.26 µg/m³, $p < 0.001$), Phnom Penh > WHO 15 µg/m³ ($p < 0.001$), Phnom Penh unhealthy share > Sihanoukville (+9.8 pp, $p < 0.001$). **Surprise:** Weekday vs. Weekend shows **no difference** ($p = 0.68$) → regional haze/weather outweighs commuter cycles. |
| **6. One-Way & Two-Way ANOVA — RQ1 (L05)** | 1:05 | Member 4 (Reviewer/Stat.) | `figures/checkpoint2/02_anova_tukey_interaction.png` | All 3 cities differ significantly (ANOVA, Welch, Kruskal–Wallis all $p < 0.001$; Tukey HSD confirms all 3 pairs). **Bonus Two-Way ANOVA:** Significant `City × Season` interaction ($p = 0.0001$) — monsoon rains clean Siem Reap & Sihanoukville to ~8–9 µg/m³, while Phnom Penh stays near ~15 µg/m³. |
| **7. Chi-Square Independence — RQ1 (L06)** | 0:55 | Member 4 (Reviewer/Stat.) | `figures/checkpoint1/03_barchart_aqi_categories.png` + `figures/checkpoint2/03_chisquare_residuals.png` | AQI risk category strongly depends on **City** ($\chi^2 = 318.1, p < 0.001$, Cramér's $V = 0.22$) and **Season** ($\chi^2 = 492.5, p < 0.001$, $V = 0.39$). All expected counts $\ge 59.7$. Standardized residuals pinpoint Phnom Penh & Dry season as unhealthy hotspots. |
| **8. Multiple Regression — RQ2 (L07)** | 1:10 | Member 5 (Storyteller) | `figures/checkpoint2/04_regression_diagnostics.png` | Full `log(PM2.5)` model explains **46.9%** of variance (Adj. $R^2 = 0.469$, residual $W = 0.9984$, all VIFs $\le 3.04$). Wind (**−6.9%** per km/h) and humidity (**−1.7%**) clean the air; higher temp (**+6.8%**), Dry season (**+46.8%**), and Phnom Penh (**+39.0%**) raise it. |
| **9. Time Series & 2026 Forecast — RQ3 (L08)** | 1:10 | Member 5 (Storyteller) | `figures/checkpoint2/05_timeseries_decomposition.png` + `06_timeseries_forecast.png` | Decomposition shows a clear 12-month wave (+13.5 µg/m³ in March, −7.8 in August) + a 2025 surge. **Holt–Winters** beats SARIMA and Moving Average on 2025 holdout (**RMSE = 9.09, MAPE = 20.4%**). Forecast: Phnom Penh peaks at **32.6–33.3 µg/m³ in Mar–Apr 2026** before dropping to **14.7** in June. |
| **10. Conclusions, Limitations & Policy** | 0:50 | Member 1 (PM) | 3 crisp bullets + 3 limitation bullets | Summarize RQ1–RQ3 answers, state dataset limitations honestly (reanalysis model vs. street sensors), and give 3 practical recommendations (Dry-season health alerts in Phnom Penh during Feb–Apr, targeting regional burning + urban baseline emissions, expanding ground sensors). |

*(For a **4-person team**: Member 1 takes Slides 1 & 10; Member 2 takes Slides 2 & 3; Member 3 takes Slides 4, 5 & 6; Member 4 takes Slides 7, 8 & 9 — roughly 2.5 minutes each!)*

---

## Part 2: Plain-English Concept Cheat Sheet (Understand Every Number)

### 1. Descriptive vs. Inferential Statistics (Lecture 01)
* **Descriptive statistics** only summarize *our collected sample* (2023–2025): means, medians, SDs, IQRs, percentages, histograms, box plots. No p-values or generalization.
* **Inferential statistics** use probability theory to test hypotheses and generalize beyond our sample: Shapiro–Wilk, t-tests, Mann–Whitney U, ANOVA, Chi-square, regression p-values/CIs, and forecasting intervals.

### 2. Why Mean > Median & Why We Kept Outliers (Lecture 02)
* Overall PM2.5 **mean (14.73)** is higher than **median (11.50)** because PM2.5 is **right-skewed** (`skewness = 1.74`)—most days are moderate, but severe Dry-season haze days pull the average upward.
* The IQR rule flagged **157 high PM2.5 days** (`> 36.26 µg/m³`, max `92.15` on 2025-03-23). Because **88.5%** happened in the Dry season with low wind and zero rain, they are **real pollution events**, NOT typos. Deleting them would falsely make Cambodia's air look cleaner than it is!

### 3. Distributions & Probability Models (Lecture 03)
* **Q–Q Plot & Shapiro–Wilk:** If data are Normal, dots hug the diagonal red line and $W \approx 1.0$. Raw PM2.5 curves sharply ($W = 0.837$ — not Normal). Taking `log(PM2.5)` makes the Q–Q plot nearly straight ($W = 0.988$ overall; $W = 0.9984$ for regression residuals!).
* **Binomial ($n = 30$ Dry days):** Models *"how many unhealthy days out of 30?"* assuming constant daily risk $p$. Phnom Penh's $p = 0.191$ gives a **70.5%** chance of $\ge 5$ unhealthy days in a month.
* **Poisson ($\lambda = 5.78$ days/month) & Overdispersion:** A pure Poisson model assumes Variance = Mean. Our actual monthly variance is **64.89** (**11.2×** the mean!) because haze arrives in **multi-day clusters** during March–April rather than random independent days. Pointing this out shows deep understanding!
* **Log-Normal:** Because `log(PM2.5)` is roughly Normal, `PM2.5` follows a **Log-Normal** distribution. It predicts **16.0%** of Phnom Penh Dry-season days exceed 35.4 µg/m³, very close to the actual **18.2%**.

### 4. Hypothesis Testing (Lecture 04)
Every test follows the same 4 steps: state $H_0$ & $H_1$ → check assumptions → compute test statistic, $p$-value, and 95% CI → decide at $\alpha = 0.05$.
* **Why Welch's $t$-test instead of Student's $t$-test?** Levene's test ($p < 0.001$) showed Dry and Wet seasons have unequal variances (`SD = 11.25` vs. `6.55`), so Welch's $t$ is safer.
* **Why ALSO run Mann–Whitney $U$ & Wilcoxon signed-rank?** Because raw PM2.5 failed normality! When both parametric and non-parametric tests agree ($p < 0.001$), our conclusion is airtight.
* **What does "Fail to reject $H_0$" mean for Weekday vs. Weekend ($p = 0.68$)?** We never say *"we proved they are equal."* We say *"we found no statistically significant evidence of a difference between weekday and weekend PM2.5 in Phnom Penh."*

### 5. ANOVA (Lecture 05)
* **Why ANOVA instead of running 3 separate t-tests?** Running multiple t-tests inflates the **Type I error (false positive) rate** above 5%. One-way ANOVA tests all 3 cities simultaneously in one overall $F$-test.
* **Why Tukey's HSD after ANOVA?** ANOVA only tells you *"at least one city is different"*—it doesn't say *which* pair. Tukey's HSD compares every pair while keeping the overall error rate at 5%.
* **What is the Two-Way ANOVA `City × Season` interaction ($p = 0.0001$)?** An interaction means the *effect of season depends on which city you are in*. Specifically, Wet-season rain brings Siem Reap and Sihanoukville down to almost identical clean levels (~8–9 µg/m³), while Phnom Penh still sits much higher (~14.8 µg/m³) due to year-round urban emissions.

### 6. Chi-Square Test of Independence (Lecture 06)
* **Why Chi-Square?** Both variables (`city` and `aqi_category`, or `season` and `aqi_category`) are **categorical**.
* **Expected count rule:** Every cell's expected count must be $\ge 5$ (ours are $\ge 59.7$ and $\ge 88.9$ — easily passed).
* **Why report Cramér's $V$?** With $n = 3,288$, even tiny effects give $p < 0.001$. **Cramér's $V$** measures the *strength* of the relationship from 0 to 1 (`0.22` for City = moderate-to-large; `0.39` for Season = large).
* **Standardized Residuals:** Values beyond $\pm 2$ show *which exact cells* caused the significant result (e.g., Phnom Penh Unhealthy = `+8.46`, meaning way more unhealthy days than expected by chance).

### 7. Correlation & Multiple Linear Regression (Lecture 07)
* **Pearson $r$ vs. Spearman $\rho$:** Pearson measures straight-line correlation; Spearman measures monotonic (rank) correlation and isn't distorted by skewed outliers (like heavy rainfall spikes).
* **Why regress on `log(PM2.5)` instead of raw `PM2.5`?** Raw PM2.5 residuals are skewed and funnel-shaped. Logging `PM2.5` yields nearly perfect residual normality ($W = 0.9984$) and lets us interpret every slope cleanly as an **approximate % change in PM2.5** (`(exp(β) - 1) × 100%`).
* **VIF (Variance Inflation Factor):** Checks if predictors are redundant with each other. All our VIFs are `1.27–3.04` (well below the warning cutoff of 5).
* **HC3 Robust Standard Errors:** Breusch–Pagan ($p < 0.001$) showed unequal residual spread (heteroscedasticity). HC3 adjusts the standard errors so our $t$-stats, $p$-values, and 95% CIs remain valid.
* **Durbin–Watson = `0.463`:** Values near `2.0` mean independent residuals. `0.463` means today's pollution strongly depends on yesterday's—which is *why* we move to **Time Series Analysis** next!

### 8. Time Series Analysis & Forecasting (Lecture 08)
* **Why aggregate to Monthly (36 months) instead of Daily?** Daily data has massive day-to-day weather noise; monthly averages reveal the clean 12-month monsoon cycle ($s = 12$) clearly.
* **Classical Additive Decomposition:** Splits the series into **Trend** (centered 12-month moving average) + **Seasonal** (fixed 12-month repeating pattern: `+13.5` in March, `−7.8` in August) + **Residual** (unexplained spikes, like the severe Mar–Apr 2025 haze).
* **Why Holdout Split (Train 2023–2024, Test 2025)?** To test how well each model predicts *unseen future data*—not just how well it memorizes the past.
* **Error Metrics:** **MAE** = average absolute error in µg/m³; **RMSE** = penalizes big misses (like peak haze months) more heavily; **MAPE** = average percentage error. **Holt–Winters Additive ES** won all three (`MAE = 5.98, RMSE = 9.09, MAPE = 20.4%`).

---

## Part 3: Top 15 Likely Lecturer Q&A Questions & 20-Second Answers

### Q1. "Why didn't you remove the 157 PM2.5 outliers?"
> **Answer:** "We checked when and where those outliers happened—88.5% occurred in the Dry season during low wind and zero rain, mostly in Phnom Penh. Those are genuine smoke and haze episodes, not data entry errors. Removing real extreme pollution days would bias our averages downward and hide public health risk, so we kept them and used `log(PM2.5)` plus non-parametric tests to handle the skewness."

### Q2. "Your Shapiro–Wilk test on `log(PM2.5)` still gave $p < 0.05$. Didn't normality fail?"
> **Answer:** "With a large sample size ($n = 3,288$), Shapiro–Wilk has very high statistical power and rejects normality even for tiny, practically harmless deviations. That's why we inspected both the $W$ statistic and the Q–Q plot—`log(PM2.5)` improved $W$ from `0.837` to `0.988` (and `0.9984` for our regression residuals), showing near-normal shape. Even so, we still verified every key test with non-parametric alternatives (Mann–Whitney $U$ and Kruskal–Wallis), and all conclusions matched."

### Q3. "Why did you run both parametric (t-test / ANOVA) and non-parametric (Mann–Whitney / Kruskal–Wallis) tests?"
> **Answer:** "Because raw PM2.5 violated normality and equal variance (Levene's $p < 0.001$). Parametric Welch tests give interpretable mean differences and confidence intervals (supported by the Central Limit Theorem for large $n$), while non-parametric tests verify the result doesn't depend on normality. Having both agree gives much stronger confidence in our findings."

### Q4. "Why does Rainfall have a NEGATIVE correlation (−0.26) in EDA, but a slightly POSITIVE coefficient (+0.7%) in your multiple regression?"
> **Answer:** "That's a classic shared-variance (suppression) effect. Rainfall and humidity are strongly correlated ($\rho = 0.82$), and both peak in the Wet season. Once `humidity` and `season` are already in the regression model absorbing the big monsoon washout effect, the small remaining partial slope on daily rainfall slightly reverses sign. Importantly, VIF stayed below 3.1, so overall model predictions remain stable."

### Q5. "Why is Siem Reap −10.7% LOWER than Sihanoukville in your regression when Sihanoukville had a lower average PM2.5 (11.87 vs. 13.29)?"
> **Answer:** "Great catch! Unadjusted, Sihanoukville is cleaner than Siem Reap. However, Sihanoukville is on the coast and gets stronger winds and higher humidity. When our regression holds wind speed, humidity, temperature, and season constant, Sihanoukville's weather advantage is removed—revealing that **favorable coastal meteorology**, rather than lower local emissions alone, explains why Sihanoukville beats Siem Reap. By contrast, Phnom Penh stays **+39% higher** even *after* controlling for weather, reflecting true urban emissions."

### Q6. "Why didn't you include PM10, US AQI, or Ozone in your regression to get a higher $R^2$?"
> **Answer:** "Because PM10 and US AQI are directly calculated from or co-measured alongside PM2.5 ($r = 0.95$). Putting them as predictors would be circular (severe multicollinearity) and wouldn't answer RQ2, which asks how *weather* drives PM2.5. Using only meteorological and location/season predictors gives an honest Adjusted $R^2$ of 46.9%."

### Q7. "Your Durbin–Watson is 0.463 and Breusch–Pagan failed. Isn't your regression invalid?"
> **Answer:** "Ordinary OLS standard errors would be biased, yes—that's why we applied **HC3 heteroscedasticity-robust standard errors** to fix the unequal variance. As for Durbin–Watson = 0.463, daily air quality is naturally autocorrelated because haze lingers from one day to the next. That's a known limitation of static daily OLS, and it's the exact reason we also conducted a **Time Series analysis** in Section 5."

### Q8. "Your Weekday vs. Weekend test had $p = 0.68$. Does that prove traffic doesn't cause pollution?"
> **Answer:** "No—two reasons. First, failing to reject $H_0$ means we found no significant difference, not proof of zero effect. Second, in Phnom Penh, traffic stays fairly busy even on weekends, and regional Dry-season haze/weather shifts are so large that they mask any small weekday–weekend gap. Also, Open-Meteo uses regional atmospheric modeling (~10–40 km grid), which smooths out hyper-local rush-hour street spikes."

### Q9. "Why did you report Cramér's $V$ after the Chi-square test?"
> **Answer:** "A Chi-square $p$-value only tells us whether an association is unlikely to be due to chance—and with 3,288 rows, even tiny differences give $p < 0.001$. Cramér's $V$ tells us the **practical strength** of the relationship: `0.22` (moderate-to-large) for City × AQI and `0.39` (large) for Season × AQI."

### Q10. "Why did Holt–Winters beat SARIMA on the 2025 forecast, and why was RMSE still 9.09 µg/m³?"
> **Answer:** "Two reasons: First, our training set had only 24 months (2 seasonal cycles), and Holt–Winters Additive ES handles short seasonal series smoothly without over-reacting to year-to-year swings—whereas SARIMA's seasonal differencing carried forward the dip from 2023 to 2024 as a downward drift. Second, March–April 2025 had an unusually severe haze spike (~47 µg/m³ vs. ~25–33 in 2023–2024), which no purely historical model could foresee without wildfire/burning data—explaining the 9.09 µg/m³ RMSE."

### Q11. "Why did you aggregate daily data to monthly for Time Series instead of forecasting daily?"
> **Answer:** "Daily PM2.5 has high day-to-day weather volatility and a long seasonal period ($s = 365$), which makes classical decomposition and ARIMA unstable on a 3-year sample. Monthly averages ($n = 36, s = 12$) cleanly separate trend, monsoon seasonality, and residuals for a 6-month policy outlook."

### Q12. "Why did your Poisson check show overdispersion (`Var/Mean = 11.2`)?"
> **Answer:** "A Poisson distribution assumes events occur independently at a constant rate. In Cambodia, unhealthy air days cluster heavily in February–April and come in multi-day stagnant-weather streaks, so some dry months have 0 unhealthy days while March–April can have 15–20+. That creates much higher variance than a Poisson model expects—a great example of why we always check model assumptions."

### Q13. "What are the main limitations of your dataset and analysis?"
> **Answer:** "(1) **Modeled vs. ground data:** Open-Meteo relies on CAMS atmospheric modeling and ERA5 reanalysis rather than physical street-level sensors, so hyper-local traffic hotspots may be underestimated. (2) **Short time span:** 3 years (36 months) captures annual seasonality well, but is too short to separate multi-year climate trends like El Niño from permanent trends. (3) **Omitted emission drivers:** We have weather variables, not direct daily measurements of agricultural burning, regional transboundary smoke, or traffic volume."

### Q14. "What real-world recommendations follow from your results?"
> **Answer:** "(1) **Targeted Dry-season health advisories** in Phnom Penh from **February to April**, when monthly PM2.5 exceeds 30 µg/m³ and there is a 70.5% chance of $\ge 5$ unhealthy days/month. (2) **Dual-track air policy:** Combating regional Dry-season biomass burning helps all 3 cities, while Phnom Penh also needs year-round urban emission controls (vehicles, construction, industry) since it stays +39% higher even in the Wet season. (3) **Expand public ground-level monitoring** across provinces to validate satellite/model forecasts."

### Q15. "How did you ensure your code is reproducible, and why didn't you use `statsmodels`?"
> **Answer:** "We separated raw data collection (`fetch_and_merge_data.py`), exploratory analysis (`checkpoint1_eda.ipynb`), and inferential/time-series analysis (`checkpoint2_inferential.ipynb`), keeping the raw JSON files and cleaned CSV in the same folder. We implemented Checkpoint 2 using standard `numpy`, `pandas`, and `scipy` because Windows Application Control blocked a `statsmodels` DLL on our machine—making our notebooks 100% portable and reproducible on any standard Python setup."
