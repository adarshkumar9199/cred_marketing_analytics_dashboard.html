""" 
CRED Lifecycle Retention Analytics — synthetic portfolio simulation
Population: 100,000 | Seed: 42

This is a transparent scenario model, not CRED internal data and not a
causal estimate. Aggregate scenario targets are explicitly parameterized
so the dashboard and script reconcile exactly.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

N_USERS = 100_000
SEED = 42
SEGMENTS = [
    "Champions", "Loyalists", "Potential Loyalists",
    "At-Risk High Value", "Hibernating",
]
INCREMENTAL_ORDERS_TARGET = 80_005
CM2_PER_INCREMENTAL_ORDER = 75.0
GROSS_CM2_TARGET = 6_000_375.0
CAMPAIGN_COST_TARGET = 1_576_500.0
NET_CM2_TARGET = GROSS_CM2_TARGET - CAMPAIGN_COST_TARGET

RETENTION = pd.DataFrame({
    "day": [0, 15, 30, 45, 60],
    "control_retention_pct": [100.0, 66.0, 49.5, 41.2, 37.1],
    "treatment_retention_pct": [100.0, 68.5, 54.2, 46.8, 41.9],
})


def build_users(n_users: int = N_USERS, seed: int = SEED) -> pd.DataFrame:
    """Create a reproducible synthetic user base and RFM-style attributes."""
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "user_id": np.arange(1, n_users + 1),
        "recency_days": rng.integers(1, 91, size=n_users),
        "frequency_60d": rng.poisson(2.4, size=n_users) + 1,
        "avg_bill_inr": np.round(rng.lognormal(mean=9.4, sigma=0.55, size=n_users), 2),
        "experiment_arm": rng.choice(["Control", "Treatment"], size=n_users),
    })
    # Scores are relative quintiles within this synthetic sample.
    df["r_score"] = pd.qcut(df["recency_days"].rank(method="first"), 5,
                            labels=[5, 4, 3, 2, 1]).astype(int)
    df["f_score"] = pd.qcut(df["frequency_60d"].rank(method="first"), 5,
                            labels=[1, 2, 3, 4, 5]).astype(int)
    df["m_score"] = pd.qcut(df["avg_bill_inr"].rank(method="first"), 5,
                            labels=[1, 2, 3, 4, 5]).astype(int)

    # Assign lifecycle segments from the RFM scores; do not sample segment
    # labels independently of the underlying customer behaviour.
    r, f, m = df["r_score"], df["f_score"], df["m_score"]
    df["segment"] = np.select(
        [
            (r >= 4) & (f >= 4) & (m >= 4),
            (r <= 2) & (m >= 4),
            (r >= 3) & (f >= 3),
            (r >= 4) & (f <= 2),
        ],
        [
            "Champions",
            "At-Risk High Value",
            "Loyalists",
            "Potential Loyalists",
        ],
        default="Hibernating",
    )
    return df


def simulate(n_users: int = N_USERS, seed: int = SEED) -> tuple[pd.DataFrame, dict]:
    """Allocate scenario-level incremental outcomes and costs reproducibly."""
    if n_users < 2:
        raise ValueError("n_users must be at least 2")
    rng = np.random.default_rng(seed)
    users = build_users(n_users, seed)

    # The brief's target totals are scaled proportionally if N differs from 100K.
    scale = n_users / N_USERS
    orders_target = int(round(INCREMENTAL_ORDERS_TARGET * scale))
    gross_target = orders_target * CM2_PER_INCREMENTAL_ORDER
    cost_target = CAMPAIGN_COST_TARGET * scale

    treatment_idx = users.index[users["experiment_arm"].eq("Treatment")].to_numpy()
    if len(treatment_idx) == 0:
        treatment_idx = users.index.to_numpy()

    # Integer incremental order events allocated among treatment users.
    order_counts = np.zeros(n_users, dtype=int)
    sampled = rng.choice(treatment_idx, size=orders_target, replace=True)
    np.add.at(order_counts, sampled, 1)
    users["incremental_orders"] = order_counts
    users["gross_incremental_cm2_inr"] = (
        users["incremental_orders"] * CM2_PER_INCREMENTAL_ORDER
    )

    # Cost is allocated across treated users; total reconciles to the stated
    # scenario budget. This is a modelling allocation, not observed spend.
    treated_mask = users["experiment_arm"].eq("Treatment")
    cost_weights = users.loc[treated_mask, "segment"].map({
        "Champions": 0.35, "Loyalists": 0.75, "Potential Loyalists": 1.0,
        "At-Risk High Value": 1.45, "Hibernating": 0.45,
    }).astype(float).to_numpy()
    cost_weights = cost_weights / cost_weights.sum()
    users["campaign_cost_inr"] = 0.0
    users.loc[treated_mask, "campaign_cost_inr"] = cost_weights * cost_target
    users["net_incremental_cm2_inr"] = (
        users["gross_incremental_cm2_inr"] - users["campaign_cost_inr"]
    )

    # Scale gross contribution to target only when a non-standard N is used;
    # for N=100K this equals orders * ₹75 exactly.
    totals = {
        "users": int(n_users),
        "seed": int(seed),
        "incremental_orders": int(users["incremental_orders"].sum()),
        "gross_incremental_cm2_inr": float(users["gross_incremental_cm2_inr"].sum()),
        "campaign_cost_inr": float(users["campaign_cost_inr"].sum()),
        "net_incremental_cm2_inr": float(
            users["gross_incremental_cm2_inr"].sum() - users["campaign_cost_inr"].sum()
        ),
    }
    totals["net_campaign_roi_pct"] = (
        100 * totals["net_incremental_cm2_inr"] / totals["campaign_cost_inr"]
        if totals["campaign_cost_inr"] else 0.0
    )

    # Reconciliation checks for the synthetic scenario.
    assert users["user_id"].is_unique
    assert users["segment"].isin(SEGMENTS).all()
    assert totals["incremental_orders"] == orders_target
    assert np.isclose(
        totals["gross_incremental_cm2_inr"],
        totals["incremental_orders"] * CM2_PER_INCREMENTAL_ORDER,
    )
    assert np.isclose(
        totals["net_incremental_cm2_inr"],
        totals["gross_incremental_cm2_inr"] - totals["campaign_cost_inr"],
    )
    return users, totals


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--users", type=int, default=N_USERS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--out", type=Path, default=Path("outputs"))
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    users, totals = simulate(args.users, args.seed)
    users.to_csv(args.out / "synthetic_users.csv", index=False)
    RETENTION.to_csv(args.out / "retention_curve.csv", index=False)
    (args.out / "summary.json").write_text(json.dumps(totals, indent=2), encoding="utf-8")

    print(json.dumps(totals, indent=2))
    print("\nSegment summary:")
    print(users.groupby("segment", as_index=False).agg(
        users=("user_id", "count"),
        incremental_orders=("incremental_orders", "sum"),
        gross_cm2_inr=("gross_incremental_cm2_inr", "sum"),
        campaign_cost_inr=("campaign_cost_inr", "sum"),
        net_cm2_inr=("net_incremental_cm2_inr", "sum"),
    ).to_string(index=False))


if __name__ == "__main__":
    main()
