# 🦠 COVID-19 Data Analysis — Bloody Red Edition

> The most haunting pandemic dashboard ever built — animated virus particles, ECG heartbeat, red fog & pulsing alert cards

**Built by:** Ankit Jinkwan  
**Portfolio:** [ankitjhinkwan.github.io/portfolio](https://ankitjhinkwan.github.io/portfolio/)  
**LinkedIn:** [linkedin.com/in/ankit-jinkwan-a16882288](https://www.linkedin.com/in/ankit-jinkwan-a16882288/)

---

## 🔥 Visual Effects

- 🦠 **Virus particle background** — 35 animated COVID virus particles floating across the screen with spikes
- 💓 **ECG heartbeat line** — animated electrocardiogram line under the title
- 🌫️ **Red fog/mist** — breathing red fog layers at top and bottom
- 💓 **Pulsing alert cards** — all KPI cards pulse with red glow continuously

---

## 📊 Dashboard Sections

| Section | Charts |
|---------|--------|
| **Global Spread** | Area trend, Top 10 countries bar |
| **Continental Damage** | Continent donut, Vax vs CFR scatter, CFR bar |
| **Temporal Pattern** | Country × Year heatmap, Year-over-Year bars |
| **Impact Severity** | Cases per million, Vaccination timeline |
| **Live Data Terminal** | Searchable table |

---

## 📂 Project Structure

```
covid19-data-analysis/
├── notebooks/
│   └── covid19_analysis.ipynb
├── data/
│   ├── generate_data.py
│   └── covid_data.csv
├── app/
│   └── app.py
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

```bash
git clone https://github.com/ankitjhinkwan/covid19-data-analysis
cd covid19-data-analysis
pip install -r requirements.txt
cd data
python generate_data.py
cd ..
streamlit run app/app.py
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core |
| Pandas / NumPy | Data analysis |
| Plotly | Interactive charts |
| Streamlit | Web app |
| Canvas API + CSS | Virus particles, fog, ECG, pulse |

---

## 🔑 Key Findings

- **USA** had the highest total case count globally
- **CFR** dropped significantly after 2021 vaccination rollout
- **Vaccination rate** strongly inversely correlated with CFR
- **Europe** dominated early waves (2020–2021)
- **2022** saw most recoveries due to Omicron being less fatal

---
*🦠 Stay Safe — Built by Ankit Jinkwan*
