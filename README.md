# Spatial, Seasonal, and Meteorological Drivers of Air Quality (PM2.5) Across Major Cambodian Cities (2023–2025)

A reproducible statistical data analysis project examining daily air quality (**PM2.5**, PM10, US AQI, NO₂, Ozone) and meteorological conditions (temperature, relative humidity, wind speed, rainfall) across **Phnom Penh**, **Siem Reap**, and **Sihanoukville** over three full years (**2023–2025**, $n = 3,288$ daily observations).

---

## Research Questions
1. **RQ1 (Spatial & Seasonal Differences):** Do daily PM2.5 levels and US AQI risk categories differ significantly across Phnom Penh, Siem Reap, and Sihanoukville, and between Cambodia's Dry (Nov–Apr) and Wet (May–Oct) seasons?
2. **RQ2 (Meteorological Drivers):** How strongly do temperature, humidity, wind speed, and rainfall predict daily PM2.5 concentrations?
3. **RQ3 (Trends & Forecasting):** What trend and annual seasonal cycle exist in Phnom Penh's PM2.5 levels, and what is the 6-month forecast for January–June 2026?

---

## Repository Structure

| File / Folder | Description |
| :--- | :--- |
| `fetch_and_merge_data.py` | Zero-dependency Python script to download raw Air Quality (CAMS) & Historical Weather (ERA5) JSONs from Open-Meteo and merge them into daily records. |
| `raw/` | Archived raw JSON responses from Open-Meteo for Phnom Penh, Siem Reap, and Sihanoukville (2023–2025). |
| `cambodia_air_quality_weather_2023_2025.csv` | Merged raw daily dataset (`3,288 rows × 16 columns`). |
| `cambodia_air_quality_cleaned.csv` | Audited & cleaned analysis dataset (`3,288 rows × 19 columns`, 0 missing values, 0 duplicates). |
| `checkpoint1_eda.ipynb` | **Lectures 01–03:** Data cleaning & audit, descriptive statistics, outlier detection, 6 EDA charts, Q–Q & Shapiro–Wilk normality checks, and Binomial / Poisson / Log-Normal probability modeling. |
| `checkpoint2_inferential.ipynb` | **Lectures 04–08:** Hypothesis testing (Welch $t$, Mann–Whitney $U$, one-sample $t$/Wilcoxon vs. WHO 15 µg/m³, two-proportion $Z$), One-Way & Two-Way ANOVA + Tukey HSD & Kruskal–Wallis, Chi-square + Cramér's $V$, Multiple Linear Regression (HC3 robust SEs, VIF, diagnostics), and Time Series decomposition & forecasting (Holt–Winters vs. SARIMA / baselines). |
| `figures/` | Exported high-resolution (220 DPI) PNG charts from Checkpoints 1 & 2. |
| `outputs/` | Exported CSV summary tables for every test and model. |
| `PROJECT_STUDY_GUIDE.md` | Plain-English data dictionary (all 19 columns), lecture-to-method mapping, and key findings. |
| `PRESENTATION_AND_QA_GUIDE.md` | 10-minute slide-by-slide presentation plan and 15 Q&A prep questions with answers. |

---

## Data Sources
* **Open-Meteo Air Quality API (Copernicus CAMS):** https://open-meteo.com/en/docs/air-quality-api
* **Open-Meteo Historical Weather API (ERA5 Reanalysis):** https://open-meteo.com/en/docs/historical-weather-api
* **Health Benchmark:** WHO 2021 Air Quality Guidelines (24-hour PM2.5 guideline = 15 µg/m³) & US EPA AQI thresholds.

---

## Reproducibility
Both notebooks rely only on standard scientific Python packages (`numpy`, `pandas`, `scipy`, `matplotlib`, `seaborn`) and run cleanly from top to bottom:

```bash
# 1. (Optional) Re-download and merge raw data from Open-Meteo
python fetch_and_merge_data.py

# 2. Open and run notebooks in order
jupyter notebook checkpoint1_eda.ipynb
jupyter notebook checkpoint2_inferential.ipynb
```
