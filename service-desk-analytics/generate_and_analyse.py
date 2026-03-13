"""
IT Service Desk Analytics — Synthetic Data Generator & Analysis
Author: Osazuwa Ikponmwosa
Description: Generates realistic helpdesk ticket data and performs
             trend analysis, SLA compliance checks, and KPI reporting.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# ── Seed for reproducibility ──────────────────────────────────────────────────
np.random.seed(42)
random.seed(42)

# ── Configuration ─────────────────────────────────────────────────────────────
N_TICKETS       = 2500
START_DATE      = datetime(2024, 1, 1)
END_DATE        = datetime(2024, 12, 31)
SLA_TIER1_HRS   = 4      # Tier 1 SLA target (hours)
SLA_TIER2_HRS   = 8      # Tier 2 SLA target (hours)
SLA_TIER3_HRS   = 24     # Tier 3 SLA target (hours)

# ── Reference data ────────────────────────────────────────────────────────────
CATEGORIES = [
    "Password Reset", "Hardware Fault", "Software Issue",
    "Network Connectivity", "Account Provisioning", "Email Issue",
    "Printer Support", "VPN Access", "Application Crash", "New User Setup"
]
CATEGORY_WEIGHTS = [0.20, 0.15, 0.18, 0.12, 0.10, 0.08, 0.07, 0.05, 0.03, 0.02]

DEPARTMENTS = [
    "Finance", "HR", "Sales", "IT", "Operations",
    "Legal", "Marketing", "Engineering", "Customer Success"
]

PRIORITIES    = ["Low", "Medium", "High", "Critical"]
PRIO_WEIGHTS  = [0.35, 0.40, 0.18, 0.07]

AGENTS = [
    "Osazuwa I.", "Sarah M.", "James K.", "Linda O.",
    "Patrick R.", "Amara B.", "Conor D."
]

CHANNELS  = ["Phone", "Email", "Self-Service Portal", "Walk-In"]
CHAN_W    = [0.35, 0.40, 0.20, 0.05]

RESOLUTIONS = [
    "Resolved - Remote Support",
    "Resolved - On-Site Visit",
    "Escalated - Tier 2",
    "Escalated - Tier 3",
    "Closed - No Action Required",
    "Resolved - User Education"
]

# ── Helper: random datetime within range ─────────────────────────────────────
def rand_dt(start, end):
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))

# ── Generate tickets ──────────────────────────────────────────────────────────
records = []
for i in range(1, N_TICKETS + 1):
    created   = rand_dt(START_DATE, END_DATE)
    priority  = random.choices(PRIORITIES, weights=PRIO_WEIGHTS)[0]
    category  = random.choices(CATEGORIES, weights=CATEGORY_WEIGHTS)[0]

    # Resolution time based on priority (with some SLA breaches)
    base_hrs = {"Low": 6, "Medium": 5, "High": 3, "Critical": 1.5}[priority]
    noise    = np.random.exponential(scale=base_hrs * 0.8)
    res_hrs  = round(base_hrs + noise, 2)

    resolved  = created + timedelta(hours=res_hrs)
    tier      = random.choices([1, 2, 3], weights=[0.65, 0.25, 0.10])[0]
    sla_limit = {1: SLA_TIER1_HRS, 2: SLA_TIER2_HRS, 3: SLA_TIER3_HRS}[tier]
    sla_met   = res_hrs <= sla_limit

    records.append({
        "ticket_id":         f"TKT-{i:05d}",
        "created_date":      created.strftime("%Y-%m-%d"),
        "created_time":      created.strftime("%H:%M:%S"),
        "month":             created.strftime("%B"),
        "month_num":         created.month,
        "day_of_week":       created.strftime("%A"),
        "department":        random.choice(DEPARTMENTS),
        "category":          category,
        "priority":          priority,
        "tier":              tier,
        "channel":           random.choices(CHANNELS, weights=CHAN_W)[0],
        "assigned_agent":    random.choice(AGENTS),
        "resolution_hours":  res_hrs,
        "sla_target_hours":  sla_limit,
        "sla_met":           sla_met,
        "resolution_status": random.choices(
            RESOLUTIONS,
            weights=[0.45, 0.15, 0.20, 0.10, 0.05, 0.05]
        )[0],
        "satisfaction_score": random.choices(
            [1, 2, 3, 4, 5],
            weights=[0.03, 0.07, 0.15, 0.35, 0.40]
        )[0]
    })

df = pd.DataFrame(records)

# ── Save raw dataset ──────────────────────────────────────────────────────────
os.makedirs("data", exist_ok=True)
df.to_csv("data/service_desk_tickets.csv", index=False)
print(f"✅ Generated {N_TICKETS} tickets → data/service_desk_tickets.csv")

# ══════════════════════════════════════════════════════════════════════════════
# ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("  IT SERVICE DESK — ANALYTICS REPORT")
print("="*60)

# ── 1. Overall KPIs ───────────────────────────────────────────────────────────
total          = len(df)
sla_rate       = df["sla_met"].mean() * 100
avg_res        = df["resolution_hours"].mean()
avg_sat        = df["satisfaction_score"].mean()
escalated      = df[df["resolution_status"].str.contains("Escalated")].shape[0]
escalation_pct = escalated / total * 100

print(f"\n📊 OVERALL KPIs")
print(f"  Total Tickets:          {total:,}")
print(f"  SLA Compliance Rate:    {sla_rate:.1f}%")
print(f"  Avg Resolution Time:    {avg_res:.1f} hours")
print(f"  Avg Satisfaction Score: {avg_sat:.2f} / 5.0")
print(f"  Escalation Rate:        {escalation_pct:.1f}%")

# ── 2. Top incident categories ────────────────────────────────────────────────
print(f"\n🎫 TOP 5 INCIDENT CATEGORIES")
top_cats = df["category"].value_counts().head(5)
for cat, count in top_cats.items():
    pct = count / total * 100
    print(f"  {cat:<30} {count:>5} tickets  ({pct:.1f}%)")

# ── 3. SLA compliance by priority ────────────────────────────────────────────
print(f"\n⏱️  SLA COMPLIANCE BY PRIORITY")
sla_by_prio = df.groupby("priority")["sla_met"].agg(["sum", "count"])
sla_by_prio["rate"] = sla_by_prio["sum"] / sla_by_prio["count"] * 100
for prio, row in sla_by_prio.iterrows():
    print(f"  {prio:<12} {row['rate']:.1f}% compliant  ({int(row['sum'])}/{int(row['count'])})")

# ── 4. Monthly ticket volume trend ───────────────────────────────────────────
print(f"\n📅 MONTHLY TICKET VOLUME")
monthly = df.groupby("month_num").agg(
    tickets=("ticket_id", "count"),
    avg_res=("resolution_hours", "mean"),
    sla_rate=("sla_met", "mean")
).reset_index()
months_map = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
              7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
for _, row in monthly.iterrows():
    print(f"  {months_map[row['month_num']]}: {int(row['tickets']):>4} tickets | "
          f"Avg Res: {row['avg_res']:.1f}h | SLA: {row['sla_rate']*100:.0f}%")

# ── 5. Department analysis ────────────────────────────────────────────────────
print(f"\n🏢 TICKETS BY DEPARTMENT (Top 5)")
dept = df.groupby("department").agg(
    tickets=("ticket_id", "count"),
    avg_sat=("satisfaction_score", "mean")
).sort_values("tickets", ascending=False).head(5)
for dep, row in dept.iterrows():
    print(f"  {dep:<20} {int(row['tickets']):>4} tickets | Avg Satisfaction: {row['avg_sat']:.2f}")

# ── 6. Agent performance ──────────────────────────────────────────────────────
print(f"\n👤 AGENT PERFORMANCE")
agents = df.groupby("assigned_agent").agg(
    tickets=("ticket_id", "count"),
    sla_rate=("sla_met", "mean"),
    avg_sat=("satisfaction_score", "mean"),
    avg_res=("resolution_hours", "mean")
).sort_values("sla_rate", ascending=False)
for agent, row in agents.iterrows():
    print(f"  {agent:<18} Tickets: {int(row['tickets']):>3} | "
          f"SLA: {row['sla_rate']*100:.0f}% | "
          f"Sat: {row['avg_sat']:.2f} | "
          f"Avg Res: {row['avg_res']:.1f}h")

# ── 7. Save summary report ────────────────────────────────────────────────────
summary = {
    "metric": [
        "Total Tickets", "SLA Compliance Rate", "Avg Resolution Time (hrs)",
        "Avg Satisfaction Score", "Escalation Rate"
    ],
    "value": [
        total, f"{sla_rate:.1f}%", f"{avg_res:.1f}",
        f"{avg_sat:.2f}", f"{escalation_pct:.1f}%"
    ]
}
pd.DataFrame(summary).to_csv("data/kpi_summary.csv", index=False)
monthly.to_csv("data/monthly_trends.csv", index=False)
df.groupby("category")["ticket_id"].count().reset_index().to_csv(
    "data/category_breakdown.csv", index=False)

print(f"\n✅ Summary reports saved to /data/")
print("="*60)
