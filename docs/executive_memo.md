# Executive Memo: Tier-1 Cuisine Catalog Investment

**To:** Category Lead, Swiggy
**From:** Junior Analyst, Category Team
**Date:** December 23, 2026

## Problem
We need to decide which three cuisines deserve additional restaurant catalog investment across our 1,257 cleaned Tier-1 listings (480,255 total monthly orders; 382.0644 mean orders per restaurant). Picking by total orders alone favours crowded cuisines like North Indian (97,609 orders) rather than where each new restaurant earns healthy demand.

## Challenge
The raw extract arrived with 45 duplicate rows, 109 blank ratings, 14 impossible ratings, 13 prices above INR 3,000, 13 negative order counts, and 363 out-of-scope Tier-2 rows, all cleaned before analysis. Statistically, our test refutes the claim that Premium restaurants lead in volume: Mid-tier (INR 300-599) averages 433.1409 monthly orders versus 325.3695 for Premium (Welch one-tailed p = 0.0000). However, this is a single-month snapshot showing correlation, not causation--why Mid-tier outperforms Premium has cause unknown.

## Resolution
Invest first in **Biryani** (score 0.8050, mean orders 590.3534, best cell `Biryani | Mid` at 627.2469), followed conditionally by **South Indian** (0.3730) and **Mughlai** (0.2326). Only Biryani stays in the top three across all four weightings (demand, quality, headroom, and base), while the gap between third-place Mughlai and fourth-place Desserts (0.2063) is just 0.0263. **Caveat:** A shift toward rating-heavy priorities would replace South Indian and Mughlai with Desserts and Bakery, and actual incremental order lift from new onboarding has cause unknown until tested. **Next step:** Partner Onboarding Lead to launch a 20-restaurant pilot for `Biryani | Mid` and conditional smaller pilots for South Indian and Mughlai by **January 31, 2027**.
