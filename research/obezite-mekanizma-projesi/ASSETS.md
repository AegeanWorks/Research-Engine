# Data and Asset Manifest

The tables in `07_ANALIZ/cikti/` and `09_SENTEZ/` are analysis outputs and catalogs produced by this
project, offered under ASL-1.1 as Project Data. They are derived from the NHANES public-use files of
the U.S. National Center for Health Statistics, which are public domain and are not redistributed
here. No row-level respondent record is stored (no `SEQN`), so the outputs hold no personal data.
No model weights ship.

| Path or pattern | Type | Rights holder | License | Personal data | Notes |
|---|---|---|---|---|---|
| `07_ANALIZ/cikti/*.csv` | analysis outputs and NHANES file catalogs | AegeanWorks | ASL-1.1 | no | derived from public-domain NHANES |
| `09_SENTEZ/` | generated synthesis tables | AegeanWorks | ASL-1.1 | no | `08_ARACLAR/sentez_uret.py` |
| NHANES `.xpt` source files | third-party dataset | NCHS (U.S. CDC) | public domain | de-identified | downloaded locally, not tracked |
