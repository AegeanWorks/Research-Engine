"""
GENETİK KAYNAK YOKLAMASI — hangi uç nokta programla çekilebiliyor?

AMAÇ: Projenin mekanizma adaylarının (VA-25'te ifadesi kontrol edilen ~55 gen)
İNSAN GENETİĞİNDE karşılığı var mı? İfade "orada mı" sorusuydu; genetik
"varyasyonu fenotipi değiştiriyor mu" sorusudur — nedensellik yönü taşır.

Tahmin etmeden deniyoruz (INDEX §4.1 dersi).
"""
from __future__ import annotations

import json

import pandas as pd
import requests

import nhanes as nh

UA = {"User-Agent": nh.UA, "Accept": "application/json"}

ADAYLAR = [
    # ---- GWAS Catalog (EBI) ----
    ("GWAS Cat · gen ilişkileri (FTO)",
     "https://www.ebi.ac.uk/gwas/rest/api/genes/FTO/associations?size=2"),
    ("GWAS Cat · efo trait arama (BMI)",
     "https://www.ebi.ac.uk/gwas/rest/api/efoTraits/search/findByTrait?trait=body%20mass%20index"),
    ("GWAS Cat · study arama",
     "https://www.ebi.ac.uk/gwas/rest/api/studies/search/findByEfoTrait?efoTrait=EFO_0004340&size=2"),
    # ---- Open Targets Platform (GraphQL) ----
    ("OpenTargets · GraphQL ping", "https://api.platform.opentargets.org/api/v4/graphql"),
    # ---- Ensembl ----
    ("Ensembl · gen ara (NNMT)",
     "https://rest.ensembl.org/lookup/symbol/homo_sapiens/NNMT?content-type=application/json"),
    # ---- gnomAD ----
    ("gnomAD · GraphQL ping", "https://gnomad.broadinstitute.org/api"),
    # ---- MyGene ----
    ("MyGene · toplu sorgu", "https://mygene.info/v3/query?q=symbol:NNMT&species=human"),
    # ---- ClinVar / NCBI ----
    ("NCBI eutils · ClinVar",
     "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=MC4R&retmode=json&retmax=2"),
    # ---- GIANT / özet istatistik ----
    ("GIANT BMI özet ist. (dizin)",
     "https://portals.broadinstitute.org/collaboration/giant/index.php/GIANT_consortium_data_files"),
]


def yokla(ad: str, url: str) -> dict:
    try:
        if "graphql" in url or url.endswith("/api"):
            sorgu = {"query": "{ meta { name apiVersion { x y z } } }"}
            r = requests.post(url, json=sorgu, headers=UA, timeout=60)
        else:
            r = requests.get(url, headers=UA, timeout=60)
        ilk = r.content[:160]
        tip = ("JSON" if ilk[:1] in (b"{", b"[")
               else "HTML (veri değil)" if b"<html" in ilk[:200].lower()
               else "metin")
        return {"kaynak": ad, "url": url, "http": r.status_code, "tip": tip,
                "ilk": ilk.decode("utf-8", "replace").replace("\n", " ")[:100]}
    except Exception as e:
        return {"kaynak": ad, "url": url, "http": 0, "tip": "HATA",
                "ilk": f"{type(e).__name__}: {str(e)[:70]}"}


def main():
    print("=" * 112); print("GENETİK KAYNAK YOKLAMASI"); print("=" * 112)
    satir = []
    for ad, url in ADAYLAR:
        s = yokla(ad, url); satir.append(s)
        ok = s["http"] == 200 and s["tip"] == "JSON"
        print(f"  {'✓' if ok else '✗'} {ad:34s} HTTP {s['http']:3}  {s['tip']:17s} {s['ilk'][:52]}")

    # Open Targets'ta gerçek bir sorgu dene
    print("\n" + "=" * 112)
    print("Open Targets — gerçek sorgu denemesi (NNMT × obezite)")
    print("=" * 112)
    q = """
    query($gen: String!) {
      search(queryString: $gen, entityNames: ["target"]) {
        hits { id name entity }
      }
    }"""
    try:
        r = requests.post("https://api.platform.opentargets.org/api/v4/graphql",
                          json={"query": q, "variables": {"gen": "NNMT"}},
                          headers=UA, timeout=60)
        print(f"  HTTP {r.status_code}")
        print("  ", json.dumps(r.json(), ensure_ascii=False)[:400])
    except Exception as e:
        print("  ✗", type(e).__name__, str(e)[:80])

    pd.DataFrame(satir).to_csv(nh.CIKTI / "genetik_kaynak_durum.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'genetik_kaynak_durum.csv'}")


if __name__ == "__main__":
    main()
