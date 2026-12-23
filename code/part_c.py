import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt
from part_b import build_part_b


def build_part_c():
    cuisine_table, _, _, _ = build_part_b()
    df = cuisine_table.copy()

    z_orders = (df["mean_orders"] - df["mean_orders"].mean()) / df["mean_orders"].std()
    z_rating = (df["mean_rating"] - df["mean_rating"].mean()) / df["mean_rating"].std()
    z_rest = (df["restaurants"] - df["restaurants"].mean()) / df["restaurants"].std()

    scores = pd.DataFrame({
        "z_mean_orders": z_orders,
        "z_mean_rating": z_rating,
        "z_restaurants": z_rest,
    })
    scores["score"] = 0.50 * z_orders + 0.30 * z_rating - 0.20 * z_rest
    scores = scores.sort_values(by="score", ascending=False)

    base_top3 = list(scores.index[:3])

    alt_weights = {
        "demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40),
    }
    alt_top3 = {}
    for name, (wo, wr, wn) in alt_weights.items():
        s = wo * z_orders + wr * z_rating + wn * z_rest
        alt_top3[name] = list(s.sort_values(ascending=False).index[:3])

    stable = [
        c for c in base_top3
        if all(c in alt_top3[k] for k in alt_weights)
    ]

    results = [
        ("pick_1", base_top3[0]),
        ("pick_2", base_top3[1]),
        ("pick_3", base_top3[2]),
        ("pick_1_score", float(scores.loc[base_top3[0], "score"])),
        ("pick_2_score", float(scores.loc[base_top3[1], "score"])),
        ("pick_3_score", float(scores.loc[base_top3[2], "score"])),
        ("top3_demand", "; ".join(alt_top3["demand"])),
        ("top3_quality", "; ".join(alt_top3["quality"])),
        ("top3_headroom", "; ".join(alt_top3["headroom"])),
        ("stable_in_all_four", "; ".join(stable) if stable else "none"),
        ("count_stable_in_all_four", int(len(stable))),
    ]
    return scores, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    scores, results = build_part_c()
    scores.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")
    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")
    print("Part C complete. Files written to outputs/.")
