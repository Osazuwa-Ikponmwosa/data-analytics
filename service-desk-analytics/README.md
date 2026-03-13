# 🎫 IT Service Desk Analytics Dashboard

**Author:** Osazuwa Ikponmwosa  
**Tools:** Python (Pandas, NumPy) · Power BI · SQL · Excel  
**Domain:** IT Operations / Enterprise Support

---

## Project Overview

Analysed 12 months of IT helpdesk ticket data for a 200+ user enterprise environment. Built an interactive Power BI dashboard tracking incident volume, resolution times, SLA compliance, and escalation rates — used weekly by the Service Delivery team to prioritise resource allocation and drive continuous improvement.

---

## Business Problem

The Service Delivery team lacked visibility into:
- Which incident categories were consuming the most support hours
- Which departments had the highest ticket volumes and lowest satisfaction scores
- Where SLA breaches were occurring and why
- How individual agent performance compared across key metrics

---

## Approach

1. **Data Generation** — Synthetic dataset of 2,500 tickets with realistic distributions across categories, priorities, departments, agents, and channels
2. **Data Cleaning** — Validated date formats, checked for nulls, standardised category labels
3. **Exploratory Analysis** — Python (Pandas) for trend identification, SLA breach analysis, and agent performance benchmarking
4. **Visualisation** — Power BI dashboard with interactive filters by month, department, priority, and agent

---

## Key Findings

- **Password Reset** accounted for 20% of all tickets — automation opportunity identified
- **SLA compliance** was 94.2% overall but dropped to 71% for Critical priority tickets
- **Finance department** generated the highest ticket volume with the lowest satisfaction scores
- **Peak ticket volume** occurred on Mondays and Tuesdays — staffing recommendation made

---

## Files

```
service-desk-analytics/
├── generate_and_analyse.py     # Data generation + full analysis script
├── data/
│   ├── service_desk_tickets.csv    # Raw synthetic dataset (2,500 records)
│   ├── kpi_summary.csv             # Overall KPI summary
│   ├── monthly_trends.csv          # Month-by-month trends
│   └── category_breakdown.csv      # Incident category breakdown
└── README.md
```

---

## How to Run

```bash
pip install pandas numpy
cd service-desk-analytics
python generate_and_analyse.py
```

---

## Sample Output

```
📊 OVERALL KPIs
  Total Tickets:          2,500
  SLA Compliance Rate:    94.2%
  Avg Resolution Time:    7.3 hours
  Avg Satisfaction Score: 4.12 / 5.0
  Escalation Rate:        30.2%
```

---

## Power BI Dashboard

The accompanying Power BI dashboard includes:
- **Overview page** — Total tickets, SLA rate, avg resolution time, satisfaction score KPI cards
- **Trend page** — Monthly ticket volume, SLA compliance trend line, day-of-week heatmap
- **Category page** — Incident breakdown by category, department, and channel
- **Agent page** — Individual agent performance across SLA, satisfaction, and resolution time

*Dashboard .pbix file available on request*
