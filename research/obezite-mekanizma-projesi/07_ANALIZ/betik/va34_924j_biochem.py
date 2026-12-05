"""Audit one NHANES cycle's 924 proxy in an adult biochemistry-matched sample.

Counts are unweighted and do not reproduce the seven-cycle VA34 estimates.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def summarize(food, demo, bmx, bio) -> dict:
    """Join unique participants and count proxy-code overlaps after eligibility filters."""
    import pandas as pd
    import va34_diet_soda_reductive_stress as va34

    dietary = pd.concat([va34.siniflandir_kod924(food), va34.gunluk_diyet_agirliklari(food)], axis=1)
    participants = demo.merge(bmx, on="SEQN", validate="one_to_one")
    participants = participants.merge(bio, on="SEQN", validate="one_to_one")
    participants = participants.merge(dietary, left_on="SEQN", right_index=True, validate="one_to_one")
    required = ["BMXBMI", "LBXSUA", "LBXSGTSI", "KOD924_DUSUK_SEKER", "W_DIET",
                "RIAGENDR", "SDMVSTRA", "SDMVPSU"]
    sample = participants.loc[
        participants["RIDAGEYR"].between(20, 74) & participants["RIDEXPRG"].ne(1).fillna(True)
    ].dropna(subset=required)
    reliable = food.loc[food["DR1DRSTZ"].eq(1) & food["SEQN"].isin(sample["SEQN"])].copy()
    codes = pd.to_numeric(reliable["DR1IFDCD"], errors="coerce")
    sugar = pd.to_numeric(reliable["DR1ISUGR"], errors="coerce")
    selected = reliable.loc[codes.ge(92400000) & codes.lt(92500000) & sugar.ge(0) & sugar.lt(1)].copy()
    selected["food_code"] = codes.loc[selected.index]

    def people(code):
        return set(selected.loc[selected["food_code"].eq(code), "SEQN"])

    water = people(92410210)
    diet_cola = people(92410320)
    regular_cola = people(92410310)
    code_counts = selected.groupby("food_code")["SEQN"].nunique()
    codes_per_person = selected.groupby("SEQN")["food_code"].nunique()
    code_people = [{"code": int(code), "people": int(count)} for code, count in
                   sorted(code_counts.items(), key=lambda item: (-item[1], item[0]))]
    return {
        "eligible_people": int(len(sample)),
        "proxy_people": int(sample["KOD924_DUSUK_SEKER"].eq(1).sum()),
        "pregnancy_status_not_1_or_2": int((~sample["RIDEXPRG"].isin([1, 2])).sum()),
        "water_people": len(water),
        "diet_cola_people": len(diet_cola),
        "regular_cola_people": len(regular_cola),
        "water_and_diet_cola_people": len(water & diet_cola),
        "multiple_code_people": int(codes_per_person.gt(1).sum()),
        "code_people": code_people,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("food", "demo", "bmx", "bio"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    args = parser.parse_args()
    import pyreadstat

    columns = {
        "food": ["SEQN", "DR1DRSTZ", "DR1IFDCD", "DR1ISUGR", "WTDRD1"],
        "demo": ["SEQN", "RIDAGEYR", "RIDEXPRG", "RIAGENDR", "SDMVSTRA", "SDMVPSU"],
        "bmx": ["SEQN", "BMXBMI"],
        "bio": ["SEQN", "LBXSUA", "LBXSGTSI"],
    }
    frames, hashes = {}, {}
    for name, fields in columns.items():
        path = getattr(args, name)
        with path.open("rb") as handle:
            hashes[name] = hashlib.file_digest(handle, "sha256").hexdigest()
        frames[name], _ = pyreadstat.read_xport(str(path), usecols=fields)
    print(json.dumps({"input_sha256": hashes, "counts": summarize(**frames)}, indent=2))


if __name__ == "__main__":
    main()
