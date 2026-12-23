# Part C — Investment Scoring & Recommendation

## (a) Top Three Cuisines Recommended for Catalog Investment
Using the pinned composite score (`0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants`), the top three picks are **Biryani**, **South Indian**, and **Mughlai**:

| Rank | Cuisine | `z_mean_orders` | `z_mean_rating` | `z_restaurants` | Composite `score` |
|---|---|---|---|---|---|
| 1 | **Biryani** | 1.7766 | -0.0978 | 0.2697 | **0.8050** |
| 2 | **South Indian** | 0.7182 | 0.3220 | 0.4136 | **0.3730** |
| 3 | **Mughlai** | -0.0717 | 0.4192 | -0.7133 | **0.2326** |

*(Note: Individual `mean_orders`, `mean_rating`, and `restaurants` values live in `outputs/part_b_cuisine_table.csv`.)*

## (b) Stability Across Alternative Weight Sets
We re-ranked all 12 cuisines under three alternative weightings:
* **Demand-heavy** (`0.70, 0.20, -0.10`): `Biryani; North Indian; South Indian`
* **Quality-heavy** (`0.30, 0.50, -0.20`): `Desserts; Bakery; Biryani`
* **Headroom-heavy** (`0.40, 0.20, -0.40`): `Biryani; Mughlai; Bakery`

Only **1** pick is stable across all four weight sets (`stable_in_all_four = Biryani`, `count_stable_in_all_four = 1`). **South Indian** drops out under the quality and headroom sets, while **Mughlai** drops out under the demand and quality sets. For unstable picks (**South Indian** and **Mughlai**), we should treat them as **conditional investments**—run smaller pilot onboarding campaigns first rather than committing full category budget, because their priority depends on whether leadership favours demand, customer rating, or supply headroom.

## (c) Gap Between 3rd and 4th Place
The gap between 3rd-place **Mughlai** (**0.2326**) and 4th-place **Desserts** (**0.2063**) is only **0.0263** (`0.2326 - 0.2063 = 0.0263`), which is very narrow and implies that a small shift in weights or new data could easily swap **Desserts** into the top three.

## (d) Caveat and Data Limitation
* **Correlation, not causation:** High average orders and ratings in a cuisine are correlated with past performance, not proof that adding more restaurants in that cuisine will cause total orders to rise proportionally (cause unknown).
* **Single monthly snapshot:** Because this dataset captures only one month of listings, it cannot reveal seasonality, festival spikes, or multi-month growth trends.
