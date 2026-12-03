"""Q2 with the approved within-point method (D022). All data is made up."""
from datetime import date, timedelta

import numpy as np
import pandas as pd

from nightwatch import q2

DAYS = [date(2026, 11, 12) + timedelta(days=i) for i in range(16)]
DAYS = [d for d in DAYS if d not in (date(2026, 11, 20), date(2026, 11, 21))]   # a 2-night gap


def frame(slope_within: float, seed: int = 0) -> pd.DataFrame:
    """Dry points drop more on average; inside a point the gap moves the drop by slope_within."""
    rng = np.random.default_rng(seed)
    rows = []
    for loc in range(1, 11):
        base_gap, base_drop = 2 + loc, 2 + loc                 # between-point pattern only
        for d in DAYS:
            g = rng.normal(0, 1)
            rows.append({"location_id": loc, "night_date": d, "gap": base_gap + g,
                         "drop": base_drop + slope_within * g + rng.normal(0, 1)})
    return pd.DataFrame(rows)


def test_between_point_differences_do_not_count_as_a_link():
    res = q2.q2(frame(slope_within=0.0), n_boot=200)
    assert res["r_pooled_as_in_final"] > 0.8          # pooled r is fooled by the point means
    assert abs(res["r_within_point"]) < 0.2 and res["p_value"] > 0.05
    assert res["dof"] == len(DAYS) * 10 - 2 - 9


def test_a_real_within_point_link_is_found_with_an_interval():
    res = q2.q2(frame(slope_within=1.0), n_boot=300)
    assert res["r_within_point"] > 0.5 and res["p_value"] < 0.001
    assert res["lo"] < res["r_within_point"] < res["hi"]
    assert q2.q2(frame(slope_within=1.0), n_boot=300)["lo"] == res["lo"]     # same seed, same answer


def test_blocks_are_three_consecutive_nights_and_never_cross_a_gap():
    blocks = q2.night_blocks(DAYS)
    assert all(b[2] - b[0] == timedelta(days=2) for b in blocks)
    assert not any(date(2026, 11, 19) in b and date(2026, 11, 22) in b for b in blocks)
    assert len(blocks) == (8 - 2) + (6 - 2)              # 12-19 Nov and 22-27 Nov


def test_too_few_blocks_gives_no_interval():
    short = frame(0.5)[lambda f: f["night_date"].isin(DAYS[:4])]
    out = q2.block_interval(short, n_boot=50)
    assert out["n_blocks"] == 2 and out["lo"] is None
