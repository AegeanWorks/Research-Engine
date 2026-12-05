"""
NHANES indirme ve yükleme modülü.
Obezite Mekanizma Projesi · 07_ANALIZ

GUIDELINE uyumu:
  - K1  : Ham veriden hesaplanır; yayımlanmış özet tablolar yalnızca doğrulama için.
  - §5.1: Her indirme kaydedilir (URL, tarih, bayt, SHA256) → cikti/indirme-kaydi.csv
  - §8  : Analiz planı veri işlenmeden önce yazılır; bu modül yalnızca veri sağlar.

NHANES dosya yolu deseni (2026-09 itibarıyla doğrulanmış):
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{YIL}/DataFiles/{DOSYA}.xpt
Not: /Nchs/Nhanes/{YIL}-{YIL2}/{DOSYA}.XPT deseni ~20 KB'lık hata sayfası döndürür.
"""

from __future__ import annotations

import hashlib
import io
import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat
import requests

# --------------------------------------------------------------------------- #
# Yollar
# --------------------------------------------------------------------------- #

KOK = Path(__file__).resolve().parents[1]          # 07_ANALIZ
HAM = KOK / "veri" / "ham"
CIKTI = KOK / "cikti"
for _p in (HAM, CIKTI):
    _p.mkdir(parents=True, exist_ok=True)

INDIRME_KAYDI = CIKTI / "indirme-kaydi.csv"

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yil}/DataFiles/{dosya}.xpt"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

# Gerçek XPT dosyaları en az bu kadar büyüktür; altı hata sayfasıdır.
MIN_BAYT = 50_000


# --------------------------------------------------------------------------- #
# Döngü tanımları
# --------------------------------------------------------------------------- #

@dataclass(frozen=True)
class Dongu:
    """Bir NHANES döngüsü."""
    ad: str          # "2017-2018"
    yil: str         # URL'deki klasör yılı
    ek: str          # dosya soneki: "_J"; boş veya "P_" öneki için ozel=True
    orta_nokta: float  # analiz için döngünün orta yılı
    onek: str = ""   # "P_" gibi önekler

    def dosya(self, temel: str) -> str:
        """BMX + _J -> BMX_J ; BMX + P_ -> P_BMX"""
        return f"{self.onek}{temel}{self.ek}"


# Sürekli NHANES döngüleri. 1999-2000'de sonek yoktur.
DONGULER: list[Dongu] = [
    Dongu("1999-2000", "1999", "",    1999.5),
    Dongu("2001-2002", "2001", "_B",  2001.5),
    Dongu("2003-2004", "2003", "_C",  2003.5),
    Dongu("2005-2006", "2005", "_D",  2005.5),
    Dongu("2007-2008", "2007", "_E",  2007.5),
    Dongu("2009-2010", "2009", "_F",  2009.5),
    Dongu("2011-2012", "2011", "_G",  2011.5),
    Dongu("2013-2014", "2013", "_H",  2013.5),
    Dongu("2015-2016", "2015", "_I",  2015.5),
    Dongu("2017-2018", "2017", "_J",  2017.5),
    # 2017-Mart 2020 pandemi öncesi birleşik dosya (3.2 yıllık ağırlık taşır)
    Dongu("2017-Mar2020", "2017", "", 2018.6, onek="P_"),
    Dongu("2021-2023", "2021", "_L",  2022.5),
]

DONGU_ADI = {d.ad: d for d in DONGULER}


# --------------------------------------------------------------------------- #
# İndirme
# --------------------------------------------------------------------------- #

def _kaydet_indirme(satir: dict) -> None:
    df = pd.DataFrame([satir])
    if INDIRME_KAYDI.exists():
        df.to_csv(INDIRME_KAYDI, mode="a", header=False, index=False, encoding="utf-8")
    else:
        df.to_csv(INDIRME_KAYDI, index=False, encoding="utf-8")


def indir(temel: str, dongu: Dongu, zorla: bool = False) -> Path | None:
    """
    Tek bir NHANES XPT dosyasını indirir. Zaten varsa tekrar indirmez.
    Dosya yoksa (404) veya şüpheli küçükse None döner — bu bir hata değil,
    o döngüde o dosyanın bulunmadığı anlamına gelir ve kayda geçer.
    """
    ad = dongu.dosya(temel)
    hedef = HAM / f"{ad}.xpt"

    if hedef.exists() and not zorla and hedef.stat().st_size >= MIN_BAYT:
        return hedef

    url = BASE.format(yil=dongu.yil, dosya=ad)
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=120)
    except Exception as e:                                    # ağ hatası
        _kaydet_indirme({"tarih": date.today().isoformat(), "dosya": ad,
                         "dongu": dongu.ad, "url": url, "durum": f"AG_HATASI: {e}",
                         "bayt": 0, "sha256": ""})
        return None

    if r.status_code != 200 or len(r.content) < MIN_BAYT:
        _kaydet_indirme({"tarih": date.today().isoformat(), "dosya": ad,
                         "dongu": dongu.ad, "url": url,
                         "durum": f"YOK (HTTP {r.status_code}, {len(r.content)} bayt)",
                         "bayt": len(r.content), "sha256": ""})
        return None

    hedef.write_bytes(r.content)
    _kaydet_indirme({"tarih": date.today().isoformat(), "dosya": ad,
                     "dongu": dongu.ad, "url": url, "durum": "OK",
                     "bayt": len(r.content),
                     "sha256": hashlib.sha256(r.content).hexdigest()})
    return hedef


def yukle(temel: str, dongu: Dongu) -> pd.DataFrame | None:
    """
    XPT dosyasını indirip DataFrame olarak döndürür. Döngü sütunları eklenir.

    Not: Bazı NHANES dosyalarının DEĞİŞKEN ETİKETLERİNDE Windows-1252 baytları
    var (ör. 0x92 kıvrık kesme). Etiketler analize girmiyor ama pyreadstat
    okurken çözmeye çalışıp hata veriyor. Kodlamayı sırayla deniyoruz.
    """
    yol = indir(temel, dongu)
    if yol is None:
        return None
    son_hata = None
    for enc in (None, "latin1", "cp1252"):
        try:
            if enc is None:
                df, _meta = pyreadstat.read_xport(str(yol))
            else:
                df, _meta = pyreadstat.read_xport(str(yol), encoding=enc)
            break
        except UnicodeDecodeError as e:
            son_hata = e
            continue
    else:
        raise RuntimeError(f"{yol.name}: kodlama çözülemedi ({son_hata})")

    df.columns = [c.upper() for c in df.columns]
    df["DONGU"] = dongu.ad
    df["ORTA_NOKTA"] = dongu.orta_nokta
    return df


def yukle_hepsi(temel: str, donguler: list[Dongu] | None = None) -> pd.DataFrame:
    """Bir dosyayı tüm döngüler için indirir ve birleştirir."""
    donguler = donguler or DONGULER
    parcalar = [d for d in (yukle(temel, c) for c in donguler) if d is not None]
    if not parcalar:
        raise RuntimeError(f"{temel}: hiçbir döngüde bulunamadı")
    return pd.concat(parcalar, ignore_index=True)


# --------------------------------------------------------------------------- #
# ESKİ NHANES (sabit genişlikli ASCII) — NHANES III / II / I
# --------------------------------------------------------------------------- #

ESKI = HAM / "eski"
ESKI.mkdir(parents=True, exist_ok=True)


def _indir_buyuk(url: str, hedef: Path, zorla: bool = False) -> Path:
    """Büyük dosyayı akışla indirir, SHA256 kaydeder. Varsa tekrar indirmez."""
    if hedef.exists() and not zorla and hedef.stat().st_size > MIN_BAYT:
        return hedef
    h = hashlib.sha256()
    with requests.get(url, headers={"User-Agent": UA}, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(hedef, "wb") as f:
            for parca in r.iter_content(chunk_size=1 << 20):
                f.write(parca); h.update(parca)
    _kaydet_indirme({"tarih": date.today().isoformat(), "dosya": hedef.name,
                     "dongu": "eski", "url": url, "durum": "OK",
                     "bayt": hedef.stat().st_size, "sha256": h.hexdigest()})
    return hedef


def sabit_genislik_oku(yol: Path, kolonlar: dict[str, tuple[int, int]],
                       satir_sec=None) -> pd.DataFrame:
    """
    Sabit genişlikli dosyayı okur.
    kolonlar: {"AD": (baslangic, bitis)} — SAS INPUT'taki 1-tabanlı, kapsayıcı konumlar.
    Değerler boş/nokta ise NaN. Sayıya çevrilebilenler float olur.
    """
    colspecs = [(b - 1, e) for (b, e) in kolonlar.values()]
    df = pd.read_fwf(yol, colspecs=colspecs, names=list(kolonlar.keys()),
                     dtype=str, encoding="latin1")
    for c in df.columns:
        s = df[c].str.strip()
        s = s.replace({"": None, ".": None})
        df[c] = pd.to_numeric(s, errors="coerce")
    return df


# ---- NHANES III (1988-1994) -------------------------------------------------- #
# Konumlar: wwwn.cdc.gov/nchs/data/nhanes3/1a/{adult,exam}.sas INPUT bloğundan.
N3_URL = "https://wwwn.cdc.gov/nchs/data/nhanes3/1a/{dosya}.dat"
N3_ADULT = {"SEQN": (1, 5), "HSSEX": (15, 15), "HSAGEIR": (18, 19),
            "HSAGEU": (20, 20), "SDPPHASE": (42, 42), "SDPPSU6": (43, 43),
            "SDPSTRA6": (44, 45), "WTPFEX6": (61, 69)}
N3_EXAM = {"SEQN": (1, 5), "BMPWT": (1508, 1513), "BMPBMI": (1524, 1527),
           "BMPHT": (1528, 1532), "PEPPREG": (1625, 1625)}


def nhanes3_yukle() -> pd.DataFrame:
    """
    NHANES III yetişkin + muayene dosyalarını indirir, birleştirir.
    Sürekli NHANES ile aynı sütun adlarına çevirir:
      RIAGENDR, RIDAGEYR, W (=WTPFEX6), SDMVSTRA, SDMVPSU, BMXBMI, RIDEXPRG
    ve DONGU / ORTA_NOKTA ekler. SDPPHASE korunur (1 = 1988-91, 2 = 1991-94).
    """
    adult = sabit_genislik_oku(_indir_buyuk(N3_URL.format(dosya="adult"), ESKI / "n3_adult.dat"), N3_ADULT)
    exam = sabit_genislik_oku(_indir_buyuk(N3_URL.format(dosya="exam"), ESKI / "n3_exam.dat"), N3_EXAM)
    df = adult.merge(exam, on="SEQN", how="inner")
    df = df.rename(columns={"HSSEX": "RIAGENDR", "HSAGEIR": "RIDAGEYR",
                            "WTPFEX6": "W", "SDPSTRA6": "SDMVSTRA",
                            "SDPPSU6": "SDMVPSU", "BMPBMI": "BMXBMI",
                            "PEPPREG": "RIDEXPRG"})
    # Yaş birimi ay ise (HSAGEU==1) yetişkin değildir; yıl (2) tut.
    df = df[df.HSAGEU == 2]
    df["DONGU"] = "1988-1994"
    df["ORTA_NOKTA"] = 1991.0
    # Faz alt döngüleri
    df["DONGU_FAZ"] = df.SDPPHASE.map({1: "1988-1991", 2: "1991-1994"})
    df["ORTA_NOKTA_FAZ"] = df.SDPPHASE.map({1: 1989.5, 2: 1992.5})
    return df


# ---- NHANES III (1988-1994) — LABORATUVAR (lab.dat) ------------------------- #
# Konumlar: wwwn.cdc.gov/nchs/data/nhanes3/1a/lab.sas INPUT bloğu (2026-09-22 çıkarıldı).
# Sürekli NHANES birleşik veri tabanı sütun adlarına çevrilir.
N3_LAB = {"SEQN": (1, 5), "WTPFSD6": (95, 103), "PHPFAST": (1263, 1267),
          "TCP": (1598, 1600), "TGP": (1606, 1609), "HDP": (1622, 1624), "CRP": (1667, 1671),
          "NAPSI": (1715, 1719), "SKPSI": (1720, 1723), "CLPSI": (1724, 1728), "PSP": (1740, 1743),
          "UAP": (1749, 1752), "SGP": (1758, 1760), "BUP": (1766, 1768), "TBP": (1774, 1777),
          "CEP": (1784, 1787), "ASPSI": (1821, 1823), "ATPSI": (1824, 1826), "GGPSI": (1827, 1830),
          "LDPSI": (1831, 1834), "APPSI": (1835, 1838), "AMP": (1846, 1848), "OSPSI": (1858, 1860),
          "GHP": (1861, 1864), "G1P": (1866, 1870), "C1P": (1896, 1900), "I1P": (1918, 1923)}
N3_LAB_AD = {"WTPFSD6": "W_ACLIK", "PHPFAST": "ACLIK_SAAT",
             "TCP": "TOTAL_KOL", "TGP": "TG_ACLIK", "HDP": "HDL", "CRP": "CRP_MGDL_HAM",
             "NAPSI": "SODYUM", "SKPSI": "POTASYUM", "CLPSI": "KLORUR", "PSP": "FOSFOR",
             "UAP": "URIK_ASIT", "SGP": "GLUKOZ_RASTGELE", "BUP": "BUN", "TBP": "BILIRUBIN",
             "CEP": "KREATININ", "ASPSI": "AST", "ATPSI": "ALT", "GGPSI": "GGT",
             "LDPSI": "LDH", "APPSI": "ALP", "AMP": "ALBUMIN", "OSPSI": "OZMOLALITE",
             "GHP": "HBA1C", "G1P": "GLUKOZ_ACLIK", "C1P": "C_PEPTID", "I1P": "INSULIN"}


def nhanes3_lab_yukle() -> pd.DataFrame:
    """NHANES III lab.dat -> birleşik veri tabanı adlarıyla. Sentinel (8888/88888) -> NaN."""
    lab = sabit_genislik_oku(_indir_buyuk(N3_URL.format(dosya="lab"), ESKI / "n3_lab.dat"), N3_LAB)
    lab = lab.rename(columns=N3_LAB_AD)
    # NHANES III boş/uygulanamaz kodları: alan genişliğine göre 888, 8888, 88888 vb.
    for c in lab.columns:
        if c == "SEQN":
            continue
        s = lab[c]
        lab[c] = s.where(~s.astype(str).str.fullmatch(r"8+(\.8+)?"), np.nan) if s.dtype == object else s
        lab.loc[lab[c] >= 8880, c] = np.nan            # 8888, 88888, 888888
        lab.loc[(lab[c] >= 888) & (c in ("SODYUM", "KLORUR", "OZMOLALITE", "GLUKOZ_RASTGELE", "TOTAL_KOL", "HDL", "BUN", "ALT", "AST", "FOSFOR", "ALBUMIN")), c] = np.nan
    lab["CRP_MGL"] = lab.CRP_MGDL_HAM * 10.0
    lab["CRP_KAYNAK"] = "NHANES3_CRP_mgdl_x10"
    return lab


def nhanes3_birlesik() -> pd.DataFrame:
    """NHANES III demografi+antropometri (nhanes3_yukle) + lab, sürekli NHANES şemasıyla."""
    a = nhanes3_yukle().rename(columns={"RIAGENDR": "CINSIYET", "RIDAGEYR": "YAS", "W": "W_MEC",
                                        "SDMVSTRA": "TABAKA", "SDMVPSU": "PSU", "BMXBMI": "BMI",
                                        "RIDEXPRG": "GEBE"})
    lab = nhanes3_lab_yukle()
    df = a.merge(lab, on="SEQN", how="left")
    df["HOMA_IR"] = df.GLUKOZ_ACLIK * df.INSULIN / 405.0
    df["TG_HDL"] = df.TG_ACLIK / df.HDL
    return df


# ---- NHANES II (1976-1980) — Anthropometry tape 5301 ------------------------ #
# Konumlar: wwwn.cdc.gov/nchs/data/nhanes2/DU5301.sas INPUT bloğu.
# Ondalıklar ÖRTÜK (SAS dosyasında belirtilmemiş; ham veriden doğrulandı 2026-09-21):
#   N2BM0412 = kilo, kg × 100        N2BM0418 = boy, cm × 10
#   (N2BM0407 = lb × 100, N2BM0422 = in × 10 — kullanılmıyor)
# BMI değişkeni YOK — hesaplanır. Gebelik değişkeni bu dosyada YOK (→ sınırlama).
N2_URL = "https://wwwn.cdc.gov/nchs/data/nhanes2/DU5301.txt"
# SEX: konum 55 (N2BM0055). Konum 255 de "Q4 SEX" etiketli ama boy/kilo ile tutarsız
# (%81 "erkek" veriyor); 55 doğrulandı: erkek 174.6 cm, kadın 161.1 cm.
N2_KOL = {"SEQN": (1, 5), "EXAMSTAT": (36, 36), "AGE": (190, 191), "SEX": (55, 55),
          "WT_FINAL": (282, 287), "STRATA": (324, 325), "PSU": (326, 326),
          "KG100": (412, 416), "KGIMP": (417, 417), "CM10": (418, 421), "CMIMP": (425, 425)}


def nhanes2_yukle() -> pd.DataFrame:
    """NHANES II antropometri dosyasını indirir, BMI hesaplar, sürekli NHANES sütun adlarına çevirir."""
    df = sabit_genislik_oku(_indir_buyuk(N2_URL, ESKI / "n2_DU5301.txt"), N2_KOL)
    df["BMXWT"] = df.KG100 / 100.0
    df["BMXHT"] = df.CM10 / 10.0
    df["BMXBMI"] = df.BMXWT / (df.BMXHT / 100.0) ** 2
    df = df.rename(columns={"SEX": "RIAGENDR", "AGE": "RIDAGEYR", "WT_FINAL": "W",
                            "STRATA": "SDMVSTRA", "PSU": "SDMVPSU"})
    df["RIDEXPRG"] = float("nan")          # bu dosyada yok
    df["DONGU"] = "1976-1980"
    df["ORTA_NOKTA"] = 1978.0
    return df


# ---- NHANES I (1971-1974) — Anthropometry tape 4111 ------------------------- #
# Konumlar: wwwn.cdc.gov/nchs/data/nhanes1/DU4111.sas.
# Etiketler ondalığı AÇIKÇA söylüyor: kg "XXX.XX-DECIMAL NOT SHOWN" (×100),
# cm "XXX.X-DECIMAL NOT SHOWN" (×10).
# Örneklem ağırlığı: N1BM0176 "ALL SAMPLE PERSONS-LOCATIONS 1-65" — 1971-74 beslenme
# muayenesi (1-74 yaş, tüm örneklem). Diğer ağırlıklar (detaylı/66-100) farklı alt tasarımlar.
N1_URL = "https://wwwn.cdc.gov/nchs/data/nhanes1/DU4111.txt"
N1_KOL = {"SEQN": (1, 5), "SEX": (104, 104), "AGE": (144, 145),
          "W_ALL65": (176, 181), "STRATA": (194, 195), "PSU": (196, 198),
          "KG100": (260, 264), "KGIMP": (265, 265), "CM10": (266, 269), "CMIMP": (273, 273)}


def nhanes1_yukle() -> pd.DataFrame:
    df = sabit_genislik_oku(_indir_buyuk(N1_URL, ESKI / "n1_DU4111.txt"), N1_KOL)
    df["BMXWT"] = df.KG100 / 100.0
    df["BMXHT"] = df.CM10 / 10.0
    df["BMXBMI"] = df.BMXWT / (df.BMXHT / 100.0) ** 2
    df = df.rename(columns={"SEX": "RIAGENDR", "AGE": "RIDAGEYR", "W_ALL65": "W",
                            "STRATA": "SDMVSTRA", "PSU": "SDMVPSU"})
    df["RIDEXPRG"] = float("nan")          # bu dosyada yok
    df["DONGU"] = "1971-1974"
    df["ORTA_NOKTA"] = 1972.5
    return df


# --------------------------------------------------------------------------- #
# Ağırlıklı istatistikler
# --------------------------------------------------------------------------- #

def agirlikli_yuzdelik(x, w, q):
    """
    Ağırlıklı yüzdelik. q: 0-1 arası tek değer veya dizi.
    Yöntem: kümülatif ağırlığın orta noktası üzerinde doğrusal interpolasyon
    (survey literatüründe standart; R'daki Hmisc::wtd.quantile ile uyumlu).
    """
    import numpy as np
    x = np.asarray(x, dtype=float)
    w = np.asarray(w, dtype=float)
    ok = np.isfinite(x) & np.isfinite(w) & (w > 0)
    x, w = x[ok], w[ok]
    if x.size == 0:
        return np.nan if np.isscalar(q) else np.full(np.size(q), np.nan)
    s = np.argsort(x)
    x, w = x[s], w[s]
    kum = np.cumsum(w)
    # ağırlık aralığının orta noktası
    p = (kum - 0.5 * w) / w.sum()
    return np.interp(q, p, x)


def agirlikli_ortalama(x, w):
    import numpy as np
    x = np.asarray(x, dtype=float); w = np.asarray(w, dtype=float)
    ok = np.isfinite(x) & np.isfinite(w) & (w > 0)
    return np.average(x[ok], weights=w[ok]) if ok.any() else np.nan


def agirlikli_moment(x, w, derece: int):
    """
    Ağırlıklı merkezi moment tabanlı ölçüler.
    derece=2 -> varyans, 3 -> çarpıklık (skewness), 4 -> basıklık (kurtosis, fazlalık)
    """
    import numpy as np
    x = np.asarray(x, dtype=float); w = np.asarray(w, dtype=float)
    ok = np.isfinite(x) & np.isfinite(w) & (w > 0)
    x, w = x[ok], w[ok]
    if x.size < 4:
        return np.nan
    mu = np.average(x, weights=w)
    m2 = np.average((x - mu) ** 2, weights=w)
    if derece == 2:
        return m2
    mk = np.average((x - mu) ** derece, weights=w)
    if derece == 3:
        return mk / m2 ** 1.5
    if derece == 4:
        return mk / m2 ** 2 - 3.0
    raise ValueError("derece 2, 3 veya 4 olmalı")


# --------------------------------------------------------------------------- #
# Bootstrap (tasarım-duyarlı, basitleştirilmiş)
# --------------------------------------------------------------------------- #

def tabakali_bootstrap_gd(df, deger, agirlik, tabaka, kume, istatistik,
                          n_tekrar: int = 400, tohum: int = 20260921,
                          alpha: float = 0.05):
    """
    NHANES tasarımına yaklaşık güven aralığı: tabaka içinde PSU'ları
    yerine koyarak yeniden örnekler (rescaled bootstrap'in basit hâli).

    UYARI: Bu, Taylor serisi linearizasyonunun tam karşılığı DEĞİLDİR.
    Nokta tahminleri kesindir; GA'lar yaklaşıktır ve genelde hafif dardır.
    Yayına gidecek bir sonuç için R survey / SUDAAN ile doğrulanmalıdır.
    """
    import numpy as np
    rng = np.random.default_rng(tohum)
    d = df[[deger, agirlik, tabaka, kume]].dropna()
    tahminler = []
    gruplar = {s: g for s, g in d.groupby(tabaka, observed=True)}
    for _ in range(n_tekrar):
        parcalar = []
        for _s, g in gruplar.items():
            psu = g[kume].unique()
            if len(psu) < 2:
                parcalar.append(g)
                continue
            secim = rng.choice(psu, size=len(psu), replace=True)
            parcalar.append(pd.concat([g[g[kume] == p] for p in secim]))
        ornek = pd.concat(parcalar)
        tahminler.append(istatistik(ornek[deger].values, ornek[agirlik].values))
    t = np.asarray(tahminler, dtype=float)
    t = t[np.isfinite(t)]
    if t.size == 0:
        return (np.nan, np.nan)
    return (float(np.percentile(t, 100 * alpha / 2)),
            float(np.percentile(t, 100 * (1 - alpha / 2))))


if __name__ == "__main__":
    # Hızlı duman testi
    d = DONGU_ADI["2017-2018"]
    df = yukle("BMX", d)
    print(f"BMX_J: {df.shape[0]} satır, {df.shape[1]} sütun")
    print(df[["SEQN", "BMXBMI", "BMXWT", "BMXHT"]].head())
