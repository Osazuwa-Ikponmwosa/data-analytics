"""
Website Analytics Report — Synthetic Data Generator & Analysis
Author: Osazuwa Ikponmwosa
Description: Generates realistic website analytics data for a wellness clinic
             and performs traffic analysis, user behaviour, and conversion tracking.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(77)
random.seed(77)

# ── Configuration ─────────────────────────────────────────────────────────────
START_DATE = datetime(2022, 6, 1)
END_DATE   = datetime(2024, 5, 31)

TRAFFIC_SOURCES = [
    "Organic Search", "Direct", "Social Media",
    "Paid Search", "Email Campaign", "Referral"
]
SOURCE_WEIGHTS = [0.38, 0.22, 0.18, 0.12, 0.06, 0.04]

PAGES = [
    "/home", "/services", "/about", "/book-appointment",
    "/blog", "/contact", "/testimonials", "/team", "/faq"
]
PAGE_WEIGHTS = [0.30, 0.22, 0.10, 0.15, 0.08, 0.06, 0.04, 0.03, 0.02]

DEVICES   = ["Desktop", "Mobile", "Tablet"]
DEVICE_W  = [0.45, 0.48, 0.07]

LOCATIONS = [
    "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
    "Philadelphia", "San Antonio", "Dallas", "San Diego", "Austin"
]

# ── Generate daily session records ────────────────────────────────────────────
records = []
current = START_DATE
session_id = 1

while current <= END_DATE:
    # Simulate realistic daily traffic with weekly patterns and growth trend
    day_of_week  = current.weekday()
    month_offset = (current.year - 2022) * 12 + current.month - 6
    growth       = 1 + (month_offset * 0.03)  # 3% monthly growth
    base_sessions = 45 if day_of_week < 5 else 25
    daily_sessions = max(10, int(np.random.normal(base_sessions * growth, 8)))

    for _ in range(daily_sessions):
        source       = random.choices(TRAFFIC_SOURCES, weights=SOURCE_WEIGHTS)[0]
        landing_page = random.choices(PAGES, weights=PAGE_WEIGHTS)[0]
        device       = random.choices(DEVICES, weights=DEVICE_W)[0]

        # Bounce rate varies by source and page
        bounce_prob = {
            "Organic Search": 0.38, "Direct": 0.32, "Social Media": 0.55,
            "Paid Search": 0.45, "Email Campaign": 0.28, "Referral": 0.42
        }[source]

        bounced      = random.random() < bounce_prob
        pages_viewed = 1 if bounced else random.randint(2, 8)
        session_dur  = random.uniform(10, 45) if bounced else random.uniform(60, 480)

        # Conversion — booking appointment
        converted = False
        if not bounced and landing_page != "/home":
            conv_prob = {
                "Email Campaign": 0.12, "Organic Search": 0.07,
                "Direct": 0.09, "Paid Search": 0.08,
                "Social Media": 0.03, "Referral": 0.05
            }[source]
            converted = random.random() < conv_prob

        records.append({
            "session_id":         f"SES-{session_id:07d}",
            "date":               current.strftime("%Y-%m-%d"),
            "month":              current.strftime("%B"),
            "month_num":          current.month,
            "year":               current.year,
            "year_month":         current.strftime("%Y-%m"),
            "day_of_week":        current.strftime("%A"),
            "traffic_source":     source,
            "landing_page":       landing_page,
            "device":             device,
            "location":           random.choice(LOCATIONS),
            "pages_viewed":       pages_viewed,
            "session_duration_s": round(session_dur, 0),
            "bounced":            bounced,
            "converted":          converted,
            "new_user":           random.random() < 0.62
        })
        session_id += 1
    current += timedelta(days=1)

df = pd.DataFrame(records)

# ── Save dataset ──────────────────────────────────────────────────────────────
os.makedirs("data", exist_ok=True)
df.to_csv("data/website_sessions.csv", index=False)
print(f"✅ Generated {len(df):,} sessions → data/website_sessions.csv")

# ══════════════════════════════════════════════════════════════════════════════
# ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("  WEBSITE ANALYTICS — PERFORMANCE REPORT")
print("  Avissa Wellness Clinic  |  Jun 2022 – May 2024")
print("="*60)

# ── 1. Overall KPIs ───────────────────────────────────────────────────────────
total_sessions   = len(df)
total_users      = df["new_user"].sum()
bounce_rate      = df["bounced"].mean() * 100
avg_pages        = df["pages_viewed"].mean()
avg_duration     = df["session_duration_s"].mean()
total_conv       = df["converted"].sum()
conv_rate        = total_conv / total_sessions * 100

print(f"\n📊 OVERALL KPIs  (24-Month Period)")
print(f"  Total Sessions:         {total_sessions:,}")
print(f"  New Users:              {int(total_users):,}")
print(f"  Bounce Rate:            {bounce_rate:.1f}%")
print(f"  Avg Pages Per Session:  {avg_pages:.1f}")
print(f"  Avg Session Duration:   {avg_duration/60:.1f} minutes")
print(f"  Total Conversions:      {int(total_conv):,}")
print(f"  Conversion Rate:        {conv_rate:.2f}%")

# ── 2. Traffic sources ────────────────────────────────────────────────────────
print(f"\n🔍 TRAFFIC SOURCE ANALYSIS")
src = df.groupby("traffic_source").agg(
    sessions=("session_id", "count"),
    conversions=("converted", "sum"),
    bounce_rate=("bounced", "mean"),
    avg_pages=("pages_viewed", "mean")
).sort_values("sessions", ascending=False)
src["conv_rate"] = src["conversions"] / src["sessions"] * 100
for source, row in src.iterrows():
    print(f"  {source:<20} Sessions: {int(row['sessions']):>5} | "
          f"Conv: {row['conv_rate']:.1f}% | "
          f"Bounce: {row['bounce_rate']*100:.0f}%")

# ── 3. Device breakdown ───────────────────────────────────────────────────────
print(f"\n📱 DEVICE BREAKDOWN")
dev = df.groupby("device").agg(
    sessions=("session_id", "count"),
    conv_rate=("converted", "mean"),
    bounce_rate=("bounced", "mean")
).sort_values("sessions", ascending=False)
for device, row in dev.iterrows():
    pct = row["sessions"] / total_sessions * 100
    print(f"  {device:<10} {int(row['sessions']):>6} sessions ({pct:.0f}%) | "
          f"Conv: {row['conv_rate']*100:.1f}% | "
          f"Bounce: {row['bounce_rate']*100:.0f}%")

# ── 4. Top landing pages ──────────────────────────────────────────────────────
print(f"\n📄 TOP LANDING PAGES")
pages = df.groupby("landing_page").agg(
    sessions=("session_id", "count"),
    conversions=("converted", "sum"),
    bounce_rate=("bounced", "mean")
).sort_values("sessions", ascending=False)
pages["conv_rate"] = pages["conversions"] / pages["sessions"] * 100
for page, row in pages.iterrows():
    print(f"  {page:<25} {int(row['sessions']):>5} sessions | "
          f"Conv: {row['conv_rate']:.1f}% | "
          f"Bounce: {row['bounce_rate']*100:.0f}%")

# ── 5. Monthly growth trend ───────────────────────────────────────────────────
print(f"\n📅 MONTHLY PERFORMANCE TREND (Last 6 Months)")
monthly = df.groupby("year_month").agg(
    sessions=("session_id", "count"),
    conversions=("converted", "sum"),
    bounce_rate=("bounced", "mean")
).reset_index()
monthly["conv_rate"] = monthly["conversions"] / monthly["sessions"] * 100
for _, row in monthly.tail(6).iterrows():
    print(f"  {row['year_month']}  Sessions: {int(row['sessions']):>4} | "
          f"Conv: {row['conv_rate']:.1f}% | "
          f"Bounce: {row['bounce_rate']*100:.0f}%")

# ── 6. Save outputs ───────────────────────────────────────────────────────────
src.to_csv("data/traffic_source_analysis.csv")
monthly.to_csv("data/monthly_performance.csv", index=False)
pages.to_csv("data/landing_page_performance.csv")
dev.to_csv("data/device_breakdown.csv")

print(f"\n✅ Reports saved to /data/")
print("="*60)
