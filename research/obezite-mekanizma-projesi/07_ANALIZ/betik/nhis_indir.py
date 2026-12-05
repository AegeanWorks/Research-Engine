"""
NHIS — SEÇİLMİŞ DOSYALARIN YEREL İNDİRİLMESİ

HEDEF: [VA-01](../../02_LITERATUR/veri-aciklari.md) — projenin EN YÜKSEK öncelikli
veri açığı. ABD'de 1980-88 penceresinde ÖLÇÜMLÜ ulusal antropometri yok
(NHANES II 1980'de bitiyor, NHANES III 1988'de başlıyor). BRFSS ham dosyaları
HTTP 403 verdi.

NHIS bir köprü OLABİLİR:
  1976 HLTHHABS  — Health Habits eki
  1985 HPDPSMKG  — Health Promotion & Disease Prevention eki
  1990 HPDPSAMP  — aynı ekin 1990 dalgası
  1997+ samadult — Sample Adult (AHEIGHT/AWEIGHT düzenli)

⚠⚠ NHIS ÖZ-BİLDİRİMDİR (D3z). VA-01'i KAPATMAZ.
   Ölçümlü seriyle aynı sınıfta değildir ve öz-bildirim yanlılığı zamanla
   değişirse SAHTE eğilim üretir. Kullanımı yalnızca:
     (a) kırılmanın yılını daraltmak için YÖN kontrolü,
     (b) NHANES ile ÇAKIŞAN yıllarda yanlılığın kendisini ölçmek
         (1988-94 ve 1999+ hem NHANES hem NHIS var -> yanlılık tahmin edilebilir).
   (b) olmadan (a) yapılmamalıdır.

⚠ TEKNİK: NHIS arşivleri `.zip` uzantılı ama **KENDİ KENDİNE AÇILAN EXE**
  (ilk baytlar `MZ`, `PK` değil). `content[:2] == b"PK"` kontrolü bunları
  yanlışlıkla eler. Python `zipfile` merkezi dizini sonda aradığı için
  doğrudan açabiliyor — imza kontrolü YAPILMAMALI.

⚠ SÜTUN DÜZENİ: 1996 ve öncesi için yıl klasörlerinde dokümantasyon YOK;
  sabit genişlikli .DAT'ları çözmek için NCHS'in ayrı layout belgeleri gerekir.
  Bu betik veriyi İNDİRİR, ÇÖZMEZ. Ayrıştırma -> VA-01b.
"""
from __future__ import annotations

import io
import zipfile

import pandas as pd
import requests

import nhanes as nh

NHIS = nh.KOK / "veri" / "nhis"
NHIS.mkdir(parents=True, exist_ok=True)
KOK = "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/"
UA = {"User-Agent": nh.UA}

HEDEF = [
    (1976, "HLTHHABS.zip", "Health Habits eki — boy/kilo ihtimali"),
    (1976, "PERSONSX.zip", "kişi dosyası"),
    (1985, "HPDPSMKG.zip", "Health Promotion & Disease Prevention"),
    (1985, "PERSONSX.zip", "kişi dosyası"),
    (1986, "VITAMINS.zip", "vitamin/takviye eki — H34 için ilgi çekici"),
    (1990, "HPDPSAMP.zip", "HPDP 1990 dalgası"),
    (1990, "PERSONSX.zip", "kişi dosyası"),
    (1997, "samadult.zip", "Sample Adult — AHEIGHT/AWEIGHT"),
    (1997, "readme.txt", "dokümantasyon"),
    (2000, "samadult.zip", "Sample Adult"),
    (2005, "samadult.zip", "Sample Adult"),
    (2010, "samadult.zip", "Sample Adult"),
    (2015, "samadult.zip", "Sample Adult"),
    (2018, "samadult.zip", "Sample Adult"),
]


def main():
    print("=" * 84); print("NHIS — SEÇİLMİŞ DOSYALARIN İNDİRİLMESİ"); print("=" * 84)
    satir = []
    for yil, dosya, not_ in HEDEF:
        hedef_dir = NHIS / str(yil)
        hedef_dir.mkdir(exist_ok=True)
        try:
            r = requests.get(f"{KOK}{yil}/{dosya}", headers=UA, timeout=600)
        except Exception as e:
            print(f"  ✗ {yil}/{dosya:16s} {type(e).__name__}")
            satir.append({"yil": yil, "dosya": dosya, "durum": "AG_HATASI", "not": not_})
            continue
        if r.status_code != 200 or len(r.content) < 500:
            print(f"  ✗ {yil}/{dosya:16s} HTTP {r.status_code}")
            satir.append({"yil": yil, "dosya": dosya, "durum": f"HTTP {r.status_code}", "not": not_})
            continue

        (hedef_dir / dosya).write_bytes(r.content)
        # ⚠ imza kontrolü YOK — SFX exe'ler MZ ile başlıyor
        icerik, cikarilan = "", 0
        try:
            with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                icerik = "; ".join(f"{i.filename} ({i.file_size:,}b)" for i in z.infolist())
                for i in z.infolist():
                    (hedef_dir / i.filename).write_bytes(z.read(i.filename))
                    cikarilan += 1
        except zipfile.BadZipFile:
            icerik = "(zip değil — düz dosya)"
        print(f"  ✓ {yil}/{dosya:16s} {len(r.content):>10,}b  çıkarılan {cikarilan}  {icerik[:70]}")
        satir.append({"yil": yil, "dosya": dosya, "durum": "OK", "bayt": len(r.content),
                      "icerik": icerik, "not": not_})

    df = pd.DataFrame(satir)
    df.to_csv(nh.CIKTI / "nhis_indirme.csv", index=False, encoding="utf-8")
    toplam = sum(p.stat().st_size for p in NHIS.rglob("*") if p.is_file())
    print(f"\nToplam yerel NHIS: {toplam / 1e9:.2f} GB  ->  {NHIS}")
    print(f"Kayıt: {nh.CIKTI / 'nhis_indirme.csv'}")
    print("\n⚠ Bu dosyalar HAM sabit genişlikli .DAT'tır; sütun düzeni olmadan")
    print("  çözülemez. Ayrıştırma işi VA-01b olarak açıldı.")


if __name__ == "__main__":
    main()
