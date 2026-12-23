import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(val):
    s = str(val).strip().lower()
    return CITY_SYNONYMS.get(s, s.title())


def clean_cuisine(val):
    s = str(val).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_chain(val):
    s = str(val).strip().lower()
    return 1 if s in ("yes", "y") else 0


def assign_price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def run_part_a():
    raw = load_csv("data/restaurants_raw.csv")
    raw_rows = len(raw)

    fingerprint_lines = [
        f"restaurants_raw.csv rows = {raw_rows}",
        f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}",
        f"sum of price_for_two = {int(raw['price_for_two'].sum())}",
    ]

    df = drop_exact_duplicates(raw).copy()
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())
    distinct_city_before = count_distinct(df["city"])
    distinct_cuisine_before = count_distinct(df["cuisine"])
    invalid_is_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())

    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    median_valid_rating = float(df.loc[df["rating"] <= 5, "rating"].median())
    median_valid_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    median_valid_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())

    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    mean_rating_observed = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    tier1_df = df[df["city"].isin(TIER1)].copy()
    tier1_rows = len(tier1_df)
    tier2_rows_excluded = rows_after_dedupe - tier1_rows

    tier1_df["price_tier"] = tier1_df["price_for_two"].map(assign_price_tier)

    results = [
        ("raw_rows", raw_rows),
        ("duplicate_rows", duplicate_rows),
        ("rows_after_dedupe", rows_after_dedupe),
        ("blank_rating", blank_rating),
        ("impossible_rating", impossible_rating),
        ("impossible_price", impossible_price),
        ("negative_orders", negative_orders),
        ("distinct_city_spellings_before", distinct_city_before),
        ("distinct_cuisine_spellings_before", distinct_cuisine_before),
        ("distinct_city_after", distinct_city_after),
        ("distinct_cuisine_after", distinct_cuisine_after),
        ("median_valid_rating", median_valid_rating),
        ("median_valid_price", median_valid_price),
        ("median_valid_orders", median_valid_orders),
        ("mean_rating_observed", mean_rating_observed),
        ("tier1_rows", tier1_rows),
        ("tier2_rows_excluded", tier2_rows_excluded),
        ("chain_restaurants", int(tier1_df["is_chain"].sum())),
        ("tier_Budget", int((tier1_df["price_tier"] == "Budget").sum())),
        ("tier_Mid", int((tier1_df["price_tier"] == "Mid").sum())),
        ("tier_Premium", int((tier1_df["price_tier"] == "Premium").sum())),
        ("tier_Luxe", int((tier1_df["price_tier"] == "Luxe").sum())),
        ("total_monthly_orders", int(tier1_df["monthly_orders"].sum())),
        ("mean_monthly_orders", float(tier1_df["monthly_orders"].mean())),
        ("mean_rating_clean", float(tier1_df["rating"].mean())),
    ]

    return tier1_df, fingerprint_lines, results, invalid_is_chain


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, fingerprint_lines, results, invalid_is_chain = run_part_a()

    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint_lines) + "\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for k, v in results:
            f.write(f"{k} = {fmt(v)}\n")

    print("Part A complete. Invalid is_chain count (for data_dictionary.md):", invalid_is_chain)
