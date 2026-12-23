# Part B — Diagnostic Findings & Hypothesis Tests

## (a) Top Cuisine by Total Orders vs. Mean Orders
Across Tier-1 listings, **North Indian** is first by total orders with **97,609** monthly orders, while **Biryani** is first by mean orders per restaurant with **590.3534** monthly orders per restaurant. The two differ because total orders reward cuisines with a larger number of listed restaurants, whereas mean orders measure demand per individual restaurant regardless of how crowded the category is.

## (b) Leading Price Tier and Best Cuisine–Price Cell
By average monthly orders per restaurant, the **Mid** price tier (INR 300 to INR 599) leads with **433.1409** orders, ahead of **Budget** (**361.4941**), **Premium** (**325.3695**), and **Luxe** (**172.4222**). Across the **26** cuisine-and-price cells with at least 10 restaurants, the best-performing cell is **Biryani | Mid** with **627.2469** mean monthly orders per restaurant.

## (c) Test 1 — "Premium Restaurants Are Where the Volume Is"
We tested Premium-tier restaurants (`a`, mean = **325.3695**) against Mid-tier restaurants (`b`, mean = **433.1409**) using a one-tailed Welch two-sample t-test at **alpha = 0.05**:
* **H0:** `mean(Premium) >= mean(Mid)`
* **H1:** `mean(Premium) < mean(Mid)`
* **Test statistic:** `t = -6.6342`, `df = 414.6393`, `p_one_tail = 0.0000`
* **Decision:** Since `0.0000 < 0.05`, we **reject H0** (`test1_reject_h0 = yes`). The data contradicts the claim that Premium restaurants drive higher order volume per restaurant than Mid-tier ones.
* **Type I error in this business:** Rejecting H0 when Premium actually receives at least as many orders as Mid would cause Swiggy to under-invest in Premium restaurant onboarding and miss out on high-value order volume.

## (d) Test 2 — "Pizza and Mughlai Are Equally Popular"
We tested Pizza (`a`, mean = **332.1134**) against Mughlai (`b`, mean = **332.2267**) using a one-tailed Welch two-sample t-test at **alpha = 0.05**:
* **H0:** `mean(Pizza) >= mean(Mughlai)`
* **H1:** `mean(Pizza) < mean(Mughlai)`
* **Test statistic:** `t = -0.0053`, `df = 159.8311`, `p_one_tail = 0.4979`
* **Decision:** Since `0.4979 >= 0.05`, we **fail to reject H0** (`test2_reject_h0 = no`).
* **Why this is not proof of equality:** Failing to reject H0 only means we lack sufficient statistical evidence at alpha = 0.05 to conclude that Pizza has fewer orders than Mughlai; it does not prove that Pizza performs at least as well as Mughlai, nor that the two cuisines are equal.
* **Type II error in this business:** Failing to reject H0 when Pizza truly receives fewer orders than Mughlai would lead the category team to treat Pizza as performing on par with Mughlai and misallocate featuring or onboarding budget to the weaker cuisine.

## (e) Lurking Variable & Correlation vs. Causation
**City size (and local demand density)** is a lurking variable that could explain the price-tier pattern without price causing it, because higher-priced Luxe and Premium listings may be concentrated in different cities or neighborhoods than Mid-tier listings; the data shows correlation, not causation.
