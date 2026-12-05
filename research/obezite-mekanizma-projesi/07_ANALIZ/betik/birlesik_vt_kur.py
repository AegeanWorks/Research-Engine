"""
BİRLEŞİK NHANES VERİ TABANI KURUCU  ·  1999-2023, 12 döngü
Kişi × döngü başına tek satır; demografi + antropometri + DXA + serum biyobelirteçleri.

Çıktı:
  veri/birlesik/nhanes_birlesik.parquet   (analiz için)
  veri/birlesik/nhanes_birlesik.csv        (taşınabilir)
  veri/birlesik/degisken_sozlugu.csv       (her sütun: kaynak, birim, kapsam)
  cikti/birlesik_kapsam.csv                (döngü × değişken: n geçerli)

HARMONİZASYON KURALLARI (belgelenmiş, kaynak: NHANES dokümantasyonu + keşif betiği)
  HDL      : LBDHDL (1999-2002) -> LBDHDD (2003+)        -> HDL_MGDL
  CRP      : LBXCRP mg/dL (1999-2010) ×10 -> mg/L         -> CRP_MGL
             LBXHSCRP mg/L (2015+)                        -> CRP_MGL  (aynı sütun, kaynak bayrağı ayrı)
  İnsülin  : LBXIN μU/mL — GLU dosyasında (1999-2012), INS dosyasında (2013+)
  Total kol: LBXTC — HDL/L13 dosyasında (1999-2006), TCHOL dosyasında (2007+)
  Açlık ağ.: WTSAF2YR (WTSAFPRP 2017-Mar2020)              -> W_ACLIK
  MEC ağ.  : WTMEC2YR (WTMECPRP 2017-Mar2020)              -> W_MEC
  DXA      : 1999-2006 dosyaları 5 imputasyon yığılı (_MULT_); yalnızca _MULT_==1 alınır
             (tek imputasyon = nokta tahmini için yeterli; varyans için 5'i gerekir — sınırlama)
  BIOPRO   : 1999-2000 (LAB18) değişken adları sonraki döngülerle aynı LBXS* kökünü paylaşır;
             birleşim alınır, eksikler NaN kalır, kapsam tablosunda görünür.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
BIRLESIK.mkdir(parents=True, exist_ok=True)

# Keşif betiğinin çıktısı — hafızadan değil
HARITA = pd.read_csv(nh.CIKTI / "nhanes_dosya_haritasi.csv").fillna("")

# Bilinen geçici boşluklar için yedek adlar (keşifte ağ hatasıyla kaçmış olabilir)
YEDEK = {("2009-2010", "BMX"): "BMX_F", ("2017-2018", "GLU"): "GLU_J",
         ("2011-2012", "INS"): "INS_G", ("2017-Mar2020", "DXX"): "P_DXX",
         ("2021-2023", "DXX"): "DXX_L", ("2007-2008", "DXX"): "DXX_E", ("2009-2010", "DXX"): "DXX_F"}

# Alınacak değişkenler: {kaynak_kavram: {ham_ad: (yeni_ad, birim, açıklama)}}
SECIM = {
    "DEMO": {
        "RIAGENDR": ("CINSIYET", "1=E,2=K", "cinsiyet"),
        "RIDAGEYR": ("YAS", "yıl", "muayene yaşı"),
        "RIDRETH1": ("ETNIK", "kod", "ırk/etnik köken"),
        "RIDEXPRG": ("GEBE", "1=evet", "gebelik durumu"),
        "SDMVSTRA": ("TABAKA", "", "tasarım tabakası"),
        "SDMVPSU": ("PSU", "", "birincil örnekleme birimi"),
        "WTMEC2YR": ("W_MEC", "", "MEC muayene ağırlığı (2 yıl)"),
        "WTMECPRP": ("W_MEC", "", "MEC ağırlığı (2017-Mar2020)"),
        "INDFMPIR": ("YOKSULLUK_ORANI", "oran", "aile geliri / yoksulluk sınırı"),
    },
    "BMX": {
        "BMXBMI": ("BMI", "kg/m²", ""), "BMXWT": ("KILO", "kg", ""), "BMXHT": ("BOY", "cm", ""),
        "BMXWAIST": ("BEL", "cm", "bel çevresi"),
    },
    "DXX": {
        "DXDTOFAT": ("DXA_YAG_G", "g", "toplam yağ kütlesi"),
        "DXDTOPF": ("DXA_YAG_PCT", "%", "toplam yağ yüzdesi"),
        "DXDTOLE": ("DXA_YAGSIZ_G", "g", "toplam yağsız kütle (kemik hariç)"),
        "DXXTRFAT": ("DXA_GOVDE_YAG_G", "g", "gövde yağ kütlesi"),
        "DXDTRPF": ("DXA_GOVDE_YAG_PCT", "%", "gövde yağ yüzdesi"),
    },
    "BIOPRO": {
        "LBXSUA": ("URIK_ASIT", "mg/dL", ""), "LBXSOSSI": ("OZMOLALITE", "mmol/kg", "serum ozmolalitesi"),
        "LBXSNASI": ("SODYUM", "mmol/L", ""), "LBXSKSI": ("POTASYUM", "mmol/L", ""),
        "LBXSCLSI": ("KLORUR", "mmol/L", ""), "LBXSC3SI": ("BIKARBONAT", "mmol/L", ""),
        "LBXSGL": ("GLUKOZ_RASTGELE", "mg/dL", "serum glukoz, açlık şartı yok"),
        "LBXSTR": ("TG_RASTGELE", "mg/dL", "trigliserit, açlık şartı yok"),
        "LBXSCH": ("KOL_RASTGELE", "mg/dL", "kolesterol, BIOPRO"),
        "LBXSATSI": ("ALT", "U/L", ""), "LBXSASSI": ("AST", "U/L", ""), "LBXSGTSI": ("GGT", "U/L", ""),
        "LBXSAPSI": ("ALP", "U/L", ""), "LBXSLDSI": ("LDH", "U/L", ""),
        "LBXSAL": ("ALBUMIN", "g/dL", ""), "LBXSTP": ("TOTAL_PROTEIN", "g/dL", ""),
        "LBXSGB": ("GLOBULIN", "g/dL", ""),
        "LBXSBU": ("BUN", "mg/dL", ""), "LBXSCR": ("KREATININ", "mg/dL", ""),
        "LBXSTB": ("BILIRUBIN", "mg/dL", ""), "LBXSCA": ("KALSIYUM", "mg/dL", ""),
        "LBXSPH": ("FOSFOR", "mg/dL", ""), "LBXSIR": ("DEMIR", "µg/dL", ""),
    },
    "GLU": {
        "LBXGLU": ("GLUKOZ_ACLIK", "mg/dL", "açlık plazma glukozu"),
        "LBXIN": ("INSULIN", "µU/mL", "açlık insülin (2012'ye kadar bu dosyada)"),
        "WTSAF2YR": ("W_ACLIK", "", "açlık alt örneklem ağırlığı"),
        "WTSAFPRP": ("W_ACLIK", "", "açlık ağırlığı (2017-Mar2020)"),
    },
    "INS": {"LBXIN": ("INSULIN", "µU/mL", "açlık insülin (2013+ bu dosyada)"),
            "WTSAF2YR": ("W_ACLIK", "", ""), "WTSAFPRP": ("W_ACLIK", "", "")},
    "TRIGLY": {"LBXTR": ("TG_ACLIK", "mg/dL", "açlık trigliserit"),
               "LBXTLG": ("TG_ACLIK", "mg/dL", "açlık trigliserit — 2021-2023 adı"),
               "LBDLDL": ("LDL", "mg/dL", "hesaplanmış LDL"),
               "WTSAF2YR": ("W_ACLIK", "", ""), "WTSAFPRP": ("W_ACLIK", "", "")},
    "HDL": {"LBDHDL": ("HDL", "mg/dL", "1999-2002 adı"), "LBXHDD": ("HDL", "mg/dL", "2003-2004 adı"),
            "LBDHDD": ("HDL", "mg/dL", "2005+ adı"),
            "LBXTC": ("TOTAL_KOL", "mg/dL", "1999-2006 bu dosyada")},
    "TCHOL": {"LBXTC": ("TOTAL_KOL", "mg/dL", "2007+ bu dosyada")},
    "CRP": {"LBXCRP": ("CRP_MGDL_HAM", "mg/dL", "CRP 1999-2010, ×10 ile mg/L'ye çevrilir")},
    "HSCRP": {"LBXHSCRP": ("CRP_MGL", "mg/L", "hs-CRP 2015+")},
    "GHB": {"LBXGH": ("HBA1C", "%", "")},
}


def dosya_adi(dongu_ad: str, kavram: str) -> str:
    r = HARITA[(HARITA.dongu == dongu_ad) & (HARITA.kavram == kavram)]
    ad = r.dosya.iloc[0] if len(r) else ""
    if not ad:
        ad = YEDEK.get((dongu_ad, kavram), "")
    return ad


def yukle_secili(dongu: nh.Dongu, kavram: str) -> pd.DataFrame | None:
    ad = dosya_adi(dongu.ad, kavram)
    if not ad:
        return None
    # nh.yukle temel adı + sonek bekliyor; burada tam ad var -> doğrudan indir
    hedef = nh.HAM / f"{ad}.xpt"
    if not hedef.exists() or hedef.stat().st_size < nh.MIN_BAYT:
        url = nh.BASE.format(yil=dongu.yil, dosya=ad)
        try:
            nh._indir_buyuk(url, hedef)
        except Exception as e:
            print(f"    ! {ad}: indirilemedi ({e})")
            return None
    try:
        import pyreadstat
        try:
            df, _ = pyreadstat.read_xport(str(hedef))
        except UnicodeDecodeError:
            df, _ = pyreadstat.read_xport(str(hedef), encoding="latin1")
    except Exception as e:
        print(f"    ! {ad}: okunamadı ({e})")
        return None
    df.columns = [c.upper() for c in df.columns]

    # DXA çoklu imputasyon: yalnızca ilk imputasyon
    if kavram == "DXX" and "_MULT_" in df.columns:
        df = df[df["_MULT_"] == 1]

    secim = SECIM[kavram]
    mevcut = [c for c in secim if c in df.columns]
    out = df[["SEQN"] + mevcut].copy()
    out = out.rename(columns={c: secim[c][0] for c in mevcut})
    # aynı yeni ada iki ham ad düşerse (W_ACLIK/W_MEC/HDL/INSULIN) çakışmayı birleştir
    out = out.loc[:, ~out.columns.duplicated()]
    return out


def dongu_kur(dongu: nh.Dongu) -> pd.DataFrame | None:
    print(f"\n{dongu.ad}")
    demo = yukle_secili(dongu, "DEMO")
    if demo is None:
        print("    DEMO yok — döngü atlandı"); return None
    birlesik = demo
    for kavram in ("BMX", "DXX", "BIOPRO", "GLU", "INS", "TRIGLY", "HDL", "TCHOL", "CRP", "HSCRP", "GHB"):
        p = yukle_secili(dongu, kavram)
        if p is None:
            print(f"    {kavram:7s} —"); continue
        # aynı sütun başka dosyadan zaten geldiyse (ör. W_ACLIK, INSULIN, TOTAL_KOL) doldur, ezme
        ortak = [c for c in p.columns if c != "SEQN" and c in birlesik.columns]
        yeni = [c for c in p.columns if c not in birlesik.columns]
        birlesik = birlesik.merge(p[["SEQN"] + yeni], on="SEQN", how="left")
        for c in ortak:
            tmp = birlesik[["SEQN"]].merge(p[["SEQN", c]], on="SEQN", how="left")[c]
            birlesik[c] = birlesik[c].fillna(tmp)
        print(f"    {kavram:7s} {dosya_adi(dongu.ad, kavram):10s} n={len(p):6d}  +{len(yeni)} sütun")
    birlesik["DONGU"] = dongu.ad
    birlesik["ORTA_NOKTA"] = dongu.orta_nokta
    return birlesik


# --------------------------------------------------------------------------- #
# ⚠ MÜKERRER DÖNGÜ — 2026-09-23'te bulunan kusur (VA-02f)
# --------------------------------------------------------------------------- #
# "2017-Mar2020" (P_) dosyaları, "2017-2018" katılımcılarını ZATEN İÇERİR
# (üstüne 2019-Mar2020 eklenmiştir). İkisi birlikte kullanılırsa ~%8 kişi
# çift sayılır.
#
# Bu normalde SEQN ile yakalanırdı, AMA:
#   ⚠ CDC, P_ dosyaları için SEQN'LERİ YENİDEN ATAMIŞ:
#        2017-2018    : SEQN  93 703 - 102 956
#        2017-Mar2020 : SEQN 109 263 - 124 822   (kesişim = 0)
#   Bu yüzden "benzersiz SEQN" kontrolü sessizce geçer. Kusur ancak
#   döngülerin KAPSAMI incelenerek görülür.
#
# NHANES rehberi: 2017-Mar2020 için P_ dosyaları 2-yıllık 2017-2018'in
# YERİNE geçer; ikisi aynı analizde birleştirilmez.
#
# ⚠ AMA satırlar SİLİNEMEZ: P_DXX dosyası YOKTUR (CDC'de 404), DXX_J vardır.
#   Yani 2017-2018 döngüsü, P_'de bulunmayan DXA verisini taşır. Toptan
#   düşürmek bu veriyi kaybettirir.
#
# ÇÖZÜM: satırlar tutulur, `KANONIK_SERI` bayrağıyla işaretlenir.
#   KANONIK_SERI = False  ->  "2017-2018" (P_ ile çakışıyor)
#   KANONIK_SERI = True   ->  diğer tüm döngüler
#
# KULLANIM KURALI (zorunlu):
#   • Döngüler arası HAVUZLANMIŞ veya EĞİLİM analizi  -> `vt[vt.KANONIK_SERI]`
#   • Tek döngüye özgü analiz (ör. DXA 2017-2018)     -> bayrak yok sayılabilir,
#     çünkü P_ satırlarında DXA zaten boştur, çakışma oluşmaz.
CAKISAN_DONGULER = ["2017-2018"]


def main():
    parcalar = []
    for d in nh.DONGULER:
        b = dongu_kur(d)
        if b is not None:
            parcalar.append(b)
    vt = pd.concat(parcalar, ignore_index=True, sort=False)

    # ---- Mükerrer döngü bayrağı (yukarıdaki açıklamaya bak) ---------------- #
    vt["KANONIK_SERI"] = ~vt.DONGU.isin(CAKISAN_DONGULER)
    print(f"\n⚠ Çakışan döngü bayraklandı: {CAKISAN_DONGULER} "
          f"({(~vt.KANONIK_SERI).sum()} satır KANONIK_SERI=False)")
    print("   Havuzlanmış/eğilim analizlerinde `vt[vt.KANONIK_SERI]` kullanılmalıdır.")

    # ---- Harmonizasyon sonrası türetmeler ---------------------------------- #
    # CRP: mg/dL -> mg/L, tek sütun
    if "CRP_MGDL_HAM" in vt.columns:
        vt["CRP_MGL"] = vt.get("CRP_MGL", pd.Series(np.nan, index=vt.index))
        vt["CRP_MGL"] = vt["CRP_MGL"].fillna(vt["CRP_MGDL_HAM"] * 10.0)
        vt["CRP_KAYNAK"] = np.where(vt["CRP_MGDL_HAM"].notna(), "CRP_mgdl_x10",
                                    np.where(vt["CRP_MGL"].notna(), "hsCRP_mgl", ""))
        vt = vt.drop(columns=["CRP_MGDL_HAM"])
    # HOMA-IR (açlık glukoz mg/dL × insülin µU/mL / 405)
    if {"GLUKOZ_ACLIK", "INSULIN"} <= set(vt.columns):
        vt["HOMA_IR"] = vt.GLUKOZ_ACLIK * vt.INSULIN / 405.0
    # TG/HDL oranı
    if {"TG_ACLIK", "HDL"} <= set(vt.columns):
        vt["TG_HDL"] = vt.TG_ACLIK / vt.HDL
    # Yaş grubu ve BMI sınıfı
    vt["BMI_SINIF"] = pd.cut(vt.BMI, [0, 18.5, 25, 30, 35, 40, 100],
                             labels=["zayıf", "normal", "fazla", "obez1", "obez2", "obez3"], right=False)

    # ---- Yaz ---------------------------------------------------------------- #
    vt.to_parquet(BIRLESIK / "nhanes_birlesik.parquet", index=False)
    vt.to_csv(BIRLESIK / "nhanes_birlesik.csv", index=False, encoding="utf-8")

    # Sözlük
    sozluk = []
    for kavram, m in SECIM.items():
        for ham, (yeni, birim, acik) in m.items():
            sozluk.append({"sutun": yeni, "ham_ad": ham, "kaynak_dosya": kavram, "birim": birim, "aciklama": acik})
    sozluk += [{"sutun": "CRP_MGL", "ham_ad": "LBXCRP×10 | LBXHSCRP", "kaynak_dosya": "CRP/HSCRP", "birim": "mg/L", "aciklama": "birleştirilmiş; CRP_KAYNAK bayrağına bak"},
               {"sutun": "HOMA_IR", "ham_ad": "türetilmiş", "kaynak_dosya": "GLU+INS", "birim": "", "aciklama": "glukoz×insülin/405"},
               {"sutun": "KANONIK_SERI", "ham_ad": "türetilmiş", "kaynak_dosya": "—", "birim": "bool", "aciklama": "False = 2017-2018 (P_ ile ÇAKIŞIR). Havuzlanmış/eğilim analizinde True olanlar kullanılır"},
               {"sutun": "TG_HDL", "ham_ad": "türetilmiş", "kaynak_dosya": "TRIGLY+HDL", "birim": "", "aciklama": "TG/HDL"},
               {"sutun": "BMI_SINIF", "ham_ad": "türetilmiş", "kaynak_dosya": "BMX", "birim": "", "aciklama": "WHO sınıfları"}]
    pd.DataFrame(sozluk).drop_duplicates("sutun").to_csv(BIRLESIK / "degisken_sozlugu.csv", index=False, encoding="utf-8")

    # Kapsam
    sayisal = [c for c in vt.columns if c not in ("SEQN", "DONGU", "BMI_SINIF", "CRP_KAYNAK")]
    kapsam = vt.groupby("DONGU", observed=True)[sayisal].count()
    kapsam.to_csv(nh.CIKTI / "birlesik_kapsam.csv", encoding="utf-8")

    print("\n" + "=" * 78)
    print(f"BİRLEŞİK VERİ TABANI: {vt.shape[0]} satır × {vt.shape[1]} sütun")
    print("=" * 78)
    print("\nKapsam — döngü başına geçerli n (seçili sütunlar):")
    goster = ["BMI", "DXA_YAG_PCT", "URIK_ASIT", "OZMOLALITE", "SODYUM", "ALT", "GGT",
              "GLUKOZ_ACLIK", "INSULIN", "TG_ACLIK", "HDL", "CRP_MGL", "HBA1C"]
    print(kapsam[[c for c in goster if c in kapsam.columns]].to_string())
    print(f"\nDosyalar: {BIRLESIK}")


if __name__ == "__main__":
    main()
