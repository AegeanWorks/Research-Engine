"""Audit VA17D's unweighted consumer-conditional code ranking for two cycles.

An absent code is filled with zero to reproduce the historical ranking; its
zero count must not be interpreted as an observed consumer mean or population change.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat


def summarize(data: pd.DataFrame, reliable: bool) -> list[dict]:
    rows = data.loc[data.DR1DRSTZ.eq(1)] if reliable else data
    rows = rows.dropna(subset=["DR1IFDCD", "DR1INIAC"])
    people = rows.groupby(["YIL", "SEQN", "DR1IFDCD"])["DR1INIAC"].sum().reset_index()
    grouped = people.groupby(["YIL", "DR1IFDCD"])
    means = grouped.DR1INIAC.mean().unstack(fill_value=0).reindex([2005, 2017], fill_value=0)
    counts = grouped.SEQN.nunique().unstack(fill_value=0).reindex([2005, 2017], fill_value=0)
    delta = means.loc[2017] - means.loc[2005]
    return [{"code": int(code), "delta_mg": float(value), "n_2005": int(counts.loc[2005, code]),
             "n_2017": int(counts.loc[2017, code])}
            for code, value in delta.sort_values(ascending=False).head(15).items()]


def selected_code(data: pd.DataFrame, code: int) -> dict:
    reliable = data.loc[data.DR1DRSTZ.eq(1) & data.SEQN.notna()]
    rows = reliable.loc[reliable.DR1IFDCD.eq(code)].copy()
    rows["DR1INIAC"] = pd.to_numeric(rows.DR1INIAC, errors="coerce")
    group = rows.groupby("SEQN").DR1INIAC
    totals = group.sum(min_count=1).where(group.count().eq(group.size()))
    return {"reliable_people": int(reliable.SEQN.nunique()), "reporting_people": int(len(totals)),
            "incomplete_people": int(totals.isna().sum()),
            "complete_people_mean_mg": float(totals.mean()) if totals.notna().any() else None}


def grams_summary(data: pd.DataFrame, code: int) -> dict:
    rows = data.loc[data.DR1DRSTZ.eq(1) & data.SEQN.notna() & data.DR1IFDCD.eq(code)].copy()
    for column in ("DR1IGRMS", "DR1INIAC"):
        rows[column] = pd.to_numeric(rows[column], errors="coerce")
    rows["valid"] = (np.isfinite(rows.DR1IGRMS) & rows.DR1IGRMS.gt(0) &
                     np.isfinite(rows.DR1INIAC) & rows.DR1INIAC.ge(0))
    valid_people = rows.groupby("SEQN").valid.all()
    valid = rows.loc[rows.SEQN.isin(valid_people[valid_people].index)]
    totals = valid.groupby("SEQN")[["DR1IGRMS", "DR1INIAC"]].sum()
    return {"complete_people": int(len(totals)), "incomplete_people": int((~valid_people).sum()),
            "mean_grams": float(totals.DR1IGRMS.mean()) if len(totals) else None,
            "mean_niacin_mg": float(totals.DR1INIAC.mean()) if len(totals) else None,
            "mg_per_100g": float(100 * totals.DR1INIAC.sum() / totals.DR1IGRMS.sum()) if len(totals) else None}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("d", type=Path, help="CDC DR1IFF_D XPT file")
    parser.add_argument("j", type=Path, help="CDC DR1IFF_J XPT file")
    args = parser.parse_args()
    frames, hashes = [], {}
    for year, path in ((2005, args.d), (2017, args.j)):
        with path.open("rb") as handle:
            hashes[str(year)] = hashlib.file_digest(handle, "sha256").hexdigest()
        frame, _ = pyreadstat.read_xport(str(path), usecols=["SEQN", "DR1IFDCD", "DR1INIAC", "DR1DRSTZ", "DR1IGRMS"])
        frame["YIL"] = year
        frames.append(frame)
    data = pd.concat(frames, ignore_index=True)
    print(json.dumps({"input_sha256": hashes, "all": summarize(data, False),
                      "reliable": summarize(data, True),
                      "red_bull_codes": {"2005": selected_code(frames[0], 92650000),
                                         "2017": selected_code(frames[1], 95310600)},
                      "red_bull_grams": {"2005": grams_summary(frames[0], 92650000),
                                         "2017": grams_summary(frames[1], 95310600)}}, indent=2))


if __name__ == "__main__":
    main()
