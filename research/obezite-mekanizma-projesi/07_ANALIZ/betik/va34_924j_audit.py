"""Count overlapping 924 proxy records in an NHANES day-one XPT file.

The unweighted counts describe reliable respondents with individual-food records,
not population prevalence or the VA34 biochemistry analysis sample.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

def summarize(frame: pd.DataFrame) -> dict:
    """Count unique people with reliable day-one records and selected codes."""
    import pandas as pd

    rows = frame.loc[frame["DR1DRSTZ"].eq(1) & frame["SEQN"].notna()].copy()
    codes = pd.to_numeric(rows["DR1IFDCD"], errors="coerce")
    sugars = pd.to_numeric(rows["DR1ISUGR"], errors="coerce")
    selected = codes.ge(92400000) & codes.lt(92500000) & sugars.ge(0) & sugars.lt(1)
    selected_rows = rows.loc[selected].copy()
    selected_rows["food_code"] = codes.loc[selected]

    def people(code):
        return set(selected_rows.loc[selected_rows["food_code"].eq(code), "SEQN"])

    water = people(92410210)
    diet_cola = people(92410320)
    regular_cola = people(92410310)
    return {
        "reliable_people_with_food_records": int(rows["SEQN"].nunique()),
        "proxy_people": int(selected_rows["SEQN"].nunique()),
        "water_people": len(water),
        "diet_cola_people": len(diet_cola),
        "regular_cola_people": len(regular_cola),
        "water_and_diet_cola_people": len(water & diet_cola),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xpt", type=Path, help="CDC DR1IFF day-one XPT file")
    args = parser.parse_args()
    import pyreadstat

    with args.xpt.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    frame, _ = pyreadstat.read_xport(
        str(args.xpt), usecols=["SEQN", "DR1DRSTZ", "DR1IFDCD", "DR1ISUGR"]
    )
    print(json.dumps({"input_sha256": digest, "counts": summarize(frame)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
