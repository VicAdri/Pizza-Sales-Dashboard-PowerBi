# 🍕 Pizza Sales Performance Analysis (2015)

**Power BI · DAX · Power Query · Python (reproducible checks)**

A full-year sales review for a pizza restaurant: when customers order, what they buy, and where the menu and staffing can do better. The Power BI report answers the owner's questions; a short Python script recomputes every figure in this README from the raw data so the numbers can be checked.

![Power BI dashboard](https://github.com/VicAdri/Pizza-Sales-Dashboard-PowerBi/assets/75166160/3bafdd1e-2ccd-4607-bb81-b60606081f8e)

📄 [Dashboard PDF](dashboards/pizza_sales_dashboard.pdf) · 📊 [Power BI file (.pbix)](dashboards/pizza_sales_dashboard.pbix) · 🧩 [Template (.pbit)](dashboards/pizza_sales_template.pbit) · 📝 [Full findings report](reports/findings.md)

---

## Business questions

1. How many orders do we get each day, and when are the peak hours?
2. How many pizzas are in a typical order, and which pizzas are bestsellers?
3. How much revenue did we make this year, and is there seasonality?
4. Which pizzas underperform and should be reviewed?

## Headline numbers

| Revenue | Orders | Pizzas sold | Avg orders / day | Avg pizzas / order | Avg order value |
|---:|---:|---:|---:|---:|---:|
| **$817,860** | **21,350** | **49,574** | **59.6** | **2.32** | **$38.31** |

*Averages per day use the 358 days with at least one order.*

## Key insights

**1. Two daily peaks, and noon is the single busiest hour.** Orders placed between 12:00 and 14:59 total 6,447 (30.2% of the year); the 17:00–19:59 dinner window is slightly bigger at 6,744 (31.6%). The single busiest hours are 12:00 (2,520 orders) and 13:00 (2,455).

![Orders by hour](images/orders_by_hour.png)

**2. Friday is the strongest day; Sunday and Monday are the weakest.** Friday logged 3,538 orders against 2,624 on Sunday, a gap of about 35%.

![Orders by weekday](images/orders_by_weekday.png)

**3. Revenue is stable, with no strong seasonality.** Monthly revenue stays between $64K and $73K. July was the best month ($72,558) and October the weakest ($64,028), a swing of about 13%.

![Revenue by month](images/revenue_by_month.png)

**4. Chicken pizzas top the revenue list, but Classic is the biggest category.** The three highest-earning pizzas are all chicken: Thai Chicken ($43,434), Barbecue Chicken ($42,768) and California Chicken ($41,410). At category level, Classic leads both revenue (26.9%) and pizzas sold (30.0%). The Brie Carre is the clear laggard: $11,588 in revenue and only 490 sold, half the volume of the next-weakest pizza.

![Top and bottom pizzas](images/top_bottom_pizzas.png)

**5. Large is the most ordered size.** Large pizzas make up 38.2% of pizzas sold and 45.9% of revenue; XL and XXL together are just over 1% of volume.

![Size mix](images/size_mix.png)

## Recommendations

- **Review the Brie Carre.** Rework the recipe, reprice it or remove it to cut slow-moving inventory (it sells about half as much as any other pizza).
- **Lead the menu with the winners.** Feature the three chicken pizzas and the Classic range at the top of physical and online menus.
- **Lift Sunday–Monday.** Two-pizza bundles fit the average basket of 2.3 pizzas and target the slowest days.
- **Staff to the two peaks.** Schedule kitchen and delivery staff for 12:00–14:00 and 17:00–20:00, heaviest on Thursday–Saturday.
- **Simplify sizes.** XL and XXL sell very little; consider dropping XXL to simplify prep and stock.

## Data

[Pizza Place Sales](https://mavenanalytics.io/data-playground) by Maven Analytics: one year (1 Jan – 31 Dec 2015) of orders across four related tables, about 49,000 pizzas in 21,350 orders. Field definitions are in [`data/data_dictionary.csv`](data/data_dictionary.csv).

| Table | Rows | Key |
|---|---:|---|
| `orders` | 21,350 | `order_id`, date, time |
| `order_details` | 48,620 | `order_id` → `pizza_id`, quantity |
| `pizzas` | 96 | `pizza_id` → type, size, price |
| `pizza_types` | 32 | name, category, ingredients |

## Approach

1. **Model** – loaded the four CSVs with Power Query, added a `Time Slot` column to `Orders` and a separate `Date Table`, and related `Order Details → Orders`, `Order Details → Pizzas → Pizza Types` and `Orders → Date Table`.
2. **Measures** – a dedicated `All Measures` table holds the DAX: `Total Sales` (`SUMX` of quantity × related price), `Orders`, `Avg Orders Per Day` and `Avg Pizza Per Order`.
3. **Report** – one-page dashboard covering KPIs, time patterns, product ranking and size and category mix.
4. **Verification** – [`scripts/analysis.py`](scripts/analysis.py) rebuilds each metric with pandas and writes [`reports/metrics.json`](reports/metrics.json) and the charts above.

## Repository structure

```
├── dashboards/          Power BI report (.pbix), template (.pbit) and PDF export
├── data/
│   ├── raw/             Original CSV tables
│   └── data_dictionary.csv
├── images/              Charts used in this README
├── reports/             Findings report and metrics.json
├── scripts/             analysis.py (recomputes figures) + vizstyle.py (chart style)
└── requirements.txt
```

## Reproduce

```bash
pip install -r requirements.txt
python scripts/analysis.py
```

Open `dashboards/pizza_sales_dashboard.pbix` in Power BI Desktop to explore the interactive report.

---

**Victor Adrian**, Data Analyst · [GitHub](https://github.com/VicAdri)
