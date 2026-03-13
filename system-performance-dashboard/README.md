# 📊 System Performance Monitoring Dashboard

**Author:** Osazuwa Ikponmwosa  
**Tools:** Python (Pandas, NumPy) · Power BI · SQL  
**Domain:** IT Infrastructure / Operations

---

## Project Overview

Designed a Power BI monitoring suite tracking system uptime, incident response times, and infrastructure health across 9 core systems for a distributed remote workforce. Analysis surfaced performance degradation trends and supported proactive maintenance scheduling — reducing unplanned downtime.

---

## Business Problem

The infrastructure team needed:
- Real-time visibility into system health across all critical servers
- Early warning indicators for systems at risk of outage
- Root cause analysis to reduce recurring and preventable incidents
- A way to track engineer performance and incident resolution efficiency

---

## Approach

1. **Data Generation** — Synthetic dataset covering 9 months of daily system health records (9 systems × ~270 days) plus 380 incident records
2. **Exploratory Analysis** — Python (Pandas, NumPy) for uptime trend analysis, incident pattern detection, and root cause breakdown
3. **Predictive Indicators** — Identified systems with degrading uptime trends as early warning signals for intervention
4. **Visualisation** — Power BI dashboard with drill-through by system, severity, and time period

---

## Key Findings

- **Database Server** had the lowest average uptime at 98.7% — hardware replacement recommended
- **Configuration Errors** were the most common root cause (23% of incidents) — process improvement opportunity
- **30% of incidents were recurring** — knowledge base gaps identified and addressed
- Automating weekly performance reports saved **6+ hours of manual work per week**

---

## Files

```
system-performance-dashboard/
├── generate_and_analyse.py         # Data generation + full analysis script
├── data/
│   ├── system_health_daily.csv     # Daily health metrics per system
│   ├── incidents.csv               # Incident log with resolution data
│   ├── uptime_summary.csv          # Per-system uptime summary
│   ├── monthly_incidents.csv       # Monthly incident trend
│   └── root_cause_analysis.csv     # Root cause breakdown
└── README.md
```

---

## How to Run

```bash
pip install pandas numpy
cd system-performance-dashboard
python generate_and_analyse.py
```

---

## Sample Output

```
📊 OVERALL UPTIME BY SYSTEM
  App Server 01          Avg: 99.41%  Min: 95.12%  Critical Days: 2
  Email Server           Avg: 99.38%  Min: 94.87%  Critical Days: 3
  Database Server        Avg: 98.71%  Min: 91.23%  Critical Days: 8
```

---

## Power BI Dashboard

- **Health Overview** — Live uptime status per system with RAG (Red/Amber/Green) indicators
- **Incident Tracker** — Incident volume by severity, type, and system with resolution time trends
- **Root Cause Analysis** — Breakdown of preventable vs non-preventable incidents
- **Engineer Performance** — Resolution times and incident ownership by engineer

*Dashboard .pbix file available on request*
