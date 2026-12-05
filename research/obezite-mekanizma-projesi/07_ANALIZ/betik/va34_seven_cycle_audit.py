"""Reproduce the exploratory VA34 audit from 28 local NHANES XPT files.

Counts are unweighted; coefficients are not survey-design inference or causal effects.
The reconstructed table is not the historical project dataset.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat
import va34_diet_soda_reductive_stress as va34


def input_paths(root: Path) -> dict[str, Path]:
    paths = {f"{name}_{cycle}": root / f"{name}_{cycle}.xpt"
             for cycle in "DEFGHIJ" for name in ("DEMO", "BMX", "BIOPRO", "DR1IFF")}
    missing = [path.name for path in paths.values() if not path.is_file()]
    if missing:
        raise ValueError("Why: missing XPT files: " + ", ".join(missing) + ". Fix: supply all 28 files.")
    return paths


def cycle_counts(sample: pd.DataFrame) -> dict:
    return {str(cycle): {"eligible": len(group), "positive": int(group.KOD924_DUSUK_SEKER.eq(1).sum())}
            for cycle, group in sample.groupby("DONGU")}


def egfr_sample(sample: pd.DataFrame) -> pd.DataFrame:
    creatinine = pd.to_numeric(sample.KREATININ, errors="coerce")
    result = sample.loc[creatinine.gt(0) & np.isfinite(creatinine)].copy()
    scr = creatinine.loc[result.index]
    k = np.where(result.KADIN.eq(1), 0.7, 0.9)
    a = np.where(result.KADIN.eq(1), -0.241, -0.302)
    result["EGFR"] = (142 * np.minimum(scr / k, 1) ** a * np.maximum(scr / k, 1) ** -1.2
                      * 0.9938 ** result.YAS * np.where(result.KADIN.eq(1), 1.012, 1.0))
    return result


def audit(root: Path) -> dict:
    paths = input_paths(root)
    hashes = {}
    for name, path in paths.items():
        with path.open("rb") as handle:
            hashes[name] = hashlib.file_digest(handle, "sha256").hexdigest()
    rename = {"RIDAGEYR": "YAS", "RIDEXPRG": "GEBE", "RIAGENDR": "CINSIYET",
              "SDMVSTRA": "TABAKA", "SDMVPSU": "PSU", "BMXBMI": "BMI"}
    frames, creatinine_frames = [], []
    for cycle, year in zip("DEFGHIJ", range(2005, 2019, 2)):
        demo, _ = pyreadstat.read_xport(str(paths[f"DEMO_{cycle}"]),
            usecols=["SEQN", "RIDAGEYR", "RIDEXPRG", "RIAGENDR", "SDMVSTRA", "SDMVPSU"])
        bmx, _ = pyreadstat.read_xport(str(paths[f"BMX_{cycle}"]), usecols=["SEQN", "BMXBMI"])
        frame = demo.merge(bmx, on="SEQN", how="left", validate="one_to_one").rename(columns=rename)
        frame["DONGU"] = f"{year}-{year + 1}"
        frames.append(frame)
        try:
            creatinine, _ = pyreadstat.read_xport(str(paths[f"BIOPRO_{cycle}"]), usecols=["SEQN", "LBXSCR"])
        except UnicodeDecodeError:
            creatinine, _ = pyreadstat.read_xport(str(paths[f"BIOPRO_{cycle}"]),
                                                  usecols=["SEQN", "LBXSCR"], encoding="latin1")
        creatinine_frames.append(creatinine.rename(columns={"LBXSCR": "KREATININ"}))
    combined = pd.concat(frames, ignore_index=True)
    previous_root = va34.HAM
    try:
        va34.HAM = root
        dietary = va34.gunluk_kod924()
        biochemistry = va34.biyokimya_yukle()
    finally:
        va34.HAM = previous_root
    combined["KOD924_DUSUK_SEKER"] = combined.SEQN.map(dietary.KOD924_DUSUK_SEKER)
    combined["W_DIET"] = combined.SEQN.map(dietary.W_DIET)
    combined = combined.dropna(subset=["KOD924_DUSUK_SEKER", "W_DIET"])
    joined = combined.merge(biochemistry, on="SEQN", validate="one_to_one")
    sample = va34.yedi_donem_sec(va34.orneklem_hazirla(joined))
    x = va34.sm.add_constant(sample[["KOD924_DUSUK_SEKER", "BMI", "YAS", "KADIN"]])
    outcomes = {"uric_acid": sample.LBXSUA, "log_ggt": np.log(sample.LBXSGTSI.clip(lower=1))}
    coefficients = {name: float(va34.sm.WLS(y, x, weights=sample.W_DIET).fit().params["KOD924_DUSUK_SEKER"])
                    for name, y in outcomes.items()}
    renal = egfr_sample(sample.merge(pd.concat(creatinine_frames, ignore_index=True), on="SEQN", validate="one_to_one"))
    renal_outcomes = {"uric_acid": renal.LBXSUA, "log_ggt": np.log(renal.LBXSGTSI.clip(lower=1))}
    renal_coefficients = {}
    for name, outcome in renal_outcomes.items():
        renal_coefficients[name] = {}
        for label, covariates in (("without_egfr", ["KOD924_DUSUK_SEKER", "BMI", "YAS", "KADIN"]),
                                  ("with_egfr", ["KOD924_DUSUK_SEKER", "BMI", "EGFR", "YAS", "KADIN"])):
            design = va34.sm.add_constant(renal[covariates])
            renal_coefficients[name][label] = float(va34.sm.WLS(outcome, design, weights=renal.W_DIET)
                                                     .fit().params["KOD924_DUSUK_SEKER"])
    return {"input_sha256": hashes, "counts": cycle_counts(sample), "exploratory_coefficients": coefficients,
            "egfr_counts": cycle_counts(renal), "egfr_same_sample_coefficients": renal_coefficients}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing DEMO/BMX/BIOPRO/DR1IFF_D–J.xpt")
    args = parser.parse_args()
    print(json.dumps(audit(args.directory), indent=2))


if __name__ == "__main__":
    main()
