# Project Study Guide: Cambodia Air Quality & Weather Statistical Analysis (2023–2025)

This guide explains **everything in our project in plain English** so every team member can understand the dataset, explain every statistical lesson (Lectures 01–08), and present or answer Q&A questions confidently.

---

## 1. Project Objective — What Are We Trying to Do?

### Big Picture Goal
Air pollution—especially fine particulate matter (**PM2.5**)—is a major health concern in Cambodia, particularly during the hot Dry season when smoke and haze build up across cities.

Our goal is to use a real, public 3-year dataset (**2023–2025**, `3,288` daily records across **Phnom Penh**, **Siem Reap**, and **Sihanoukville**) and apply the **complete statistical workflow (Lectures 01–08)** to answer **three real-world research questions**:

1. **RQ1 (Spatial & Seasonal Differences):** Do daily PM2.5 levels and unhealthy-air risk categories differ significantly across **Phnom Penh**, **Siem Reap**, and **Sihanoukville**, and between Cambodia's **Dry** and **Wet** seasons (as well as Weekdays vs. Weekends)?
2. **RQ2 (Weather Drivers):** How strongly do meteorological factors (**temperature, relative humidity, wind speed, and rainfall**) predict daily PM2.5 concentrations?
3. **RQ3 (Trends & Forecasting):** What long-term trend and repeating annual seasonal pattern exist in **Phnom Penh's** PM2.5 levels, and what are the forecasted levels for **January–June 2026**?

### Data Sources
* **Air Quality Data:** Open-Meteo Air Quality API (powered by **Copernicus Atmosphere Monitoring Service — CAMS**)
* **Historical Weather Data:** Open-Meteo Historical Weather API (powered by **ERA5 meteorological reanalysis**)
* **Coverage:** 3 full calendar years (`2023-01-01` to `2025-12-31` = `1,096` days × `3` cities = **`3,288` rows**, `0` missing values, `0` duplicate `(date, city)` records), aligned to Cambodia local time (`Asia/Phnom_Penh`, UTC+7).

---

## 2. Data Dictionary — What Every Column Means (`cambodia_air_quality_cleaned.csv`)

Our cleaned dataset has **19 columns** (16 core columns from `fetch_and_merge_data.py` + 3 derived helper columns added during Checkpoint 1 cleaning).

### A. Time & Location Identifiers (4 Columns)
| Column | Type | Values / Unit | Plain-English Meaning | Where Used |
| :--- | :--- | :--- | :--- | :--- |
| `date` | Date / Time | `2023-01-01` to `2025-12-31` | Calendar date in Cambodia local time (`Asia/Phnom_Penh`). | Sorting, duplicate checks, Time Series (L08) |
| `city` | Categorical (3 groups) | `Phnom Penh`, `Siem Reap`, `Sihanoukville` | Three distinct Cambodian geographies: urban capital (`Phnom Penh`), northern inland city (`Siem Reap`), and coastal city (`Sihanoukville`). | Group descriptive stats (L01), Box plots (L02), ANOVA (L05), Chi-square (L06), Regression (L07) |
| `year` | Time (Discrete) | `2023`, `2024`, `2025` | Calendar year extracted from `date`. | Monthly aggregation & Train/Test split (L08) |
| `month` | Time (Discrete) | `1` (Jan) – `12` (Dec) | Calendar month extracted from `date`. | Monthly seasonal profile chart (L02), Poisson monthly counts (L03), Time Series (L08) |

### B. Categorical Grouping Columns (3 Columns)
| Column | Type | Values | Plain-English Meaning | Where Used |
| :--- | :--- | :--- | :--- | :--- |
| `season` | Categorical (2 groups) | `Dry` (Nov–Apr), `Wet` (May–Oct) | Cambodia's two meteorological seasons. | Dry vs. Wet t-test / Mann–Whitney U (L04), Two-way ANOVA (L05), Chi-square (L06), Regression (L07) |
| `day_type` | Categorical (2 groups) | `Weekday` (Mon–Fri), `Weekend` (Sat–Sun) | Distinguishes working days from weekends to test whether commuter traffic visibly changes daily PM2.5. | Phnom Penh Weekday vs. Weekend hypothesis test (L04) |
| `aqi_category` | Categorical (3 levels) | `Good` ($\le 50$), `Moderate` ($51\text{–}100$), `Unhealthy` ($> 100$) | Health-risk tier derived from daily mean `us_aqi` using US EPA breakpoints (`>100` covers Unhealthy for Sensitive Groups and above). | Frequency tables (L01), Stacked bar chart (L02), Chi-square test of independence (L06) |

### C. Air Quality Measurements (5 Numerical Columns)
*Note: Open-Meteo provides hourly air quality readings; `fetch_and_merge_data.py` averages all 24 hours of each day to create daily means.*

| Column | Type | Unit | Plain-English Meaning | Where Used |
| :--- | :--- | :--- | :--- | :--- |
| `pm2_5` | Numerical (Continuous) | **µg/m³** (micrograms per cubic meter of air) | **Primary target variable.** Fine particulate matter $\le 2.5\text{ }\mu\text{m}$ wide (~30× thinner than a human hair) from smoke, burning, and vehicle exhaust. Enters deep lungs & bloodstream. **WHO 24-hr safe guideline = `15 µg/m³`.** | Every section (L01–L08) |
| `pm10` | Numerical (Continuous) | **µg/m³** | Larger + fine particulate matter $\le 10\text{ }\mu\text{m}$ wide (~5–7× thinner than a human hair), including road/construction dust and pollen. Always $\ge$ `pm2_5` because it includes fine particles ($r = 0.95$). | Descriptive stats (L01), Correlation heatmap (L02) — *excluded from regression predictors to avoid circularity* |
| `us_aqi` | Numerical (Continuous) | Index (`0–500`) | Daily mean **US Air Quality Index**, translating pollutant concentrations into a health-risk score (`0–50 Good`, `51–100 Moderate`, `>100 Unhealthy`). | Descriptive stats (L01), Histograms & Heatmap (L02), defines `aqi_category` & `is_unhealthy` |
| `nitrogen_dioxide` | Numerical (Continuous) | **µg/m³** | $\text{NO}_2$ gas mainly produced by motor vehicles, diesel engines, and fuel combustion—a strong indicator of urban traffic emissions. | Descriptive stats (L01), Correlation heatmap (L02) |
| `ozone` | Numerical (Continuous) | **µg/m³** | Ground-level ozone ($\text{O}_3$), a secondary pollutant formed when sunlight reacts with vehicle/burning gases (higher in hot, sunny Dry weather). | Descriptive stats (L01), Correlation heatmap (L02) |

### D. Meteorological / Weather Predictors (4 Numerical Columns)
| Column | Type | Unit | Plain-English Meaning | Where Used |
| :--- | :--- | :--- | :--- | :--- |
| `temp_mean` | Numerical (Continuous) | **°C** | Daily average air temperature at 2 meters above ground. | EDA & Scatter/Heatmap (L02), Q–Q plot (L03), Correlation & Regression (L07) |
| `humidity_mean` | Numerical (Continuous) | **%** (`0–100`) | Daily average relative humidity (how saturated the air is with moisture). Higher in Wet season and coastal Sihanoukville. | EDA & Scatter/Heatmap (L02), Q–Q plot (L03), Correlation & Regression (L07) |
| `wind_speed_mean` | Numerical (Continuous) | **km/h** | Daily average wind speed at 10 meters above ground. Stronger winds blow pollution away (atmospheric dispersion). | EDA & Scatter/Heatmap (L02), Correlation & Regression (L07) |
| `precipitation_sum` | Numerical (Continuous) | **mm** | Total daily rainfall. Heavy rain washes particles out of the air ("wet deposition"). | EDA & Scatter/Heatmap (L02), Correlation & Regression (L07) |

### E. Derived Analytical Columns Added in Checkpoint 1 (3 Columns)
| Column | Type | Formula / Rule | Why We Created It | Where Used |
| :--- | :--- | :--- | :--- | :--- |
| `log_pm2_5` | Numerical (Continuous) | $\ln(\text{pm2\_5})$ | Raw `pm2_5` is strongly right-skewed (`skew = 1.74`). Taking the natural log makes it nearly Normal ($W = 0.988$, regression residuals $W = 0.9984$) and allows `% change` interpretation in regression. | Normality & Log-Normal model (L03), One-way & Two-way ANOVA (L05), Multiple Regression Model 2 (L07) |
| `exceeds_who_pm25` | Binary (`0` / `1`) | `1` if `pm2_5 > 15.0`, else `0` | Flags whether a day violated the WHO 24-hour health guideline (`15 µg/m³`). | Descriptive % above WHO (L01) |
| `is_unhealthy` | Binary (`0` / `1`) | `1` if `us_aqi > 100.0`, else `0` | Flags whether a day reached the "Unhealthy" US AQI tier (`> 100`). | Binomial & Poisson probability models (L03), Two-proportion Z-test (L04) |

---

## 3. Course Lessons Covered (Lectures 01–08) & How We Applied Each One

### Lecture 01: Descriptive Statistics
* **What the lesson teaches:** Summarizing *what is inside your collected sample* using measures of center (mean, median), spread (standard deviation, quartiles Q1/Q3, IQR, min/max), and categorical frequency tables/percentages—and clearly separating **descriptive** statements from **inferential** claims.
* **How we applied it (`checkpoint1_eda.ipynb`, Section 2):**
  * Calculated overall summary tables for all 9 numerical variables (`n = 3,288`) plus group breakdowns of `pm2_5` by `city`, by `season`, and by `city × season`.
  * Built frequency tables and row percentages of `aqi_category` by `city` and `season`.
  * Explicitly marked Sections 1–4 of Checkpoint 1 as **strictly descriptive** (describing 2023–2025 sample behavior) and Checkpoint 2 as **inferential** (testing hypotheses & generalizing).

### Lecture 02: Exploratory Data Analysis (EDA) & Data Cleaning
* **What the lesson teaches:** Auditing data quality (missing values, duplicates, types, impossible values), checking outliers systematically (IQR fences and Z-scores), and visualizing distributions and relationships before running formal tests.
* **How we applied it (`checkpoint1_eda.ipynb`, Sections 1, 3, 4):**
  * Audited all `3,288` rows: **0 missing values**, **0 duplicate `(date, city)` pairs**, **0 negative pollutant/rain/wind values**, and **0 invalid humidity readings**.
  * Detected **157 PM2.5 IQR outliers** (`> 36.26 µg/m³`, 4.8% of days). After inspecting them, we saw **88.5%** happened during Dry-season calm/dry days (peaking at `92.15 µg/m³` on `2025-03-23` in Phnom Penh). Because they are real haze events—not typos—we **retained** them and handled skewness via `log_pm2_5` and non-parametric checks.
  * Produced **6 EDA charts** (`figures/checkpoint1/01`–`06`): histograms + KDE, city & season box plots with the WHO `15 µg/m³` line, 100% stacked AQI bar charts, PM2.5 vs. weather scatter plots, Pearson & Spearman correlation heat maps, and the 12-month seasonal line profile.

### Lecture 03: Probability & Distributions
* **What the lesson teaches:** Checking whether continuous variables follow a Normal distribution (Q–Q plots + Shapiro–Wilk test) and using theoretical probability models (Binomial, Poisson, Normal / Log-Normal) to answer concrete risk questions.
* **How we applied it (`checkpoint1_eda.ipynb`, Section 5):**
  * **Normality checks:** Q–Q plots + Shapiro–Wilk showed raw `pm2_5` is strongly right-skewed ($W = 0.837, p < 0.001$), whereas `log_pm2_5` aligns closely with normality ($W = 0.988$ overall; $W = 0.995$ in Phnom Penh).
  * **Binomial model ($n = 30$ Dry-season days):** Estimated the probability of experiencing $\ge 5$ unhealthy air days (`us_aqi > 100`) in a 30-day Dry month for each city.
  * **Poisson model (18 Dry months in Phnom Penh):** Modeled monthly unhealthy-day counts ($\lambda = 5.78$) AND checked the variance-to-mean ratio (`64.89 / 5.78 = 11.23`), revealing **overdispersion** because haze episodes cluster in multi-day streaks during March–April rather than occurring independently.
  * **Log-Normal model (Phnom Penh Dry PM2.5):** Estimated $P(\text{PM}_{2.5} > 35.4\text{ }\mu\text{g/m}^3) = 16.0\%$ theoretically vs. `18.2%` actually observed—confirming a close distributional fit.

### Lecture 04: Hypothesis Testing
* **What the lesson teaches:** Formulating $H_0$ and $H_1$, choosing $\alpha = 0.05$, checking assumptions (normality & equal variance), computing test statistics, $p$-values, and 95% confidence intervals, and using **non-parametric alternatives** when normality fails.
* **How we applied it (`checkpoint2_inferential.ipynb`, Section 1 — answers RQ1):**
  * **Test 1A (Two-sample):** Dry vs. Wet season PM2.5 — Levene's test ($p < 0.001$) showed unequal variances, so we ran **Welch's $t$-test** (with 95% CI) paired with non-parametric **Mann–Whitney $U$** (with bootstrap 95% CI for median difference).
  * **Test 1B (One-sample):** Phnom Penh PM2.5 vs. WHO 24-hour guideline (`15 µg/m³`) — **One-sample $t$-test** + non-parametric **Wilcoxon signed-rank test**.
  * **Test 1C (Two-proportion $Z$-test):** Proportion of unhealthy days in Phnom Penh vs. Sihanoukville + **Fisher's exact test** confirmation.
  * **Test 1D (Commuter check):** Weekday vs. Weekend PM2.5 in Phnom Penh — **Welch's $t$-test** + **Mann–Whitney $U$**.

### Lecture 05: Analysis of Variance (ANOVA)
* **What the lesson teaches:** Comparing **3 or more group means** at once without inflating false-positive errors, verifying residual normality and equal variances (Levene's test), using robust/non-parametric backups when assumptions fail, and running **post-hoc tests** (Tukey's HSD) to see *which* pairs differ. Two-way ANOVA tests **interaction effects**.
* **How we applied it (`checkpoint2_inferential.ipynb`, Section 2 — answers RQ1):**
  * **One-Way ANOVA across the 3 cities:** Checked residual Shapiro–Wilk and Levene's test (both failed on raw `pm2_5`), so we ran **Classical ANOVA**, **Welch's ANOVA** (unequal variances), **ANOVA on `log_pm2_5`**, and non-parametric **Kruskal–Wallis $H$ test**.
  * **Post-hoc tests:** Ran **Tukey's HSD** (all pairwise differences + 95% CIs) and **Bonferroni-adjusted pairwise Mann–Whitney $U$** tests.
  * **Bonus Two-Way ANOVA (`log_pm2_5 ~ City × Season`):** Tested whether the pollution gap between cities changes across Dry vs. Wet seasons.

### Lecture 06: Chi-Square Test of Independence
* **What the lesson teaches:** Testing whether **two categorical variables** are statistically associated using a contingency table, checking that **expected cell counts are $\ge 5$**, reporting $\chi^2$, $df$, $p$-value, and an effect size (**Cramér's $V$**) because large samples make tiny effects significant.
* **How we applied it (`checkpoint2_inferential.ipynb`, Section 3 — answers RQ1):**
  * Ran **Test 3A (`city × aqi_category`)** and **Test 3B (`season × aqi_category`)**.
  * Verified minimum expected counts (`59.67` and `88.85` — far above 5).
  * Computed **Cramér's $V$** and mapped **standardized Pearson residuals** in a heatmap (`03_chisquare_residuals.png`) to pinpoint which exact cells drive dependence.

### Lecture 07: Correlation & Multiple Linear Regression
* **What the lesson teaches:** Measuring linear (Pearson $r$) and monotonic (Spearman $\rho$) relationships, building a multiple regression model to predict a continuous outcome from multiple predictors, and validating regression assumptions (**multicollinearity via VIF**, **residual normality**, **homoscedasticity**, and **independence**).
* **How we applied it (`checkpoint2_inferential.ipynb`, Section 4 — answers RQ2):**
  * Tested Pearson $r$ and Spearman $\rho$ (with $p$-values) for all 4 weather variables against `pm2_5`.
  * Built **Model 1 (weather-only on raw `pm2_5`)** and **Model 2 (preferred: weather + `city` + `season` predicting `log_pm2_5`)**—excluding co-measured pollutants (`pm10`, `us_aqi`) to prevent circular multicollinearity.
  * Checked **VIF** (all $\le 3.04$, no multicollinearity), **Shapiro–Wilk on residuals** ($W = 0.9984$ — virtually perfect normality!), **Breusch–Pagan** (heteroscedasticity found → fixed via **HC3 robust standard errors**), and **Durbin–Watson** (`0.463` → proved day-to-day autocorrelation, bridging naturally into Time Series!).

### Lecture 08: Time Series Analysis & Forecasting
* **What the lesson teaches:** Separating time-ordered data into **Trend + Seasonality + Residual** (decomposition), checking autocorrelation (**ACF**), evaluating forecasting models on a **holdout test set** using error metrics (**MAE, RMSE, MAPE**), and producing a short-term forecast with uncertainty bounds.
* **How we applied it (`checkpoint2_inferential.ipynb`, Section 5 — answers RQ3):**
  * Aggregated Phnom Penh daily `pm2_5` into **36 monthly means (`2023-01` to `2025-12`, period $s = 12$)**.
  * Performed **Classical Additive Seasonal Decomposition** (centered $2 \times 12$ moving average trend + 12-month seasonal wave + residuals) and plotted the **ACF**.
  * Split into **Train (`2023–2024`, 24 months)** and **Test (`2025`, 12 months)** to compare **4 models**: 3-Month Moving Average, Seasonal Naive, **Holt–Winters Additive Exponential Smoothing**, and **SARIMA(1,0,0)(0,1,0,12)**.
  * Refitted the winning model (**Holt–Winters**) on all 36 months to forecast **Jan–Jun 2026** with **95% prediction intervals**.

---

## 4. Key Findings After Completing the Full Analysis

### Finding 1 — Strong Spatial Inequality: Phnom Penh Bears the Highest Burden (Answers RQ1)
* **Phnom Penh** has the worst air quality: mean **19.04 µg/m³** (median **15.40 µg/m³**), exceeding the WHO 24-hour guideline (`15 µg/m³`) on **51.3%** of all days—statistically above the WHO limit ($t = 11.13, p < 0.001$; Wilcoxon $p < 0.001$).
* **Siem Reap** averages **13.29 µg/m³** (30.8% above WHO) and coastal **Sihanoukville** is cleanest at **11.87 µg/m³** (24.7% above WHO).
* **Every city pair differs significantly** (One-Way ANOVA $F = 172.11$, Welch $F = 144.37$, Kruskal–Wallis $H = 326.87$, all $p < 0.001$; Tukey HSD & Bonferroni Mann–Whitney $U$ all $p_{\text{adj}} < 0.02$).
* **Unhealthy air days (`us_aqi > 100`)** occur on **11.4%** of days in Phnom Penh—**7× higher** than Sihanoukville's **1.6%** ($Z = 9.26, p < 0.001$; Chi-square $\chi^2(4) = 318.06, p < 0.001$, Cramér's $V = 0.220$).

### Finding 2 — Cambodia's Monsoon Creates a Massive Dry vs. Wet Divide (Answers RQ1)
* **Dry-season PM2.5 (`18.89 µg/m³`) is nearly double Wet-season PM2.5 (`10.63 µg/m³`)** — a statistically huge gap of **+8.26 µg/m³** (95% CI `[7.63, 8.89]`, Welch $t = 25.68, p < 0.001$; Mann–Whitney $p < 0.001$).
* **Season × AQI** shows a **large association** ($\chi^2(2) = 492.47, p < 0.001$, Cramér's $V = 0.387$): "Good" air days jump from **19.8%** in the Dry season to **55.6%** in the Wet season.
* **Risk probability (Binomial):** In a 30-day Dry month, Phnom Penh has a **70.5%** chance of $\ge 5$ unhealthy days, versus **4.1%** in Siem Reap and **0.3%** in Sihanoukville.
* **Two-Way Interaction ($p = 1.15 \times 10^{-4}$):** Monsoon rains clean Siem Reap (`9.0 µg/m³`) and Sihanoukville (`8.1 µg/m³`) down to almost identical safe levels, while Phnom Penh still sits near the WHO limit (`14.8 µg/m³`) due to year-round urban emissions.
* **Weekday vs. Weekend Surprise:** Phnom Penh shows **no significant difference** between weekdays (`18.88`) and weekends (`19.43`, $p = 0.68$), indicating that regional haze and weather outweigh day-of-week commuter traffic cycles.

### Finding 3 — Weather, City & Season Explain Nearly Half of Daily PM2.5 Variation (Answers RQ2)
* Weather variables alone explain **25.3%** of raw PM2.5 variance (Model 1); adding city and season on the log scale (Model 2) lifts explanatory power to **Adjusted $R^2 = 0.469$** ($F = 415.60, p < 0.001$, residual Shapiro–Wilk $W = 0.9984$, all VIFs $\le 3.04$).
* **Key drivers (holding other factors constant, HC3-robust):**
  * **Wind speed:** **−6.9%** PM2.5 per +1 km/h (strongest meteorological cleansing factor).
  * **Humidity:** **−1.7%** PM2.5 per +1% relative humidity.
  * **Temperature:** **+6.8%** PM2.5 per +1 °C (hot, stagnant dry conditions worsen haze).
  * **Dry season:** **+46.8%** higher PM2.5 than Wet season.
  * **Phnom Penh vs. Sihanoukville:** **+39.0%** higher even *after* controlling for weather (proving true urban emissions).
* **Important statistical insights:**
  * Once coastal wind and humidity are controlled, **Siem Reap is −10.7% lower than Sihanoukville**—showing that coastal weather, not solely lower local emissions, makes Sihanoukville's unadjusted air cleaner.
  * Daily rainfall correlates negatively with PM2.5 ($r = -0.26, \rho = -0.35$), but its partial regression slope is slightly positive (`+0.7%`) once `humidity` ($\rho = 0.82$ with rain) and `season` already absorb the wet-season washout.

### Finding 4 — Predictable March–April Haze Peak & 2026 Forecast (Answers RQ3)
* **Decomposition:** Phnom Penh follows a crisp **12-month cycle** peaking at **+13.46 µg/m³** above trend in **March** and bottoming at **−7.76 µg/m³** below trend in **August**. The underlying trend rose from ~16 µg/m³ in 2024 to ~22.5 µg/m³ in 2025 due to an unusually severe **March–April 2025 haze surge (~47 µg/m³)**.
* **Forecast comparison (2025 holdout):** **Holt–Winters Additive Exponential Smoothing** outperformed every other model (**MAE = 5.98 µg/m³, RMSE = 9.09 µg/m³, MAPE = 20.4%**), beating Seasonal Naive (`RMSE = 11.74`), SARIMA (`RMSE = 13.61`), and the non-seasonal 3-month moving average (`RMSE = 15.83`).
* **Jan–Jun 2026 Forecast (Phnom Penh Monthly Mean PM2.5):**
  * **Jan 2026:** `22.5 µg/m³` (95% PI `[13.2, 31.7]`)
  * **Feb 2026:** `29.6 µg/m³` (95% PI `[20.4, 38.9]`)
  * **Mar 2026:** `32.6 µg/m³` (95% PI `[23.3, 41.8]`)
  * **Apr 2026 (Peak):** `33.3 µg/m³` (95% PI `[24.0, 42.5]`) — **over 2× the WHO guideline**
  * **May 2026:** `23.8 µg/m³` (95% PI `[14.5, 33.0]`)
  * **Jun 2026:** `14.7 µg/m³` (95% PI `[5.5, 24.0]`) — drops back below WHO guideline as monsoon returns

---

## 5. Limitations & Practical Recommendations (Great for Closing Slide & Q&A)

### Honest Limitations
1. **Modeled vs. street-level data:** Open-Meteo combines CAMS atmospheric modeling and ERA5 reanalysis rather than physical street-level monitors, so hyper-local traffic hotspots may be smoothed out.
2. **Short 3-year window (36 months):** Captures annual seasonality well, but cannot definitively separate multi-year climate swings (like El Niño) from long-term pollution trends.
3. **Missing direct emission variables:** We modeled weather and location, not daily agricultural burning counts, transboundary wildfire smoke, or vehicle counts.

### Actionable Recommendations
1. **Targeted Dry-Season Health Advisories (Feb–Apr):** Issue early public health warnings (masks, outdoor exercise limits for schools/elderly) in Phnom Penh during peak haze months when PM2.5 exceeds 30 µg/m³.
2. **Dual-Track Pollution Policy:** Regional Dry-season biomass-burning controls benefit all three cities, while **Phnom Penh** additionally needs year-round urban emission policies (vehicle standards, construction dust control) since its baseline stays elevated even in the Wet season.
3. **Expand Ground-Sensor Networks:** Pair public street-level PM2.5 monitors across Cambodian provinces with meteorological forecasts to build real-time early-warning systems.
