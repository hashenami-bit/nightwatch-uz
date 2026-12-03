"""Q2 exactly as approved in proposal v3 (DECISIONS.md D022).

Q2 (exploratory): is the 18:00 dew-point gap linearly related to the overnight drop (18:00
temperature minus night minimum)? Approved method: Pearson correlation **after removing each
point's own mean** (so the answer is about nights at the same point, not about dry points being
different from humid points), on training nights only, H0: rho = 0, alpha = 0.05, with a 95%
moving-block bootstrap interval from blocks of 3 consecutive calendar nights that keep all points
of a night together and never cross a gap.

`final.pearson_q2` (frozen on 3 Dec) computed a plain pooled Pearson r instead. That number stays
in results/final/ unchanged; this module adds the approved one. Neither is used by any model.

Run:  uv run python -m nightwatch.q2 [--markdown docs/q2_within_point.md]   (needs DATABASE_URL)
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as sps

BLOCK = 3
N_BOOT = 10_000
ALPHA = 0.05
FROZEN_FILE = Path(__file__).resolve().parents[2] / "docs" / "frozen_config.json"


def within_point_r(df: pd.DataFrame) -> tuple[float, float, int]:
    """Pearson r of gap and drop after subtracting each point's mean; returns (r, p, df).

    The p-value uses n - 2 - (points - 1) degrees of freedom, because removing a mean per point
    uses up one degree of freedom per point beyond the first.
    """
    g = df["gap"] - df.groupby("location_id")["gap"].transform("mean")
    d = df["drop"] - df.groupby("location_id")["drop"].transform("mean")
    r = float(np.corrcoef(g, d)[0, 1])
    dof = len(df) - 2 - (df["location_id"].nunique() - 1)
    t = r * math.sqrt(dof / (1 - r * r))
    return r, float(2 * sps.t.sf(abs(t), dof)), dof


def night_blocks(dates) -> list[list[date]]:
    """All runs of 3 consecutive calendar nights; a block never crosses a missing night."""
    days = sorted(set(dates))
    return [days[i:i + BLOCK] for i in range(len(days) - BLOCK + 1)
            if days[i + BLOCK - 1] - days[i] == timedelta(days=BLOCK - 1)]


def block_interval(df: pd.DataFrame, n_boot: int = N_BOOT, seed: int = 0) -> dict:
    """95% percentile interval of the within-point r from resampled 3-night blocks."""
    nights = sorted(set(df["night_date"]))
    blocks = night_blocks(nights)
    out = {"n_blocks": len(blocks), "lo": None, "hi": None}
    if len(blocks) < 3:
        return out
    by_night = {n: df[df["night_date"] == n] for n in nights}
    rng = np.random.default_rng(seed)
    rs = []
    for _ in range(n_boot):
        picked = [n for i in rng.integers(0, len(blocks), size=math.ceil(len(nights) / BLOCK))
                  for n in blocks[i]][:len(nights)]
        rs.append(within_point_r(pd.concat([by_night[n] for n in picked]))[0])
    out["lo"], out["hi"] = (float(x) for x in np.quantile(rs, [ALPHA / 2, 1 - ALPHA / 2]))
    return out


def q2(df: pd.DataFrame, n_boot: int = N_BOOT) -> dict:
    """df: one row per location-night with location_id, night_date, gap and drop."""
    r, p, dof = within_point_r(df)
    pooled_r, pooled_p = sps.pearsonr(df["gap"], df["drop"])
    return {"n": len(df), "nights": df["night_date"].nunique(), "points": df["location_id"].nunique(),
            "r_within_point": r, "p_value": p, "dof": dof, **block_interval(df, n_boot),
            "r_pooled_as_in_final": float(pooled_r), "p_pooled": float(pooled_p)}


def training_frame(conn) -> pd.DataFrame:
    """The frozen training nights only (docs/frozen_config.json), as gap and drop per location-night."""
    from nightwatch import features
    training = {date.fromisoformat(d) for d in json.loads(FROZEN_FILE.read_text())["training_nights"]}
    table, _ = features.load(conn, "final")
    t = table[table["night_date"].isin(training)]
    return pd.DataFrame({"location_id": t["location_id"], "night_date": t["night_date"],
                         "gap": t["snap_dewpoint_gap_c"].astype(float),
                         "drop": (t["snap_temp_c"] - t[features.TARGET]).astype(float)})


def to_markdown(res: dict) -> str:
    return "\n".join([
        "# Q2 with the approved method (D022)", "",
        f"Training nights only: {res['nights']} nights, {res['points']} points, n = {res['n']} location-nights.", "",
        f"- Within-point Pearson r = {res['r_within_point']:.3f}, p = {res['p_value']:.2g} "
        f"(t test, {res['dof']} degrees of freedom).",
        f"- 95% moving-block bootstrap interval (3-night blocks, {res['n_blocks']} usable): "
        f"{res['lo']:.2f} to {res['hi']:.2f}.",
        f"- For comparison, the pooled r in results/final/: {res['r_pooled_as_in_final']:.3f}.", "",
        "Exploratory: the ten points of a night share its weather, so the p-value is a rough guide only. "
        "Correlation, not cause.", ""])


def main(argv=None) -> int:
    from nightwatch import db
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--markdown", type=Path, help="also write the result to this file")
    args = parser.parse_args(argv)
    dsn = db.dsn_from_env_or_secrets()
    if not dsn:
        print("Set DATABASE_URL first.", file=sys.stderr)
        return 2
    with db.connect(dsn) as conn:
        res = q2(training_frame(conn))
    text = to_markdown(res)
    print(text)
    if args.markdown:
        args.markdown.write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
