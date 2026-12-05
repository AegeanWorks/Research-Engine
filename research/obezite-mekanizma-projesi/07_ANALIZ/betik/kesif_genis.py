"""
GENİŞ NHANES KEŞFİ — hangi kavram hangi döngüde, hangi dosya adıyla var?

Mevcut birleşik VT yalnızca 11 kavram taşıyor (demografi + antropometri + rutin
biyokimya). Projenin en zayıf katmanı L1 (MARUZİYET): çevresel kimyasallar,
ilaç kullanımı, endokrin eksen ve davranış dosyalarının hiçbiri çekilmedi.

Bu betik SONUÇ ÜRETMEZ — yalnızca kapsam haritası çıkarır.
Çıktı: cikti/nhanes_kapsam_genis.csv

TEKNİK NOT (INDEX §4.1): HEAD güvenilmez (gzip, Content-Length: 20).
Dosya varlığı akışlı GET + SAS XPT imzasıyla sınanır.
"""
from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

import nhanes as nh

XPT_IMZA = b"HEADER RECORD*******LIBRARY HEADER RECORD"

# Kavram -> aday temel adlar (sonek/önek EKLENMEDEN, sırayla denenir).
# Eski döngülerde adlar "LABxx"/"Lxx" biçiminde; sonra anlamlı kısaltmaya geçildi.
ADAYLAR: dict[str, list[str]] = {
    # ---------------- ANKET / DAVRANIŞ ----------------
    "RXQ_RX":  ["RXQ_RX"],                       # reçeteli ilaç — VA-03e için ZORUNLU
    "RXQ_DRUG": ["RXQ_DRUG"],                    # ilaç kod sözlüğü (döngüsüz olabilir)
    "PAQ":     ["PAQ"],                          # fiziksel aktivite
    "SLQ":     ["SLQ"],                          # uyku — H08 elendi ama birey düzeyi lazım
    "WHQ":     ["WHQ"],                          # kilo öyküsü — VA-06
    "SMQ":     ["SMQ"],                          # sigara — H26
    "ALQ":     ["ALQ"],                          # alkol
    "DIQ":     ["DIQ"],                          # diyabet
    "BPQ":     ["BPQ"],                          # tansiyon/kolesterol ilaçları
    "MCQ":     ["MCQ"],                          # tıbbi durumlar
    "OSQ":     ["OSQ"],                          # osteoporoz/kırık — H33 gravitostat
    "DPQ":     ["DPQ"],                          # depresyon (PHQ-9)
    "FSQ":     ["FSQ"],                          # gıda güvencesizliği
    "DBQ":     ["DBQ"],                          # diyet davranışı
    "OCQ":     ["OCQ"],                          # meslek — H23 iş kaynaklı harcama
    "HUQ":     ["HUQ"],                          # sağlık hizmeti kullanımı
    "SXQ":     ["SXQ"],
    "RHQ":     ["RHQ"],                          # üreme sağlığı
    # ---------------- MUAYENE ----------------
    "BPX":     ["BPX", "BPXO"],                  # kan basıncı
    "LUX":     ["LUX"],                          # karaciğer elastografi + CAP (2017+) — doğrudan steatoz
    "DXXFEM":  ["DXXFEM"],                       # femur KMY — gravitostat
    "DXXSPN":  ["DXXSPN"],                       # omurga KMY
    "DXXAG":   ["DXXAG"],                        # android/gynoid yağ dağılımı
    # ---------------- ENDOKRİN / METABOLİK ----------------
    "THYROD":  ["THYROD", "L40T4", "LAB18T4"],   # TSH, T4, T3 — H32 (BMR) için KRİTİK, hiç bakılmadı
    "TST":     ["TST", "TESTOST"],               # testosteron, estradiol, SHBG
    "VID":     ["VID", "VITD", "L06VID"],        # D vitamini
    "FOLATE":  ["FOLATE", "FOLFMS", "L06FOL"],   # serum/RBC folat
    "FOLDS":   ["FOLDS"],
    "B12":     ["B12", "VITB12"],
    "FERTIN":  ["FERTIN", "FETIB", "L06TFR"],    # ferritin / demir
    "CBC":     ["CBC", "L25", "LAB25"],          # tam kan sayımı
    "UIO":     ["UIO", "L06UIO"],                # idrar iyot — tiroid ekseni
    "CUSEZN":  ["CUSEZN"],                       # bakır, selenyum, çinko
    "APOB":    ["APOB"],
    "UCFLOW":  ["UCFLOW"],
    "ALB_CR":  ["ALB_CR", "L16"],                # idrar albumin/kreatinin
    "HEPB_S":  ["HEPB_S"],
    "IHGEM":   ["IHGEM"],                        # cıva türleri
    # ---------------- ÇEVRESEL MARUZİYET (L1 — projenin en büyük boşluğu) ----------------
    "PHTHTE":  ["PHTHTE", "L24PH", "PHPYPA"],    # ftalatlar (idrar) — obesojen adayı
    "EPHPP":   ["EPHPP", "EPH", "L24EPH"],       # BPA, triklosan, parabenler
    "PFAS":    ["PFAS", "PFC", "L24PFC", "SSPFAS"],   # perflorolu bileşikler
    "PBCD":    ["PBCD", "L06BMT", "IHG"],        # kan kurşun/kadmiyum/cıva
    "UM":      ["UM", "UHM", "L06UHM"],          # idrar ağır metaller
    "UTAS":    ["UTAS", "UTASS"],                # idrar arsenik (toplam/türler)
    "PERNT":   ["PERNT", "UCPERNT"],             # perklorat, nitrat, tiyosiyanat — tiroid bloke edici
    "COT":     ["COT", "L06COT"],                # kotinin
    "OPD":     ["OPD", "L26OPD", "SSOP"],        # organofosfat pestisitler
    "UPHOPM":  ["UPHOPM"],
    "PP":      ["PP", "UPP"],                    # piretroid/herbisit metabolitleri
    "VOCWB":   ["VOCWB", "L04VOC", "UVOC"],      # uçucu organik bileşikler
    "PCBPOL":  ["PCBPOL", "SSPCB", "L28POC", "PSTPOL"],  # PCB / organoklorlu pestisit
    "BFRPOL":  ["BFRPOL", "L28NPB", "BFRPOL"],   # bromlu alev geciktiriciler
    "AAS":     ["AMDGYD", "AAS"],                # akrilamid
    "SSDFR":   ["SSDFR"],
    "FORMAL":  ["FORMAL"],
    "ETHOX":   ["ETHOX"],                        # etilen oksit
    "DEET":    ["SSDEET", "DEET"],
    # ---------------- DİYET ----------------
    "DR1TOT":  ["DR1TOT", "DRXTOT"],
    "DR2TOT":  ["DR2TOT"],
    "DSQTOT":  ["DSQTOT"],                       # takviyeler
    "DR1IFF":  ["DR1IFF", "DRXIFF"],             # BİREYSEL BESİN — niasin kaynağı ayrıştırması (VA-17d)
    "DSBI":    ["DSBI"],
    "FFQRAW":  ["FFQRAW"],
}


# ⚠ CDC eşzamanlı istekleri KISITLIYOR. İlk sürüm 16 iş parçacığıyla çalıştırıldığında
#   zaten indirilmiş dosyalar (DR1TOT dahil) "yok" göründü — sessiz yanlış sonuç.
#   Çözüm: düşük eşzamanlılık + yeniden deneme + üstel bekleme + yerel önbellek kontrolü.
ES_ZAMANLI = 4
DENEME = 3


def var_mi(url: str, ad: str) -> bool:
    # 1) Yerel önbellek: zaten indirilmişse ağa hiç gitme
    yerel = nh.HAM / f"{ad}.xpt"
    if yerel.exists() and yerel.stat().st_size >= nh.MIN_BAYT:
        return True
    # 2) Ağ — yeniden denemeli
    for deneme in range(DENEME):
        try:
            with requests.get(url, headers={"User-Agent": nh.UA, "Accept-Encoding": "identity"},
                              timeout=45, stream=True) as r:
                if r.status_code == 404:
                    return False                      # kesin yok, tekrar deneme
                if r.status_code != 200:
                    time.sleep(1.5 * (deneme + 1)); continue   # 403/429/5xx -> bekle
                return next(r.iter_content(chunk_size=256), b"").startswith(XPT_IMZA)
        except Exception:
            time.sleep(1.5 * (deneme + 1))
    return False


def isle(arg):
    dongu, kavram, adaylar = arg
    for temel in adaylar:
        ad = dongu.dosya(temel)
        if var_mi(nh.BASE.format(yil=dongu.yil, dosya=ad), ad):
            return {"dongu": dongu.ad, "kavram": kavram, "dosya": ad}
    return {"dongu": dongu.ad, "kavram": kavram, "dosya": ""}


def main():
    isler = [(d, k, a) for d in nh.DONGULER for k, a in ADAYLAR.items()]
    print(f"Sorgu sayısı: {len(isler)}  ({len(ADAYLAR)} kavram × {len(nh.DONGULER)} döngü)")
    print("Akışlı GET + XPT imzası ile sınanıyor...\n")

    with ThreadPoolExecutor(max_workers=ES_ZAMANLI) as ex:
        satirlar = list(ex.map(isle, isler))

    # Akıl sağlığı kontrolü: bildiğimiz dosyalar bulunamadıysa kısıtlama olmuştur
    kontrol = [s for s in satirlar if s["kavram"] == "DR1TOT" and s["dosya"]]
    if len(kontrol) < 8:
        print("\n⚠⚠ UYARI: DR1TOT 8'den az döngüde bulundu. Bu İMKANSIZ "
              "(dosyalar yerelde mevcut). CDC kısıtlaması olası — sonuçlara GÜVENME.\n")

    df = pd.DataFrame(satirlar)
    df.to_csv(nh.CIKTI / "nhanes_kapsam_genis.csv", index=False, encoding="utf-8")

    piv = df.pivot(index="kavram", columns="dongu", values="dosya")
    piv = piv[[d.ad for d in nh.DONGULER]]
    var = (piv != "").sum(axis=1).sort_values(ascending=False)

    print("=" * 78)
    print("KAPSAM — kaç döngüde bulundu (12 üzerinden)")
    print("=" * 78)
    for k, n in var.items():
        isaret = "✓" if n >= 8 else ("~" if n >= 3 else ("·" if n else "✗"))
        donguler = [c for c in piv.columns if piv.loc[k, c]]
        aralik = f"{donguler[0]} → {donguler[-1]}" if donguler else "—"
        print(f"  {isaret} {k:10s} {n:2d}/12   {aralik}")

    print(f"\nHiç bulunamayan: {list(var[var == 0].index)}")
    print(f"\nÇıktı: {nh.CIKTI / 'nhanes_kapsam_genis.csv'}")


if __name__ == "__main__":
    main()
