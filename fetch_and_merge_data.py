"""
Fetch and merge daily Air Quality (CAMS) and Historical Weather (ERA5) data
for three major Cambodian cities (2023-01-01 to 2025-12-31) from Open-Meteo.

Sources:
  - Air Quality API: https://open-meteo.com/en/docs/air-quality-api
  - Historical Weather API: https://open-meteo.com/en/docs/historical-weather-api

Usage:
  python fetch_and_merge_data.py                  # Download raw files and merge
  python fetch_and_merge_data.py --download-only  # Download raw JSON files only
  python fetch_and_merge_data.py --merge-only     # Merge existing raw JSON files only
"""

import argparse
import csv
import json
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean

START_DATE = "2023-01-01"
END_DATE = "2025-12-31"
TIMEZONE = "Asia/Phnom_Penh"

CITIES = [
    {"name": "Phnom Penh", "slug": "phnom_penh", "lat": 11.5564, "lon": 104.9282},
    {"name": "Siem Reap", "slug": "siem_reap", "lat": 13.3671, "lon": 103.8448},
    {"name": "Sihanoukville", "slug": "sihanoukville", "lat": 10.6093, "lon": 103.5296},
]

AQ_VARS = ["pm2_5", "pm10", "us_aqi", "nitrogen_dioxide", "ozone"]
WEATHER_VARS = [
    "temperature_2m_mean",
    "relative_humidity_2m_mean",
    "wind_speed_10m_mean",
    "precipitation_sum",
]

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"
OUT_CSV = BASE_DIR / "cambodia_air_quality_weather_2023_2025.csv"


def fetch_json(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "Cambodia-Stats-Project/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    # Validate JSON before writing
    json.loads(data.decode("utf-8"))
    dest.write_bytes(data)


def download_all() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for city in CITIES:
        aq_params = urllib.parse.urlencode(
            {
                "latitude": city["lat"],
                "longitude": city["lon"],
                "hourly": ",".join(AQ_VARS),
                "start_date": START_DATE,
                "end_date": END_DATE,
                "timezone": TIMEZONE,
            }
        )
        aq_url = f"https://air-quality-api.open-meteo.com/v1/air-quality?{aq_params}"
        aq_file = RAW_DIR / f"aq_{city['slug']}.json"
        print(f"Downloading Air Quality for {city['name']}...")
        fetch_json(aq_url, aq_file)

        wx_params = urllib.parse.urlencode(
            {
                "latitude": city["lat"],
                "longitude": city["lon"],
                "daily": ",".join(WEATHER_VARS),
                "start_date": START_DATE,
                "end_date": END_DATE,
                "timezone": TIMEZONE,
            }
        )
        wx_url = f"https://archive-api.open-meteo.com/v1/archive?{wx_params}"
        wx_file = RAW_DIR / f"weather_{city['slug']}.json"
        print(f"Downloading Historical Weather for {city['name']}...")
        fetch_json(wx_url, wx_file)

    print(f"Saved raw files to: {RAW_DIR}")


def classify_season(month: int) -> str:
    # Cambodia meteorological seasons: Dry (Nov-Apr), Wet (May-Oct)
    return "Wet" if 5 <= month <= 10 else "Dry"


def classify_aqi(us_aqi_val: float | None) -> str:
    if us_aqi_val is None:
        return ""
    if us_aqi_val <= 50:
        return "Good"
    if us_aqi_val <= 100:
        return "Moderate"
    return "Unhealthy"


def merge_all() -> None:
    fieldnames = [
        "date",
        "city",
        "year",
        "month",
        "season",
        "day_type",
        "aqi_category",
        "pm2_5",
        "pm10",
        "us_aqi",
        "nitrogen_dioxide",
        "ozone",
        "temp_mean",
        "humidity_mean",
        "wind_speed_mean",
        "precipitation_sum",
    ]

    rows = []
    for city in CITIES:
        aq_path = RAW_DIR / f"aq_{city['slug']}.json"
        wx_path = RAW_DIR / f"weather_{city['slug']}.json"

        aq_data = json.loads(aq_path.read_text(encoding="utf-8"))["hourly"]
        wx_data = json.loads(wx_path.read_text(encoding="utf-8"))["daily"]

        # Aggregate hourly air quality readings into daily means
        daily_aq: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
        for idx, ts in enumerate(aq_data["time"]):
            date_str = ts[:10]
            for var in AQ_VARS:
                val = aq_data[var][idx]
                if val is not None:
                    daily_aq[date_str][var].append(float(val))

        # Index daily weather by date
        wx_by_date: dict[str, dict[str, float | None]] = {}
        for idx, date_str in enumerate(wx_data["time"]):
            wx_by_date[date_str] = {var: wx_data[var][idx] for var in WEATHER_VARS}

        all_dates = sorted(set(daily_aq.keys()) & set(wx_by_date.keys()))
        for date_str in all_dates:
            dt = datetime.strptime(date_str, "%Y-%m-%d")
            aq_means = {
                var: (round(mean(daily_aq[date_str][var]), 2) if daily_aq[date_str][var] else None)
                for var in AQ_VARS
            }
            wx = wx_by_date[date_str]

            row = {
                "date": date_str,
                "city": city["name"],
                "year": dt.year,
                "month": dt.month,
                "season": classify_season(dt.month),
                "day_type": "Weekend" if dt.weekday() >= 5 else "Weekday",
                "aqi_category": classify_aqi(aq_means["us_aqi"]),
                "pm2_5": aq_means["pm2_5"],
                "pm10": aq_means["pm10"],
                "us_aqi": aq_means["us_aqi"],
                "nitrogen_dioxide": aq_means["nitrogen_dioxide"],
                "ozone": aq_means["ozone"],
                "temp_mean": wx["temperature_2m_mean"],
                "humidity_mean": wx["relative_humidity_2m_mean"],
                "wind_speed_mean": wx["wind_speed_10m_mean"],
                "precipitation_sum": wx["precipitation_sum"],
            }
            rows.append(row)

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows x {len(fieldnames)} columns to: {OUT_CSV}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch and merge Cambodia air quality & weather data.")
    parser.add_argument("--download-only", action="store_true", help="Only download raw JSON files.")
    parser.add_argument("--merge-only", action="store_true", help="Only merge already-downloaded raw files.")
    args = parser.parse_args()

    if args.download_only and args.merge_only:
        sys.exit("Cannot combine --download-only and --merge-only.")

    if not args.merge_only:
        download_all()
    if not args.download_only:
        merge_all()


if __name__ == "__main__":
    main()
