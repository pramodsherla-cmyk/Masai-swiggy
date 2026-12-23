# Chart Specification & Dashboard Design

## Chart 1: Tier-1 Monthly Orders by Cuisine (Comparison)
* **Question answered:** Which cuisines drive the highest total monthly orders versus average monthly orders per restaurant?
* **Chart type & rule:** Horizontal sorted bar chart (comparison across discrete categories).
* **Axes & units:** Y-axis = Cuisine (12 categories); X-axis = Total Monthly Orders (orders per month).
* **Baseline:** Zero baseline is required; truncating the axis would create a lie factor > 1 and exaggerate differences between cuisines.
* **Colour use:** Single neutral hue (steel blue) with a colour-blind-friendly highlight accent (orange) for **North Indian** (top total) and **Biryani** (top mean). No rainbow palette.
* **Table of values (from `outputs/part_b_cuisine_table.csv`):**
  * Top cuisine by total orders: **North Indian** (**97,609** total orders)
  * Top cuisine by mean orders: **Biryani** (**590.3534** mean orders per restaurant)
  * *(Full 12-row table is committed in `outputs/part_b_cuisine_table.csv`.)*

## Chart 2: Average Monthly Orders by Price Tier (Comparison)
* **Question answered:** Which price tier delivers the highest order volume per restaurant?
* **Chart type & rule:** Vertical bar chart (comparison across 4 ordered price tiers).
* **Axes & units:** X-axis = Price Tier (`Budget`, `Mid`, `Premium`, `Luxe`, defined in INR); Y-axis = Mean Monthly Orders per Restaurant (orders/month).
* **Baseline:** Zero baseline is required so bar heights stay proportional to true order velocity (lie factor = 1).
* **Colour use:** Sequential single-hue saturation (light to dark teal) representing ordered magnitude from `Luxe` (172.4222) to `Mid` (433.1409).
* **Table of values (from `outputs/part_b_results.txt`):**

| Price Tier | Mean Monthly Orders |
|---|---|
| Mid (INR 300-599) | 433.1409 |
| Budget (< INR 300) | 361.4941 |
| Premium (INR 600-999) | 325.3695 |
| Luxe (>= INR 1,000) | 172.4222 |

## Chart 3: Cuisine Investment Score vs. Stability (Ranking / Comparison)
* **Question answered:** Which three cuisines score highest when balancing demand, rating, and supply headroom?
* **Chart type & rule:** Diverging horizontal bar chart centered at `0.0000` (comparison of standardised composite z-scores).
* **Axes & units:** Y-axis = Cuisine (12 categories, sorted by score descending); X-axis = Composite Score (dimensionless weighted z-score).
* **Baseline:** Centered at zero (the cross-cuisine average); bars above zero outperform the average, bars below underperform.
* **Colour use:** Colour-blind-friendly diverging palette (blue for positive scores, grey/vermilion for negative scores), with the single stable pick (**Biryani**) highlighted.
* **Table of values (from `outputs/part_c_scores.csv`):**

| Cuisine | z_mean_orders | z_mean_rating | z_restaurants | Score |
|---|---|---|---|---|
| Biryani | 1.7766 | -0.0978 | 0.2697 | 0.8050 |
| South Indian | 0.7182 | 0.3220 | 0.4136 | 0.3730 |
| Mughlai | -0.0717 | 0.4192 | -0.7133 | 0.2326 |
| Desserts | -0.8798 | 2.0143 | -0.2098 | 0.2063 |
| Bakery | -0.7167 | 1.1836 | -0.8332 | 0.1634 |
| North Indian | 1.1897 | -0.2835 | 2.0920 | 0.0914 |
| Pizza | -0.0725 | -0.5402 | -0.1858 | -0.1612 |
| Healthy Bowls | -1.3747 | 0.6958 | -1.1689 | -0.2448 |
| Fast Food | 0.8845 | -1.5470 | 1.2048 | -0.2628 |
| Street Food | -0.4281 | -0.7859 | -0.7852 | -0.2928 |
| Chinese | 0.2725 | -1.1554 | 0.8692 | -0.3842 |
| Continental | -1.2979 | -0.2251 | -0.9531 | -0.5259 |

## Dashboard Layout
The three charts sit on a single **tiled** dashboard (no floating overlaps) with **Chart 1 (Total/Mean Orders by Cuisine)** placed top-left, **Chart 2 (Orders by Price Tier)** top-right, and **Chart 3 (Investment Score)** spanning the bottom row. Clicking any bar in **Chart 2 (Price Tier)** acts as a cross-filter for the other charts, and the reader gets one dropdown filter for **Price Tier** (`All`, `Budget`, `Mid`, `Premium`, `Luxe`) so they can inspect how cuisine performance shifts within each INR price band.
