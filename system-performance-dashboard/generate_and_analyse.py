"""
System Performance Monitoring Dashboard — Synthetic Data Generator & Analysis
Author: Osazuwa Ikponmwosa
Description: Generates realistic infrastructure performance data and performs
             uptime analysis, incident response tracking, and health reporting.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(99)
random.seed(99)

# ── Configuration ─────────────────────────────────────────────────────────────
START_DATE = datetime(2023, 9, 1)
END_DATE   = datetime(2024, 5, 31)
SYSTEMS    = [
    "App Server 01", "App Server 02", "Database Server",
    "File Server", "Email Server", "VPN Gateway",
    "Backup Server", "Web Server", "Auth Server"
]

INCIDENT_TYPES = [
    "Service Outage", "High CPU Usage", "Memory Leak",
    "Disk Space Warning", "Network Latency", "Authentication Failure",
    "Backup Failure", "SSL Certificate Warning", "Database Timeout"
]

SEVERITY   = ["Low", "Medium", "High", "Critical"]
SEV_W      = [0.40, 0.35, 0.18, 0.07]

ENGINEERS  = ["Osazuwa I.", "Sarah M.", "James K.", "Patrick R.", "Amara B."]

# ── Generate daily system health records ─────────────────────────────────────
health_records = []
current = START_DATE
while current <= END_DATE:
    for system in SYSTEMS:
        # Simulate realistic uptime (99%+ most days, occasional degradation)
        base_uptime = np.random.beta(50, 0.5) * 100
        uptime = min(100.0, round(base_uptime, 2))

        health_records.append({
            "date":             current.strftime("%Y-%m-%d"),
            "month":            current.strftime("%B"),
            "month_num":        current.month,
            "week":             current.isocalendar()[1],
            "system":           system,
            "uptime_pct":       uptime,
            "avg_cpu_pct":      round(random.uniform(15, 85), 1),
            "avg_memory_pct":   round(random.uniform(20, 90), 1),
            "avg_disk_pct":     round(random.uniform(30, 95), 1),
            "avg_response_ms":  round(random.uniform(50, 800), 0),
            "status":           "Healthy" if uptime >= 99.5 else
                               "Degraded" if uptime >= 95 else "Critical"
        })
    current += timedelta(days=1)

health_df = pd.DataFrame(health_records)

# ── Generate incident records ─────────────────────────────────────────────────
n_incidents = 380
incidents   = []
for i in range(1, n_incidents + 1):
    inc_date     = START_DATE + timedelta(
        days=random.randint(0, (END_DATE - START_DATE).days))
    severity     = random.choices(SEVERITY, weights=SEV_W)[0]
    res_hrs      = {
        "Low": random.uniform(1, 8),
        "Medium": random.uniform(2, 12),
        "High": random.uniform(1, 6),
        "Critical": random.uniform(0.5, 3)
    }[severity]
    detected_dt  = datetime.combine(inc_date, datetime.min.time()) + \
                   timedelta(hours=random.uniform(0, 23))
    resolved_dt  = detected_dt + timedelta(hours=res_hrs)

    incidents.append({
        "incident_id":        f"INC-{i:04d}",
        "detected_date":      inc_date.strftime("%Y-%m-%d"),
        "month":              inc_date.strftime("%B"),
        "month_num":          inc_date.month,
        "system":             random.choice(SYSTEMS),
        "incident_type":      random.choice(INCIDENT_TYPES),
        "severity":           severity,
        "detected_time":      detected_dt.strftime("%H:%M"),
        "resolved_time":      resolved_dt.strftime("%H:%M"),
        "resolution_hours":   round(res_hrs, 2),
        "assigned_engineer":  random.choice(ENGINEERS),
        "root_cause":         random.choice([
            "Hardware Failure", "Software Bug", "Configuration Error",
            "Capacity Limit", "External Dependency", "Human Error"
        ]),
        "preventable":        random.choice([True, True, False]),
        "recurrence":         random.choice([True, False, False, False])
    })

inc_df = pd.DataFrame(incidents)

# ── Save datasets ─────────────────────────────────────────────────────────────
os.makedirs("data", exist_ok=True)
health_df.to_csv("data/system_health_daily.csv", index=False)
inc_df.to_csv("data/incidents.csv", index=False)
print(f"✅ Generated {len(health_df)} health records → data/system_health_daily.csv")
print(f"✅ Generated {len(inc_df)} incidents → data/incidents.csv")

# ══════════════════════════════════════════════════════════════════════════════
# ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("  SYSTEM PERFORMANCE — ANALYTICS REPORT")
print("="*60)

# ── 1. Overall uptime summary ─────────────────────────────────────────────────
print("\n📊 OVERALL UPTIME BY SYSTEM")
uptime_summary = health_df.groupby("system")["uptime_pct"].agg(
    avg_uptime="mean",
    min_uptime="min",
    days_critical=lambda x: (x < 95).sum()
).sort_values("avg_uptime", ascending=False)
for sys, row in uptime_summary.iterrows():
    print(f"  {sys:<22} Avg: {row['avg_uptime']:.2f}%  "
          f"Min: {row['min_uptime']:.2f}%  "
          f"Critical Days: {int(row['days_critical'])}")

# ── 2. Incident summary ───────────────────────────────────────────────────────
print(f"\n🚨 INCIDENT SUMMARY")
print(f"  Total Incidents:        {len(inc_df):,}")
print(f"  Avg Resolution Time:    {inc_df['resolution_hours'].mean():.1f} hours")
print(f"  Preventable Incidents:  {inc_df['preventable'].sum()} "
      f"({inc_df['preventable'].mean()*100:.0f}%)")
print(f"  Recurring Incidents:    {inc_df['recurrence'].sum()} "
      f"({inc_df['recurrence'].mean()*100:.0f}%)")

# ── 3. Incidents by severity ──────────────────────────────────────────────────
print(f"\n⚠️  INCIDENTS BY SEVERITY")
sev_summary = inc_df.groupby("severity").agg(
    count=("incident_id", "count"),
    avg_res=("resolution_hours", "mean")
).reindex(["Critical", "High", "Medium", "Low"])
for sev, row in sev_summary.iterrows():
    print(f"  {sev:<12} {int(row['count']):>4} incidents | "
          f"Avg Resolution: {row['avg_res']:.1f}h")

# ── 4. Top incident types ─────────────────────────────────────────────────────
print(f"\n🔍 TOP 5 INCIDENT TYPES")
top_types = inc_df["incident_type"].value_counts().head(5)
for itype, count in top_types.items():
    print(f"  {itype:<30} {count:>4} incidents")

# ── 5. Monthly trend ──────────────────────────────────────────────────────────
print(f"\n📅 MONTHLY INCIDENT TREND")
monthly_inc = inc_df.groupby("month_num").agg(
    incidents=("incident_id", "count"),
    avg_res=("resolution_hours", "mean")
).reset_index()
months_map = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
              7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
for _, row in monthly_inc.iterrows():
    print(f"  {months_map[int(row['month_num'])]}: "
          f"{int(row['incidents']):>3} incidents | "
          f"Avg Res: {row['avg_res']:.1f}h")

# ── 6. Root cause analysis ────────────────────────────────────────────────────
print(f"\n🔧 ROOT CAUSE BREAKDOWN")
root_causes = inc_df["root_cause"].value_counts()
for cause, count in root_causes.items():
    pct = count / len(inc_df) * 100
    print(f"  {cause:<28} {count:>4}  ({pct:.1f}%)")

# ── 7. Save outputs ───────────────────────────────────────────────────────────
uptime_summary.to_csv("data/uptime_summary.csv")
monthly_inc.to_csv("data/monthly_incidents.csv", index=False)
inc_df.groupby("root_cause")["incident_id"].count().reset_index().to_csv(
    "data/root_cause_analysis.csv", index=False)

print(f"\n✅ Reports saved to /data/")
print("="*60)
