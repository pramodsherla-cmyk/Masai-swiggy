# Grounded Run 1 (`agent/run_1.md`)

**Prompt:** Agent Specification + Grounding Pack + same investment question.

## Summary of Grounded Output
1. **Biryani** (score `0.8050`, mean monthly orders `590.3534`, best cell `Biryani | Mid` at `627.2469`) -- Invest first (High confidence; only pick stable across all four weightings).
2. **South Indian** (score `0.3730`) -- Conditional investment / pilot (Medium confidence; appears in base and demand-heavy).
3. **Mughlai** (score `0.2326`) -- Conditional investment / pilot (Low-Medium confidence; appears in base and headroom-heavy; narrow gap above 4th-place Desserts at `0.2063`).

## Supporting Numbers Cited
- Cleaned Tier-1 listings: `1,257`; total monthly orders: `480,255`; mean monthly orders: `382.0644`; mean rating: `4.0872`.
- Top total orders: North Indian (`97,609`); top mean orders: Biryani (`590.3534`).
- Mid-tier (`INR 300-599`): `433.1409` vs Premium: `325.3695` (statistically significant one-tailed Welch test).
- Weightings: Demand-heavy (`Biryani, North Indian, South Indian`), Quality-heavy (`Desserts, Bakery, Biryani`), Headroom-heavy (`Biryani, Mughlai, Bakery`).
- Explicitly noted: correlation does not prove causation ('cause unknown').
