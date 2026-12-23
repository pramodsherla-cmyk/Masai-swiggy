# Swiggy Tier-1 Restaurant Catalog — KPI Tree

## North Star Metric
* **Monthly Orders Across Tier-1 Listings (`total_monthly_orders`)**: **480,255**
  * **Owner:** VP of Category & Marketplace Growth

## Influencing Metrics (Drivers)
The North Star is the exact product of the number of active Tier-1 listings and the average monthly orders per listing:

`total_monthly_orders = tier1_rows × mean_monthly_orders`
`1,257 × 382.0644 = 480,254.9508` *(difference from 480,255 is strictly due to rounding `mean_monthly_orders` to 4 decimal places)*

* **Active Tier-1 Restaurant Listings (`tier1_rows`)**: **1,257**
  * **Formula / Column:** Count of cleaned rows where `city` is in the 8 Tier-1 cities.
  * **How it moves the North Star:** Onboarding more restaurants in Tier-1 cities expands catalog supply, directly increasing total monthly order volume if demand per restaurant holds steady.
  * **Owner:** Restaurant Onboarding & Partner Acquisition Lead
* **Average Monthly Orders per Restaurant (`mean_monthly_orders`)**: **382.0644**
  * **Formula / Column:** `sum(monthly_orders) / count(tier1_rows)` across cleaned Tier-1 listings.
  * **How it moves the North Star:** Higher order velocity per restaurant lifts total order volume without requiring additional restaurant listings.
  * **Owner:** Category Merchandising & Demand Lead
* **Mid-Tier Average Monthly Orders (`mean_orders_Mid`)**: **433.1409**
  * **Formula / Column:** Mean of `monthly_orders` for Tier-1 listings with `price_for_two` between INR 300 and INR 599 (`tier_Mid` = **582** listings).
  * **How it moves the North Star:** Because Mid-tier listings make up the largest and highest-velocity price tier, shifting or growing supply in this band increases overall average orders per restaurant.
  * **Owner:** Pricing & Assortment Manager

## Guardrail Metrics
These metrics must not deteriorate while pushing `total_monthly_orders`:

* **Clean Average Customer Rating (`mean_rating_clean`)**: **4.0872**
  * **Formula / Column:** Mean of `rating` across cleaned Tier-1 listings after median imputation of impossible values and mean imputation of blanks.
  * **Risk:** Aggressively onboarding low-quality restaurants just to raise `tier1_rows` could pull down average ratings and erode customer retention.
  * **Owner:** Trust, Quality & Customer Experience Lead
* **Chain Restaurant Share (`chain_restaurants / tier1_rows`)**: `245 / 1,257 =` **0.1949 (19.49%)**
  * **Formula / Column:** Count of Tier-1 listings with `is_chain = 1` divided by total Tier-1 listings.
  * **Risk:** Chasing quick order volume by over-indexing on large chains could crowd out independent local restaurants and reduce catalog differentiation.
  * **Owner:** Partner Diversity & Local Supply Lead
* **Blank Rating Share (`blank_rating / rows_after_dedupe`)**: `109 / 1,620 =` **0.0673 (6.73%)**
  * **Formula / Column:** Count of blank `rating` rows across all de-duplicated cities divided by `rows_after_dedupe`.
  * **Risk:** Rushing new listings live before capturing valid customer ratings increases missing-data bias and weakens quality tracking.
  * **Owner:** Data Engineering & Catalog Operations Lead

## Tree Orientation
This KPI tree is **descriptive**: it breaks down what happened in the current single-month snapshot of Tier-1 listings, whereas **Part C** adds a prescriptive decision framework by scoring and ranking cuisines for future catalog investment.
