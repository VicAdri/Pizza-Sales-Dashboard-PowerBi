# Pizza Sales 2015: Findings Report

**Prepared by:** Victor Adrian · **Tools:** Power BI, DAX, Python (pandas) · **Data:** Maven Analytics *Pizza Place Sales*, 1 Jan – 31 Dec 2015

## 1. Executive summary

The restaurant earned **$817,860** from **21,350 orders** (49,574 pizzas) in 2015. Demand is predictable: two daily peaks (lunch and early dinner), a Friday high and a Sunday low, and monthly revenue that never moves more than about 13% from the best to the weakest month. The menu is the main opportunity. One pizza (Brie Carre) sells far below every other, and XL/XXL sizes barely sell, while three chicken pizzas and the Classic range carry revenue.

## 2. Scope and method

- **Questions:** order volume and timing, basket size, bestsellers and laggards, revenue and seasonality.
- **Model:** four tables (orders, order details, pizzas, pizza types) related in Power BI, with a date table and DAX measures.
- **Checks:** every figure in this report was recomputed in pandas by `scripts/analysis.py`; outputs are saved in `reports/metrics.json`.

## 3. Findings

### 3.1 Volume and basket

| Metric | Value |
|---|---:|
| Total revenue | $817,860.05 |
| Orders | 21,350 |
| Pizzas sold (sum of quantity) | 49,574 |
| Days with orders | 358 |
| Avg orders per day | 59.6 |
| Avg pizzas per order | 2.32 |
| Avg order value | $38.31 |

### 3.2 Timing

| Day | Orders |
|---|---:|
| Monday | 2,794 |
| Tuesday | 2,973 |
| Wednesday | 3,024 |
| Thursday | 3,239 |
| **Friday** | **3,538** |
| Saturday | 3,158 |
| Sunday | 2,624 |

- 12:00–14:59: 6,447 orders (30.2%). 17:00–19:59: 6,744 orders (31.6%).
- Busiest single hours: 12:00 (2,520), 13:00 (2,455), 18:00 (2,399).
- Almost no orders before 11:00 or after 22:00.

### 3.3 Seasonality

Monthly revenue ranged from **$64,028 (October)** to **$72,558 (July)**. September, October and December are the three weakest months, but the spread is small, so there is no strong seasonal pattern.

### 3.4 Products

| Rank | By revenue | Revenue | | Lowest by revenue | Revenue |
|---|---|---:|---|---|---:|
| 1 | Thai Chicken | $43,434 | | Brie Carre | $11,588 |
| 2 | Barbecue Chicken | $42,768 | | Green Garden | $13,956 |
| 3 | California Chicken | $41,410 | | Spinach Supreme | $15,278 |
| 4 | Classic Deluxe | $38,180 | | Mediterranean | $15,360 |
| 5 | Spicy Italian | $34,831 | | Spinach Pesto | $15,596 |

- By units, Classic Deluxe (2,453), Barbecue Chicken (2,432) and Hawaiian (2,422) sell most. Brie Carre sells only 490, about half the next-lowest (Mediterranean, 934).
- **Category share** (revenue / units): Classic 26.9% / 30.0%, Supreme 25.5% / 24.2%, Chicken 24.0% / 22.3%, Veggie 23.7% / 23.5%.
- **Size share** (units / revenue): L 38.2% / 45.9%, M 31.5% / 30.5%, S 29.1% / 21.8%, XL 1.1% / 1.7%, XXL 0.1% / 0.1%.

## 4. Recommendations

| # | Action | Why | Measure of success |
|---|---|---|---|
| 1 | Rework, reprice or remove the Brie Carre | Sells half as much as any other pizza; ties up specialty stock | Ingredient waste; Brie Carre share of units |
| 2 | Feature chicken pizzas and Classics first on menus | They drive the most revenue and volume | Share of orders containing a featured pizza |
| 3 | Two-pizza bundle on Sunday–Monday | Slowest days; average basket is already 2.3 pizzas | Sunday/Monday orders vs. 2015 baseline |
| 4 | Roster to 12:00–14:00 and 17:00–20:00, heavier Thu–Sat | 62% of orders fall in these two windows | Ticket time at peak |
| 5 | Review XL/XXL sizes | About 1% of units combined | Prep complexity; no loss in large-size revenue |

## 5. Limitations and notes

- One location and one year only, so "seasonality" is a single observation per month.
- No cost data, so findings are about revenue, not profit.
- The dashboard's **Avg Pizza Per Order** measure counts order lines (`DISTINCTCOUNT` of `Order Details Id`), which gives 2.28. Counting quantity gives **2.32**, which this report uses. Updating the measure to `DIVIDE(SUM('Order Details'[Quantity]), [Orders])` would align the two.
- An earlier version of the README said the Chicken *category* drove the most revenue; the recomputed figures show Classic leads at category level, while chicken pizzas lead individually.
