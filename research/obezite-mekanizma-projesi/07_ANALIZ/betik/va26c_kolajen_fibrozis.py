"""
VA-26c · KOLAJEN VI / MMP FİBROZİS YOLU: İNSAN GENETİK DESTEĞİ (S13.2)
Kaynak: Open Targets Platform v4 (VA-26 ile aynı boru hattı)

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN (GUIDELINE §8 — sonuç değerlerine bakılmadan yazıldı)
Tarih: 2026-09-25
============================================================================
BAĞLAM ([Tur 13](../../01_SORULAR/tur-13-pfk-hipotalamus-mmp-interstisyel.md) Ö3, S13.2)
  Khan ve ark. 2009 (fare, D5/E2): Kollajen VI adipoz genişleyebilirliğini
  kısıtlıyor; yokluğunda enerji homeostazı iyileşiyor. Ayrılan C5 parçası
  ("endotrofin") TGF-β üzerinden fibrozis/inflamasyonu artırıyor. Bu,
  [VA-22](../VA22-RAPOR.md)'nin bağımsız bulgusuyla (subkutan depo kilitleniyor,
  fazlası visserale taşıyor) yapısal olarak örtüşüyor — ama ikisi de FARE
  KO deneyi ve TANIMLAYICI insan DXA verisi; hiçbiri insan GENETİK kanıtı
  değil. VA-26'nın kendi gen listesinde kolajen VI/MMP ailesi YOKTU.

BİRİNCİL SONLANIM (tek)
  COL6A1/COL6A2/COL6A3 (kolajen VI üç zinciri) ve MMP2/MMP9/MMP14 (ECM
  yeniden şekillenmesi) için BMI (EFO_0004340) `genetic_association` skoru.
  VA-26 ile AYNI kalibrasyon (FTO/MC4R üst sınır, ACTB/GAPDH alt sınır) ve
  AYNI yorum eşiği (≥0.50 kayda değer, 0.10-0.50 zayıf/orta, <0.10 yok)
  kullanılır — karşılaştırılabilirlik için yeniden kalibre edilmez.

  ÖNGÖRÜM (K13, şimdi yazılıyor): Kollajen VI genlerinin (yapısal ECM
  proteinleri) FTO/MC4R düzeyinde güçlü bir GWAS sinyali TAŞIMAYACAĞINI
  bekliyorum — ECM yapı genleri tipik olarak GWAS'ta "sessiz" kalan genler
  sınıfındadır (VA-26'nın kendi NNMT/AVPR1A örnekleri gibi), fibrozis
  fenotipi BMI'dan çok daha spesifik ölçülür (insülin direnci, karaciğer
  fibrozu gibi) ve BMI GWAS'ı bu spesifik yolu yakalamak için tasarlanmamıştır.
  MMP genlerinde de benzer bir sessizlik bekliyorum. **Düşük skor, VA-26'nın
  kendi "yokluk çürütme değildir" kuralı gereği, bu mekanizmayı ÇÜRÜTMEZ**
  — yalnızca S13.2'nin "genetik olarak da test edilebilir mi" sorusuna
  bir cevap verir.

İKİNCİL
  TGFB1 de eklendi (endotrofinin sinyal yolu) — karşılaştırma amaçlı.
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
      rows { disease { id name } score datatypeScores { id score } }
    }
  }
}"""

EFO = ["EFO_0004340", "MONDO_0011122", "EFO_0004343"]
BMI, OBEZ, BKO = "EFO_0004340", "MONDO_0011122", "EFO_0004343"

GENLER: dict[str, str] = {
    "FTO": "◆ kontrol — VA-26 üst sınırı",
    "MC4R": "◆ kontrol — VA-26 üst sınırı",
    "ACTB": "○ negatif kontrol — housekeeping",
    "GAPDH": "○ negatif kontrol — housekeeping",
    "COL6A1": "Tur 13/S13.2 kolajen VI α1 zinciri",
    "COL6A2": "Tur 13/S13.2 kolajen VI α2 zinciri",
    "COL6A3": "Tur 13/S13.2 kolajen VI α3 zinciri — endotrofin kaynağı",
    "MMP2": "Tur 13/S13.2 ECM yeniden şekillenmesi",
    "MMP9": "Tur 13/S13.2 ECM yeniden şekillenmesi",
    "MMP14": "Tur 13/S13.2 ECM yeniden şekillenmesi (kollajen I temizliği)",
    "TGFB1": "Tur 13/S13.2 endotrofin sinyal yolu",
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
    print("=" * 110)
    print("VA-26c · KOLAJEN VI / MMP FİBROZİS YOLU — İNSAN GENETİK DESTEĞİ (S13.2)")
    print("=" * 110)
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
                kayit["obez_literatur"] = dts.get("literature")
            elif hid == BKO:
                kayit["bko_genetik"] = dts.get("genetic_association")
        satir.append(kayit)
        bg = kayit.get("bmi_genetik")
        print(f"  ✓ {gen:9s} BMI-genetik={('—' if bg is None else f'{bg:.3f}'):>7s}   {aciklama}")
        time.sleep(0.35)

    df = pd.DataFrame(satir)
    for c in ("bmi_genetik", "obez_genetik", "bko_genetik", "obez_literatur", "bmi_genel", "obez_genel"):
        if c not in df.columns:
            df[c] = None
    df.to_csv(nh.CIKTI / "va26c_kolajen_fibrozis.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 110); print("KALİBRASYON (VA-26 ile aynı ölçek)"); print("=" * 110)
    kon = df[df.aciklama.str.startswith(("◆", "○"))].sort_values("bmi_genetik", ascending=False)
    for _, r in kon.iterrows():
        f = lambda v: "—" if pd.isna(v) else f"{v:.3f}"
        print(f"  {r.gen:9s} BMI-gen={f(r.bmi_genetik):>7s}  {r.aciklama}")

    print("\n" + "=" * 110); print("ADAYLAR"); print("=" * 110)
    ad = df[~df.aciklama.str.startswith(("◆", "○"))].copy()
    ad["bmi_genetik"] = pd.to_numeric(ad.bmi_genetik, errors="coerce")
    ad = ad.sort_values("bmi_genetik", ascending=False, na_position="last")
    for _, r in ad.iterrows():
        f = lambda v: "—" if pd.isna(v) else f"{v:.3f}"
        isaret = ("★" if (pd.notna(r.bmi_genetik) and r.bmi_genetik >= 0.50)
                  else "·" if (pd.notna(r.bmi_genetik) and r.bmi_genetik >= 0.10) else " ")
        print(f" {isaret}{r.gen:9s} BMI-gen={f(r.bmi_genetik):>7s} obez-gen={f(r.obez_genetik):>7s} "
              f"obez-lit={f(r.obez_literatur):>7s}  {r.aciklama}")

    print("\n" + "=" * 110); print("ÖNCEDEN YAZILAN KARAR KURALI"); print("=" * 110)
    g = ad.dropna(subset=["bmi_genetik"])
    print(f"  ≥0.50  kayda değer : {list(g[g.bmi_genetik >= 0.50].gen)}")
    print(f"  0.10–0.50 zayıf/orta: {list(g[(g.bmi_genetik >= 0.10) & (g.bmi_genetik < 0.50)].gen)}")
    print(f"  <0.10  destek yok  : {list(g[g.bmi_genetik < 0.10].gen)}")
    print(f"  BMI kaydı hiç yok  : {list(ad[ad.bmi_genetik.isna()].gen)}")
    print("\n  ⚠ YOKLUK ÇÜRÜTME DEĞİLDİR (VA-26 kuralı aynen geçerli).")
    print(f"\nÇıktı: {nh.CIKTI / 'va26c_kolajen_fibrozis.csv'}")


if __name__ == "__main__":
    main()
