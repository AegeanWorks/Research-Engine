"""
VA-25b · "DEPOT IDENTITY" BELGESİNİN DÜĞÜMLERİ — GTEx İFADE DOĞRULAMASI

KAYNAK: Kullanıcının başka bir oturumdan getirdiği literatür haritası
  ("Depot identity and the deposition gate", 64 düğüm).
  Belge bir LİTERATÜR HARİTASI; protokol değil. Kendi ifadesiyle:
  "This is a map of the literature, not a protocol."

============================================================================
BU BETİĞİN NE TEST ETTİĞİ — VE NE TEST EDEMEDİĞİ (önce yazıldı)
============================================================================
TEST EDEBİLİR:
  • Bir gen insan subkutan / visseral yağ dokusunda İFADE EDİLİYOR MU?
  • İki depo arasında TABAN farkı var mı?
  -> "Bu reseptör o depoda yok" biçimindeki iddialar kesin sınanabilir.

⚠ TEST EDEMEZ (bu sınır belirleyici):
  • Belgedeki iddiaların ÇOĞU "obezitede şu artar/azalır" biçimindedir.
    GTEx donörleri BMI'a göre katmanlanmamıştır -> obezitenin yarattığı
    değişim bu veriyle ÖLÇÜLEMEZ. Bu betik o iddiaları ne doğrular ne çürütür.
  • İfade ≠ protein ≠ işlev. Düşük mRNA'lı bir reseptör güçlü sinyal verebilir.
  • Toplu (bulk) doku: adiposit, makrofaj, endotel, fibroblast karışık.
  • Post-reseptör kusur (cAMP→HSL kopukluğu) bir İFADE sorusu DEĞİLDİR;
    bu betik belgenin en merkezi iddiasını prensip olarak test edemez.

YORUM KURALI (önceden yazıldı):
  medyan TPM < 1     -> "bu depoda ihmal edilebilir ifade" denebilir
  1 - 10             -> düşük ama mevcut; işlevsel olabilir, karar verilemez
  > 10               -> sağlam ifade
  Depo oranı (SK/VİS) yalnızca >1.5× veya <0.67× ise yorumlanır.
============================================================================
"""
from __future__ import annotations

import time

import pandas as pd
import requests

import nhanes as nh

DIS2 = nh.KOK / "veri" / "dis2"
UA = {"User-Agent": nh.UA}
DATASET = "gtex_v8"          # ⚠ zorunlu; parametresiz çağrı sessizce boş döner

# Belgedeki düğüm -> gen eşlemesi
GENLER = {
    # --- P-01: subkutan katekolamin direnci, üç lezyon ---
    "ADRB1":   "P-01 β1-adrenoseptör",
    "ADRB2":   "P-01 β2 — belgede subkutanda AZALIYOR deniyor",
    "ADRB3":   "P-01 β3 — belgede vissseralde ARTIYOR deniyor",
    "ADRA2A":  "P-01/P-02 α2A — belgede subkutanda ARTIYOR deniyor",
    "LIPE":    "P-01 HSL — üçüncü lezyon (cAMP→HSL kopukluğu)",
    "PNPLA2":  "ATGL — lipolizin ilk adımı",
    "PLIN1":   "perilipin-1",
    # --- P-02: östrojen → ERα → α2A ---
    "ESR1":    "P-02 östrojen reseptörü α",
    "ESR2":    "P-02 ERβ (karşılaştırma)",
    "CYP19A1": "aromataz",
    # --- D-01/D-02: depozisyon kapısı ---
    "LPL":     "D-01 lipoprotein lipaz — giriş kapısı",
    "ANGPTL4": "D-01 kapıyı kapatan anahtar",
    "C3":      "D-02 ASP öncülü (C3adesArg)",
    # --- N-02/N-03: net salım ---
    "PCK1":    "N-02 PEPCK-C — gliseroneogenez",
    "AQP7":    "N-03 gliserol çıkışı",
    "GK":      "N-03 gliserol kinaz (adipozda ihmal edilebilir olmalı)",
    # --- R-01..R-04: fren paneli ---
    "HCAR1":   "R-01 GPR81 — laktat freni",
    "HCAR2":   "R-02 β-hidroksibütirat freni",
    "ADORA1":  "R-03 tonik adenozin A1 freni",
    "PDE3B":   "insülin/PDE3B kolu",
    # --- V-01..V-05: vazopressin ekseni ---
    "AVPR1A":  "V-02 V1a — antilipolitik Gq freni",
    "AVPR1B":  "V-03 V1b — fruktoz programı",
    "AVPR2":   "V2 — VA-25'te subkutanda beklenmedik yüksek çıkmıştı",
    # --- A-02/T-01: glikojen makinesi ---
    "PPP1R3C": "A-02 PTG",
    "UCP1":    "A-02 termogenez",
    "STBD1":   "T-01 glikofaji kargo reseptörü",
    "GAA":     "T-01 lizozomal α-glukozidaz",
    "PYGL":    "glikojen fosforilaz, karaciğer izoformu",
    "PYGM":    "glikojen fosforilaz, kas izoformu",
    "GYS1":    "glikojen sentaz 1",
    # --- M-01/M-02: AMPK / malonil-CoA ---
    "PRKAB1":  "M-01 AMPK β1 (glikojen bağlayan altbirim)",
    "PRKAB2":  "M-01 AMPK β2",
    "ACACB":   "M-02 ACC2",
    "CPT1A":   "M-02 CPT1 karaciğer izoformu",
    "CPT1B":   "M-02 CPT1 kas izoformu",
}

DEPOLAR = ["Adipose_Subcutaneous", "Adipose_Visceral_Omentum"]


def gencode(gen: str) -> str | None:
    for k in range(3):
        try:
            r = requests.get(f"https://gtexportal.org/api/v2/reference/gene?geneId={gen}",
                             headers=UA, timeout=60)
            if r.status_code == 200:
                tam = [x for x in r.json().get("data", [])
                       if x.get("geneSymbol", "").upper() == gen]
                return tam[0]["gencodeId"] if tam else None
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    return None


def ifade(gid: str) -> list[dict]:
    for k in range(3):
        try:
            r = requests.get("https://gtexportal.org/api/v2/expression/medianGeneExpression",
                             params={"gencodeId": gid, "datasetId": DATASET, "itemsPerPage": 250},
                             headers=UA, timeout=120)
            if r.status_code == 200:
                return r.json().get("data", [])
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    return []


def main():
    print("=" * 104)
    print('VA-25b · "DEPOT IDENTITY" DÜĞÜMLERİNİN GTEx İFADE KONTROLÜ')
    print("=" * 104)
    satir = []
    for gen, aciklama in GENLER.items():
        gid = gencode(gen)
        if not gid:
            print(f"  ✗ {gen:9s} gencodeId çözülemedi"); continue
        veri = ifade(gid)
        d = {x["tissueSiteDetailId"]: x["median"] for x in veri}
        sk, vis = d.get(DEPOLAR[0]), d.get(DEPOLAR[1])
        en_yuksek = sorted(veri, key=lambda x: -(x["median"] or 0))[:3]
        satir.append({
            "gen": gen, "dugum": aciklama,
            "subkutan": sk, "visseral": vis,
            "oran_sk_vis": (sk / vis) if (sk and vis) else None,
            "en_yuksek_doku": "; ".join(f"{x['tissueSiteDetailId']}={x['median']:.0f}"
                                        for x in en_yuksek),
        })
        print(f"  ✓ {gen:9s} SK={sk if sk is None else round(sk, 2):>8}  "
              f"VİS={vis if vis is None else round(vis, 2):>8}   {aciklama}")
        time.sleep(0.4)

    df = pd.DataFrame(satir)
    df.to_csv(nh.CIKTI / "va25b_depo_ifade.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 104)
    print("DEPO KARŞILAŞTIRMASI (medyan TPM) — yorum kuralı: <1 ihmal edilebilir, >10 sağlam")
    print("=" * 104)
    print(f"  {'gen':9s} {'subkutan':>9s} {'visseral':>9s} {'SK/VİS':>8s}  düğüm")
    for _, r in df.sort_values("subkutan", ascending=False, na_position="last").iterrows():
        sk = "—" if pd.isna(r.subkutan) else f"{r.subkutan:9.2f}"
        vs = "—" if pd.isna(r.visseral) else f"{r.visseral:9.2f}"
        orn = "—" if pd.isna(r.oran_sk_vis) else f"{r.oran_sk_vis:8.2f}"
        print(f"  {r.gen:9s} {sk} {vs} {orn}  {r.dugum}")

    print("\n" + "=" * 104)
    print("İHMAL EDİLEBİLİR İFADE (her iki depoda da medyan TPM < 1)")
    print("=" * 104)
    yok = df[(df.subkutan < 1) & (df.visseral < 1)]
    for _, r in yok.iterrows():
        print(f"  {r.gen:9s} SK={r.subkutan:.2f} VİS={r.visseral:.2f}   {r.dugum}")
        print(f"            en yüksek: {r.en_yuksek_doku}")

    print(f"\nÇıktı: {nh.CIKTI / 'va25b_depo_ifade.csv'}")


if __name__ == "__main__":
    main()
