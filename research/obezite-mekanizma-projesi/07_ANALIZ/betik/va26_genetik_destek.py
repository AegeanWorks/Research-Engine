"""
VA-26 · PROJENİN MEKANİZMA ADAYLARININ İNSAN GENETİK DESTEĞİ
Kaynak: Open Targets Platform v4 (GWAS Catalog + FinnGen + UKB + diğerleri toplanmış)

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN (GUIDELINE §8 — sonuç değerlerine bakılmadan yazıldı)
Tarih: 2026-09-25
============================================================================
BAĞLAM
  [VA-25](../VA25-RAPOR.md)/[VA-25b](../VA25B-RAPOR.md) adayların insan yağ
  dokusunda İFADE edilip edilmediğini sordu. Bu ayrı ve daha sert bir soru:
  o gendeki DOĞAL VARYASYON insan BMI'ını değiştiriyor mu?

  İfade "orada mı"dır; genetik ilişki "oynatınca fenotip değişiyor mu"dur —
  nedensellik yönü taşır (genotip fenotipten önce gelir, ters nedensellik yok).

BİRİNCİL SONLANIM (tek)
  Her aday gen için BMI (EFO_0004340) `genetic_association` skoru.

  KALİBRASYON (önceden seçilen pozitif kontroller):
    FTO ve MC4R — obezite genetiğinin en sağlam iki lokusu.
    Bunların aldığı skor, ölçeğin üst ucunu TANIMLAR.

  YORUM KURALI (önceden yazıldı):
    ≥ 0.50  -> kayda değer insan genetik desteği
    0.10-0.50 -> zayıf/orta
    < 0.10  -> pratikte genetik destek yok

⚠⚠ EN ÖNEMLİ ÇEKİNCE — YOKLUK ÇÜRÜTME DEĞİLDİR
  GWAS, **yaygın varyantların popülasyon varyansına toplamsal katkısını**
  ölçer. Bir gen mekanistik olarak ZORUNLU olup genetik olarak SESSİZ olabilir:
    • güçlü arındırıcı seçilim varyasyonu silmiş olabilir (temel genler)
    • etki yalnızca belirli bir maruziyet altında ortaya çıkabilir (GxE)
    • nadir varyant etkisi GWAS'ta görünmez
    • ölçüm hatası ve güç sorunları
  Dolayısıyla düşük skor "bu mekanizma yanlış" DEMEZ. Yüksek skor ise güçlü
  bir DESTEKTİR (asimetrik bilgi).

⚠ `literature` SKORU KANIT DEĞİLDİR
  Metin madenciliğiyle üretilir; o gen-hastalık çiftinin ne kadar YAZILDIĞINI
  ölçer, ne kadar DOĞRU olduğunu değil. Ayrı raporlanır, birincil sonlanıma
  KARIŞTIRILMAZ.

İKİNCİL
  1. Obezite bozukluğu (MONDO_0011122) ve bel-kalça oranı (EFO_0004343)
  2. Kanıt tipi ayrıştırması: genetic_association / clinical / animal_model /
     literature — hangi adayın desteği hangi türden geliyor?
============================================================================
"""
from __future__ import annotations

import time

import pandas as pd
import requests

import nhanes as nh

API = "https://api.platform.opentargets.org/api/v4/graphql"
UA = {"User-Agent": nh.UA}

COZ = """query($q:String!){ search(queryString:$q, entityNames:["target"]){ hits{ id name } } }"""

SORGU = """
query($id:String!, $efo:[String!]!) {
  target(ensemblId:$id) {
    approvedSymbol
    associatedDiseases(Bs:$efo, includeMeasurements:true, page:{index:0,size:50}) {
      rows {
        disease { id name }
        score
        datatypeScores { id score }
      }
    }
  }
}"""

EFO = ["EFO_0004340", "MONDO_0011122", "EFO_0004343", "EFO_0007009", "EFO_0005937"]
BMI, OBEZ, BKO = "EFO_0004340", "MONDO_0011122", "EFO_0004343"

# Aday genler: hangi projeden/iplikten geldiği ile birlikte
GENLER: dict[str, str] = {
    # ---------- POZİTİF KONTROL (ölçeği tanımlar) ----------
    "FTO": "◆ kontrol — obezite genetiğinin referans lokusu",
    "MC4R": "◆ kontrol — monogenik + poligenik obezite",
    "LEP": "◆ kontrol — leptin",
    "LEPR": "◆ kontrol — leptin reseptörü",
    "POMC": "◆ kontrol — monogenik obezite",
    "PCSK1": "◆ kontrol — monogenik obezite",
    "SH2B1": "◆ kontrol — GWAS lokusu",
    "TMEM18": "◆ kontrol — GWAS lokusu",
    "BDNF": "◆ kontrol — GWAS lokusu",
    "NEGR1": "◆ kontrol — GWAS lokusu",
    # ---------- NEGATİF KONTROL ----------
    "ACTB": "○ negatif kontrol — housekeeping",
    "GAPDH": "○ negatif kontrol — housekeeping",
    # ---------- H34: niasin / NAD+ ----------
    "NNMT": "H34 nikotinamid N-metiltransferaz",
    "NAMPT": "H34 NAD+ kurtarma",
    # ---------- H03: fruktoz ----------
    "KHK": "H03 fruktokinaz",
    "ALDOB": "H03 aldolaz B",
    "SLC2A5": "H03 GLUT5",
    # ---------- Tur 10: poliol, SWELL1, vazopressin ----------
    "AKR1B1": "Tur 10 aldoz redüktaz",
    "SORD": "Tur 10 sorbitol dehidrogenaz",
    "LRRC8A": "Tur 10 SWELL1",
    "AVPR1A": "Tur 10 / V-02 vazopressin V1a",
    "AVPR1B": "V-03 vazopressin V1b",
    "AVPR2": "Tur 10 vazopressin V2",
    # ---------- Tur 14: kortizol ----------
    "HSD11B1": "Tur 14 11β-HSD1",
    "H6PD": "Tur 14 H6PDH",
    # ---------- Tur 16-17: beyin sapı eksenleri ----------
    "GDF15": "Tur 16 GDF15",
    "GFRAL": "Tur 16 GDF15 reseptörü",
    "FGF21": "Tur 16 FGF21",
    "KLB": "Tur 16 β-klotho",
    "KL": "Tur 16 α-klotho",
    "LCN2": "Tur 17 lipokalin-2",
    "SOST": "Tur 17 sklerostin",
    # ---------- H33: aktüatör ----------
    "ADRB3": "H33 β3-adrenerjik",
    "LOX": "H33 lizil oksidaz",
    # ---------- Depo kimliği (dış belge P-01/P-02) ----------
    "ADRB1": "P-01 β1-adrenerjik",
    "ADRB2": "P-01 β2-adrenerjik",
    "ADRA2A": "P-01/P-02 α2A — VA-25b'de subkutanda 2.35×",
    "LIPE": "P-01 HSL",
    "PNPLA2": "ATGL",
    "PLIN1": "perilipin-1",
    "ESR1": "P-02 östrojen reseptörü α",
    "CYP19A1": "P-02 aromataz",
    # ---------- Depozisyon kapısı (D-01/D-02) ----------
    "LPL": "D-01 lipoprotein lipaz",
    "ANGPTL4": "D-01 LPL anahtarı",
    "C3": "D-02 ASP öncülü",
    # ---------- Net salım (N-02/N-03) ----------
    "PCK1": "N-02 PEPCK-C",
    "AQP7": "N-03 gliserol kanalı",
    # ---------- Fren paneli (R-01..R-04) ----------
    "HCAR1": "R-01 GPR81 laktat freni",
    "HCAR2": "R-02 β-OHB freni",
    "ADORA1": "R-03 adenozin A1",
    "PDE3B": "insülin/PDE3B",
    # ---------- Glikojen makinesi ----------
    "PPP1R3C": "A-02 PTG",
    "UCP1": "A-02 termogenez",
    "STBD1": "T-01 glikofaji",
    "PYGL": "glikojen fosforilaz L",
    "GYS1": "glikojen sentaz 1",
    "PRKAB2": "M-01 AMPK β2",
    "ACACB": "M-02 ACC2",
    "CPT1A": "M-02 CPT1A",
}


def istek(sorgu: str, degiskenler: dict) -> dict | None:
    for k in range(4):
        try:
            r = requests.post(API, json={"query": sorgu, "variables": degiskenler},
                              headers=UA, timeout=90)
            if r.status_code == 200:
                j = r.json()
                if "errors" not in j:
                    return j["data"]
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    return None


def coz(gen: str) -> str | None:
    d = istek(COZ, {"q": gen})
    if not d:
        return None
    t = [x for x in d["search"]["hits"] if x["name"].upper() == gen.upper()]
    return t[0]["id"] if t else None


def main():
    print("=" * 118)
    print("VA-26 · MEKANİZMA ADAYLARININ İNSAN GENETİK DESTEĞİ (Open Targets)")
    print("=" * 118)
    satir = []
    for gen, aciklama in GENLER.items():
        gid = coz(gen)
        if not gid:
            print(f"  ✗ {gen:9s} çözülemedi"); continue
        d = istek(SORGU, {"id": gid, "efo": EFO})
        if not d or not d.get("target"):
            print(f"  ✗ {gen:9s} sorgu başarısız"); continue
        kayit = {"gen": gen, "aciklama": aciklama, "ensembl": gid}
        for row in d["target"]["associatedDiseases"]["rows"]:
            hid = row["disease"]["id"]
            dts = {x["id"]: x["score"] for x in row["datatypeScores"]}
            if hid == BMI:
                kayit["bmi_genel"] = row["score"]
                kayit["bmi_genetik"] = dts.get("genetic_association")
            elif hid == OBEZ:
                kayit["obez_genel"] = row["score"]
                kayit["obez_genetik"] = dts.get("genetic_association")
                kayit["obez_klinik"] = dts.get("clinical")
                kayit["obez_hayvan"] = dts.get("animal_model")
                kayit["obez_literatur"] = dts.get("literature")
            elif hid == BKO:
                kayit["bko_genetik"] = dts.get("genetic_association")
        satir.append(kayit)
        bg = kayit.get("bmi_genetik")
        print(f"  ✓ {gen:9s} BMI-genetik={('—' if bg is None else f'{bg:.3f}'):>7s}   {aciklama}")
        time.sleep(0.35)

    df = pd.DataFrame(satir)
    for c in ("bmi_genetik", "obez_genetik", "bko_genetik", "obez_klinik",
              "obez_hayvan", "obez_literatur", "bmi_genel", "obez_genel"):
        if c not in df.columns:
            df[c] = None
    df.to_csv(nh.CIKTI / "va26_genetik_destek.csv", index=False, encoding="utf-8")

    # ---------------- Kalibrasyon ---------------- #
    print("\n" + "=" * 118)
    print("KALİBRASYON — pozitif ve negatif kontroller ölçeği tanımlıyor")
    print("=" * 118)
    kon = df[df.aciklama.str.startswith(("◆", "○"))].sort_values("bmi_genetik", ascending=False)
    print(f"  {'gen':9s} {'BMI-gen':>8s} {'obez-gen':>9s} {'BKO-gen':>8s}  açıklama")
    for _, r in kon.iterrows():
        f = lambda v: "—" if pd.isna(v) else f"{v:.3f}"
        print(f"  {r.gen:9s} {f(r.bmi_genetik):>8s} {f(r.obez_genetik):>9s} "
              f"{f(r.bko_genetik):>8s}  {r.aciklama}")

    # ---------------- Adaylar ---------------- #
    print("\n" + "=" * 118)
    print("ADAY GENLER — BMI genetik ilişki skoruna göre sıralı")
    print("=" * 118)
    ad = df[~df.aciklama.str.startswith(("◆", "○"))].copy()
    ad["bmi_genetik"] = pd.to_numeric(ad.bmi_genetik, errors="coerce")
    ad = ad.sort_values("bmi_genetik", ascending=False, na_position="last")
    print(f"  {'gen':9s} {'BMI-gen':>8s} {'obez-gen':>9s} {'BKO-gen':>8s} {'obez-lit':>9s}  iplik")
    for _, r in ad.iterrows():
        f = lambda v: "—" if pd.isna(v) else f"{v:.3f}"
        isaret = ("★" if (pd.notna(r.bmi_genetik) and r.bmi_genetik >= 0.50)
                  else "·" if (pd.notna(r.bmi_genetik) and r.bmi_genetik >= 0.10) else " ")
        print(f" {isaret}{r.gen:9s} {f(r.bmi_genetik):>8s} {f(r.obez_genetik):>9s} "
              f"{f(r.bko_genetik):>8s} {f(r.obez_literatur):>9s}  {r.aciklama}")

    # ---------------- Önceden yazılan karar ---------------- #
    print("\n" + "=" * 118); print("ÖNCEDEN YAZILAN KARAR KURALI"); print("=" * 118)
    g = ad.dropna(subset=["bmi_genetik"])
    print(f"  ≥0.50  kayda değer destek : {list(g[g.bmi_genetik >= 0.50].gen)}")
    print(f"  0.10–0.50 zayıf/orta      : {list(g[(g.bmi_genetik >= 0.10) & (g.bmi_genetik < 0.50)].gen)}")
    print(f"  <0.10  destek yok         : {list(g[g.bmi_genetik < 0.10].gen)}")
    print(f"  BMI kaydı hiç yok         : {list(ad[ad.bmi_genetik.isna()].gen)}")
    print("\n  ⚠ YOKLUK ÇÜRÜTME DEĞİLDİR — GWAS yaygın varyantın popülasyon varyansına")
    print("    katkısını ölçer; mekanistik olarak zorunlu bir gen genetik olarak sessiz olabilir.")
    print(f"\nÇıktı: {nh.CIKTI / 'va26_genetik_destek.csv'}")


if __name__ == "__main__":
    main()
