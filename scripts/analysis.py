"""Reproduce every number and chart in the README from the raw CSVs.

Run from the repo root:  python scripts/analysis.py
Outputs: images/*.png and reports/metrics.json
"""
import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

import vizstyle as vs

ROOT = Path(__file__).resolve().parents[1]
RAW, IMG = ROOT / "data" / "raw", ROOT / "images"
IMG.mkdir(exist_ok=True)

orders = pd.read_csv(RAW / "orders.csv", parse_dates=["date"])
details = pd.read_csv(RAW / "order_details.csv")
pizzas = pd.read_csv(RAW / "pizzas.csv")
types = pd.read_csv(RAW / "pizza_types.csv", encoding="latin-1")

df = (details.merge(pizzas, on="pizza_id")
             .merge(types, on="pizza_type_id")
             .merge(orders, on="order_id"))
df["revenue"] = df["quantity"] * df["price"]
df["hour"] = pd.to_datetime(df["time"], format="%H:%M:%S").dt.hour
orders["hour"] = pd.to_datetime(orders["time"], format="%H:%M:%S").dt.hour
orders["weekday"] = orders["date"].dt.day_name()

m = {}
m["total_revenue"] = round(df["revenue"].sum(), 2)
m["total_orders"] = int(orders["order_id"].nunique())
m["pizzas_sold"] = int(df["quantity"].sum())
m["trading_days"] = int(orders["date"].nunique())
m["avg_orders_per_day"] = round(m["total_orders"] / m["trading_days"], 1)
m["avg_pizzas_per_order"] = round(m["pizzas_sold"] / m["total_orders"], 2)
m["avg_order_value"] = round(m["total_revenue"] / m["total_orders"], 2)

# Weekday orders
wd_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
wd = orders.groupby("weekday")["order_id"].nunique().reindex(wd_order)
m["orders_by_weekday"] = wd.to_dict()

# Hourly orders
hr = orders.groupby("hour")["order_id"].nunique()
m["orders_by_hour"] = {int(k): int(v) for k, v in hr.items()}
m["orders_12_to_14"] = int(hr.loc[12:14].sum())   # 12:00-14:59
m["orders_17_to_19"] = int(hr.loc[17:19].sum())   # 17:00-19:59
m["share_12_to_14"] = round(m["orders_12_to_14"] / m["total_orders"] * 100, 1)
m["share_17_to_19"] = round(m["orders_17_to_19"] / m["total_orders"] * 100, 1)

# Monthly revenue
mon = df.groupby(df["date"].dt.to_period("M"))["revenue"].sum()
m["revenue_by_month"] = {str(k): round(v, 2) for k, v in mon.items()}

# Pizzas
by_pizza = df.groupby("name")["revenue"].sum().sort_values(ascending=False)
qty_pizza = df.groupby("name")["quantity"].sum().sort_values(ascending=False)
m["top5_pizzas_revenue"] = by_pizza.head(5).round(2).to_dict()
m["bottom5_pizzas_revenue"] = by_pizza.tail(5).round(2).to_dict()
m["top5_pizzas_qty"] = qty_pizza.head(5).astype(int).to_dict()
m["bottom5_pizzas_qty"] = qty_pizza.tail(5).astype(int).to_dict()

# Category and size
cat_rev = df.groupby("category")["revenue"].sum()
cat_qty = df.groupby("category")["quantity"].sum()
size_qty = df.groupby("size")["quantity"].sum()
size_rev = df.groupby("size")["revenue"].sum()
m["category_revenue_share"] = (cat_rev / cat_rev.sum() * 100).round(1).to_dict()
m["category_qty_share"] = (cat_qty / cat_qty.sum() * 100).round(1).to_dict()
m["size_qty_share"] = (size_qty / size_qty.sum() * 100).round(1).to_dict()
m["size_revenue_share"] = (size_rev / size_rev.sum() * 100).round(1).to_dict()

(ROOT / "reports").mkdir(exist_ok=True)
(ROOT / "reports" / "metrics.json").write_text(json.dumps(m, indent=2, default=str))

# ---------------- Charts ----------------
# 1. Orders by hour
fig, ax = plt.subplots(figsize=(9, 4.4))
hours = list(hr.index)
labels = [f"{h:02d}" for h in hours]
peak = {f"{h:02d}" for h in hr.nlargest(3).index}
vs.vbar(ax, labels, list(hr.values), highlight=peak, label_all=False,
        title="Noon and 1 pm are the busiest hours",
        sub="Orders placed by hour of day, 2015 (top three hours highlighted)",
        yfmt=vs.thousands)
ax.set_xlabel("Hour of day (24h)")
vs.save(fig, IMG / "orders_by_hour.png")

# 2. Orders by weekday
fig, ax = plt.subplots(figsize=(8, 4.2))
short = [d[:3] for d in wd_order]
vs.vbar(ax, short, list(wd.values), highlight={"Fri", "Sat"},
        title="Fridays and Saturdays carry the week",
        sub="Total orders by day of week, 2015", yfmt=vs.thousands)
vs.save(fig, IMG / "orders_by_weekday.png")

# 3. Monthly revenue (line)
fig, ax = plt.subplots(figsize=(9, 4.2))
months = [p.strftime("%b") for p in mon.index]
ax.plot(months, mon.values, color=vs.ACCENT, marker="o", markersize=5)
ax.grid(axis="x", visible=False)
ax.set_ylim(0, mon.max() * 1.15)
ax.yaxis.set_major_formatter(plt.FuncFormatter(vs.money))
for i in (int(mon.values.argmax()), int(mon.values.argmin())):
    ax.annotate(f"${mon.values[i]:,.0f}",
                (i, mon.values[i]), textcoords="offset points", xytext=(0, 9),
                ha="center", fontsize=9)
ax.set_title("Revenue is steady month to month")
vs.subtitle(ax, "Monthly revenue, 2015 (best and weakest months labelled)")
vs.save(fig, IMG / "revenue_by_month.png")

# 4. Top and bottom pizzas by revenue
fig, axes = plt.subplots(1, 2, figsize=(12, 4.2))
top = by_pizza.head(5)
bot = by_pizza.tail(5)
strip = lambda s: [n.replace("The ", "").replace(" Pizza", "") for n in s.index]
vs.hbar(axes[0], strip(top), list(top.values), fmt=lambda v: f"${v:,.0f}",
        title="Top 5 pizzas by revenue", xfmt=vs.money)
vs.hbar(axes[1], strip(bot), list(bot.values), highlight=set(),
        fmt=lambda v: f"${v:,.0f}", title="Bottom 5 pizzas by revenue", xfmt=vs.money)
vs.save(fig, IMG / "top_bottom_pizzas.png")

# 5. Size mix
fig, ax = plt.subplots(figsize=(8, 3.8))
size_order = ["S", "M", "L", "XL", "XXL"]
sq = (size_qty / size_qty.sum() * 100).reindex(size_order).fillna(0)
vs.vbar(ax, size_order, list(sq.values), highlight={"L"},
        fmt=lambda v: f"{v:.1f}%", title="Large is the most ordered size",
        sub="Share of pizzas sold by size, 2015")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
vs.save(fig, IMG / "size_mix.png")

print(json.dumps({k: m[k] for k in list(m)[:7]}, indent=2))
