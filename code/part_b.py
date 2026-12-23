import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import run_part_a


def build_part_b():
    tier1_df, _, _, _ = run_part_a()

    # 1. Cuisine table
    c_grp = tier1_df.groupby("cuisine")
    cuisine_table = pd.DataFrame({
        "restaurants": c_grp["restaurant_id"].count(),
        "total_orders": c_grp["monthly_orders"].sum(),
        "mean_orders": c_grp["monthly_orders"].mean(),
        "mean_rating": c_grp["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    # 2. Price tier table
    t_grp = tier1_df.groupby("price_tier")
    tier_table = pd.DataFrame({
        "restaurants": t_grp["restaurant_id"].count(),
        "total_orders": t_grp["monthly_orders"].sum(),
        "mean_orders": t_grp["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    # 3. Cuisine + Price tier cell table
    tier1_df = tier1_df.copy()
    tier1_df["cell"] = tier1_df["cuisine"] + " | " + tier1_df["price_tier"]
    cell_grp = tier1_df.groupby("cell")
    cell_table = pd.DataFrame({
        "restaurants": cell_grp["restaurant_id"].count(),
        "mean_orders": cell_grp["monthly_orders"].mean(),
    })
    cell_table = cell_table[cell_table["restaurants"] >= 10].sort_values(
        by="mean_orders", ascending=False
    )

    # Top cuisine by total vs mean orders
    top_cuisine_total = cuisine_table.index[0]
    top_cuisine_total_orders = float(cuisine_table.loc[top_cuisine_total, "total_orders"])

    cuisine_by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)
    top_cuisine_mean = cuisine_by_mean.index[0]
    top_cuisine_mean_orders = float(cuisine_by_mean.loc[top_cuisine_mean, "mean_orders"])

    # Top price tier & best cell
    top_price_tier = tier_table.index[0]
    best_cell = cell_table.index[0]
    best_cell_mean_orders = float(cell_table.loc[best_cell, "mean_orders"])

    # Test 1: Premium (a) vs Mid (b), H1: mean(Premium) < mean(Mid)
    prem_orders = tier1_df.loc[tier1_df["price_tier"] == "Premium", "monthly_orders"]
    mid_orders = tier1_df.loc[tier1_df["price_tier"] == "Mid", "monthly_orders"]
    t1_ma, t1_mb, t1_t, t1_df, t1_p = welch_test(prem_orders, mid_orders)
    t1_reject = t1_p < 0.05

    # Test 2: Pizza (a) vs Mughlai (b), H1: mean(Pizza) < mean(Mughlai)
    pizza_orders = tier1_df.loc[tier1_df["cuisine"] == "Pizza", "monthly_orders"]
    mughlai_orders = tier1_df.loc[tier1_df["cuisine"] == "Mughlai", "monthly_orders"]
    t2_ma, t2_mb, t2_t, t2_df, t2_p = welch_test(pizza_orders, mughlai_orders)
    t2_reject = t2_p < 0.05

    results = [
        ("top_cuisine_by_total_orders", top_cuisine_total),
        ("top_cuisine_total_orders", int(top_cuisine_total_orders)),
        ("top_cuisine_by_mean_orders", top_cuisine_mean),
        ("top_cuisine_mean_orders", float(top_cuisine_mean_orders)),
        ("top_price_tier_by_mean_orders", top_price_tier),
        ("mean_orders_Budget", float(tier_table.loc["Budget", "mean_orders"])),
        ("mean_orders_Mid", float(tier_table.loc["Mid", "mean_orders"])),
        ("mean_orders_Premium", float(tier_table.loc["Premium", "mean_orders"])),
        ("mean_orders_Luxe", float(tier_table.loc["Luxe", "mean_orders"])),
        ("cells_with_10_or_more", int(len(cell_table))),
        ("best_cell", best_cell),
        ("best_cell_mean_orders", best_cell_mean_orders),
        ("test1_mean_a", float(t1_ma)),
        ("test1_mean_b", float(t1_mb)),
        ("test1_t", float(t1_t)),
        ("test1_df", float(t1_df)),
        ("test1_p_one_tail", float(t1_p)),
        ("test1_reject_h0", t1_reject),
        ("test2_mean_a", float(t2_ma)),
        ("test2_mean_b", float(t2_mb)),
        ("test2_t", float(t2_t)),
        ("test2_df", float(t2_df)),
        ("test2_p_one_tail", float(t2_p)),
        ("test2_reject_h0", t2_reject),
    ]

    return cuisine_table, tier_table, cell_table, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    cuisine_table, tier_table, cell_table, results = build_part_b()

    cuisine_table.to_csv(
        "outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f"
    )
    tier_table.to_csv(
        "outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f"
    )
    cell_table.to_csv(
        "outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f"
    )

    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Part B complete. Files written to outputs/.")
