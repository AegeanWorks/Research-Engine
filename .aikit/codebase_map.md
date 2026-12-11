# Codebase Map & Symbol Catalog 🗺️

> **AUTO-GENERATED & VERIFIED BY `aikit update-kb`**
> This document catalogues source modules, types, and exported functions. See Map Coverage for any stack it does not index.

---

## 📊 Codebase Metrics
- **Total Python Modules**: `4`
- **Total Classes**: `1`
- **Total Top-Level Functions**: `15`
- **Total Class Methods**: `1`
- **Total Source Lines**: `407`

## 🧭 Map Coverage
- **Indexed**: python (`4` module(s))
- **Not indexed by this map**: rust (`54` file(s))

> Only Python symbols are catalogued. A language above is reported as not indexed, never as verified by this map.

---

## 📦 Modules & Exported Symbols

### [`research/endogenous-fructose/check_evidence.py`](research/endogenous-fructose/check_evidence.py)
> *Offline provenance kill test for the endogenous-fructose program.*

**Size**: `216` lines

**Functions:**
- `def normalize(value)`
- `def is_year(quantity)` - *A four-digit 19xx/20xx token is a publication year, not a measurement.*
- `def quantities_in(text)` - *Numeric tokens in an assertion, with thousands separators removed.*
- `def abstract_quantities(abstract)`
- `def load_fixture(path)`
- `def load_rows(db)`
- `def validate(claims, sources, fixture)`
- `def run_negative_control(claims, sources, fixture)`
- `def main()`

---

### [`research/endogenous-fructose/fetch_evidence.py`](research/endogenous-fructose/fetch_evidence.py)
> *Fetch the evidence fixture for the endogenous-fructose research program.*

**Size**: `158` lines

**Functions:**
- `def plain_text(value)`
- `def request_json(url)`
- `def batch_fetch(dois)`
- `def single_fetch(doi)`
- `def build_entry(record, requested_doi)`
- `def main()`

---

### [`tests/__init__.py`](tests/__init__.py)
> *Regression shield for the research engine.*

**Size**: `1` lines

---

### [`tests/test_projects_scan.py`](tests/test_projects_scan.py)
> *Every directory under projects/ is named in the project scan.*

**Size**: `32` lines

**Classes:**
- `class ProjectsScanCoverageTests`
  - Method `.test_every_top_level_and_archived_project_is_listed()`

---
