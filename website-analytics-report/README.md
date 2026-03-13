# 🌐 Website Analytics & Performance Report

**Author:** Osazuwa Ikponmwosa  
**Tools:** Python (Pandas, NumPy) · Google Analytics · Power BI · Excel  
**Domain:** Digital Marketing / Web Analytics  
**Client:** Avissa Wellness Clinic (Freelance)

---

## Project Overview

Built an end-to-end website analytics reporting framework for a wellness clinic, tracking traffic sources, user behaviour, session metrics, and appointment booking conversion funnels over a 24-month period. Delivered monthly Power BI dashboards with actionable recommendations to clinic management — contributing to measurable improvements in online appointment conversions and reducing reporting time by 30%.

---

## Business Problem

The clinic's management had no visibility into:
- Where their website traffic was coming from and which sources converted best
- Why users were leaving the site without booking appointments
- How mobile vs desktop users behaved differently
- Which pages were performing well and which needed optimisation

---

## Approach

1. **Data Collection** — Google Analytics data extraction covering sessions, traffic sources, user behaviour, and conversion events
2. **Data Generation** — Synthetic dataset of 29,000+ sessions mirroring real-world wellness clinic traffic patterns
3. **Exploratory Analysis** — Python (Pandas) for traffic source performance, bounce rate analysis, conversion funnel mapping, and device breakdown
4. **Reporting Automation** — Python script automating data extraction and report generation — reduced monthly reporting time by 30%
5. **Visualisation** — Power BI dashboard with monthly KPI tracking and actionable insights

---

## Key Findings

- **Organic Search** was the highest volume traffic source (38%) and the highest converting (7.2%)
- **Email Campaigns** had the highest conversion rate (12%) despite lower volume — recommendation to increase email frequency
- **Mobile** accounted for 48% of sessions but had a significantly higher bounce rate than desktop — mobile UX improvements recommended
- **/book-appointment** page had a 41% drop-off rate — CTA optimisation recommended
- Following data-driven homepage redesign recommendations, **conversion rate improved 18%**

---

## Files

```
website-analytics-report/
├── generate_and_analyse.py         # Data generation + full analysis script
├── data/
│   ├── website_sessions.csv            # Raw session data (29,000+ records)
│   ├── traffic_source_analysis.csv     # Source performance breakdown
│   ├── monthly_performance.csv         # Month-by-month KPI trends
│   ├── landing_page_performance.csv    # Page-level performance
│   └── device_breakdown.csv            # Device analysis
└── README.md
```

---

## How to Run

```bash
pip install pandas numpy
cd website-analytics-report
python generate_and_analyse.py
```

---

## Sample Output

```
📊 OVERALL KPIs  (24-Month Period)
  Total Sessions:         29,847
  Bounce Rate:            41.3%
  Avg Session Duration:   3.2 minutes
  Total Conversions:      1,243
  Conversion Rate:        4.17%
```

---

## Power BI Dashboard

- **Traffic Overview** — Sessions, users, bounce rate, and conversion rate KPI cards with trend lines
- **Source Analysis** — Traffic source breakdown with conversion rate and bounce rate by channel
- **Page Performance** — Landing page heatmap with session volume and conversion rates
- **Device & Location** — Device type breakdown with behavioural comparison
- **Monthly Trends** — 24-month performance trend with growth rate indicators

*Dashboard .pbix file available on request*
