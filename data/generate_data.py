"""
Generate a realistic COVID-19 global dataset.
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

COUNTRIES = {
    "USA":          {"population": 331000000, "base_cases": 95000000,  "continent": "North America"},
    "India":        {"population": 1380000000,"base_cases": 44000000,  "continent": "Asia"},
    "Brazil":       {"population": 213000000, "base_cases": 37000000,  "continent": "South America"},
    "France":       {"population": 67000000,  "base_cases": 38000000,  "continent": "Europe"},
    "Germany":      {"population": 83000000,  "base_cases": 36000000,  "continent": "Europe"},
    "UK":           {"population": 67000000,  "base_cases": 24000000,  "continent": "Europe"},
    "Russia":       {"population": 144000000, "base_cases": 22000000,  "continent": "Europe"},
    "South Korea":  {"population": 52000000,  "base_cases": 30000000,  "continent": "Asia"},
    "Italy":        {"population": 60000000,  "base_cases": 25000000,  "continent": "Europe"},
    "Japan":        {"population": 126000000, "base_cases": 33000000,  "continent": "Asia"},
    "Australia":    {"population": 25000000,  "base_cases": 11000000,  "continent": "Oceania"},
    "Canada":       {"population": 38000000,  "base_cases": 4500000,   "continent": "North America"},
    "Mexico":       {"population": 128000000, "base_cases": 7200000,   "continent": "North America"},
    "Spain":        {"population": 47000000,  "base_cases": 13500000,  "continent": "Europe"},
    "Argentina":    {"population": 45000000,  "base_cases": 9700000,   "continent": "South America"},
    "South Africa": {"population": 60000000,  "base_cases": 4000000,   "continent": "Africa"},
    "Nigeria":      {"population": 211000000, "base_cases": 266000,    "continent": "Africa"},
    "Indonesia":    {"population": 273000000, "base_cases": 6700000,   "continent": "Asia"},
    "Turkey":       {"population": 84000000,  "base_cases": 17000000,  "continent": "Europe"},
    "Netherlands":  {"population": 17000000,  "base_cases": 8500000,   "continent": "Europe"},
}

START = datetime(2020, 1, 1)
END   = datetime(2023, 12, 31)
records = []

for country, info in COUNTRIES.items():
    pop   = info["population"]
    total = info["base_cases"]
    cont  = info["continent"]

    # Simulate monthly progression
    months = pd.date_range(START, END, freq='MS')
    cumulative = 0
    for i, month in enumerate(months):
        # Wave patterns
        wave = 1 + 0.5 * np.sin(i * np.pi / 6)
        new_cases  = int((total / len(months)) * wave * np.random.uniform(0.6, 1.4))
        cumulative += new_cases
        cumulative  = min(cumulative, total)

        cfr        = np.random.uniform(0.008, 0.025)
        new_deaths = int(new_cases * cfr * np.random.uniform(0.8, 1.2))
        new_recov  = int(new_cases * np.random.uniform(0.92, 0.97))
        active     = max(0, new_cases - new_deaths - new_recov)

        vax_rate   = min(0.95, max(0, (i - 12) / 30 * np.random.uniform(0.8, 1.2)))
        hosp_rate  = np.random.uniform(0.02, 0.08)

        records.append({
            "Country":        country,
            "Continent":      cont,
            "Date":           month.strftime("%Y-%m-%d"),
            "Month":          month.strftime("%b %Y"),
            "Year":           month.year,
            "Population":     pop,
            "NewCases":       max(0, new_cases),
            "TotalCases":     cumulative,
            "NewDeaths":      max(0, new_deaths),
            "NewRecoveries":  max(0, new_recov),
            "ActiveCases":    active,
            "VaccinationRate":round(vax_rate * 100, 1),
            "HospitalizationRate": round(hosp_rate * 100, 2),
            "CasesPerMillion":round(cumulative / pop * 1e6, 1),
            "DeathsPerMillion":round(new_deaths / pop * 1e6, 2),
            "CFR":            round(cfr * 100, 3),
        })

df = pd.DataFrame(records)
df.to_csv("covid_data.csv", index=False)
print(f"✅ Dataset saved: {len(df)} records")
print(f"   Countries: {df['Country'].nunique()}")
print(f"   Date Range: {df['Date'].min()} to {df['Date'].max()}")
print(f"   Total Cases (Global): {df.groupby('Country')['NewCases'].sum().sum():,.0f}")
