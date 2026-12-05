# VA73 — Kanonik kenar listesi: şüphe çözüldü

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz.

## 1. Sorun ve çözüm

VA72 raporu şunu not etmişti: POMC-AgRP'nin leptini geçmesi **CSV rekonstrüksiyon artefaktı olabilir** — çünkü o tur kenarlar kısmi özet CSV'lerinden yeniden kurulmuştu.

Bu tur **kanonik kenar listesi** jeneratör **sabitlerinden** doğrudan üretildi:

| Kaynak | Kenar |
|---|---|
| `VA59-parsal-kenarlar.csv` (VA59 jeneratorunun kenar çıktısı — özet değil) | 22 |
| VA61 özel kenarı (`PMID:42323164 → iddia:2263`) | 1 |
| VA69 üçlü kanıtı (`iddia:2091 → iddia:2263`) | 1 |
| `va71.PRIOR` (C2–C51) | 50 |
| `va71.TAG` (C52–C83) | 32 |
| `va72.GAPS` (7 tekil boşluk ucu) | 7 |
| **TOPLAM** | **113** |

## 2. Sonuç — artefakt DEĞİL

Kanonik liste: **113 kenar, 119 düğüm** — VA72'nin **birebir aynısı**. Yani:

✅ **POMC-AgRP (1931) > leptin (1760.5) sıralaması gerçek yapısal bir değişimdir**, CSV kaynaklı bir hata değil. VA72'deki şüphe bu turda giderildi.

Betweenness ilk 8:

| Sıra | Düğüm | Betweenness |
|---|---|---|
| 1 | mek:POMC-AgRP | 1931.0 |
| 2 | mek:leptin | 1760.5 |
| 3 | iddia:2263 | 1704.5 |
| 4 | iddia:152 | 1493.5 |
| 5 | mek:fruktoz | 1423.5 |
| 6 | mek:hipotalamus | 853.0 |
| 7 | iddia:2632 | 595.0 |
| 8 | iddia:2250 | 508.0 |

**Yorum:** iştah nöropeptit düğümü (POMC-AgRP), VA69'da bulunan üçlü kanıttan sonra grafikte en merkezi hale geldi. Leptin ikinci, üçlü kaydı (artık "boşluk" değil) üçüncü. İlk 8'de iki boşluk ucu (2632, 2250) de yer alıyor — eksiklik kayıtları yapısal olarak görünür.

## 3. Matris v10

`VA73-matris-v10.csv` — v8 ile aynı içerik (üçlü hücresi DOLU, PMID 25941364), kanonik kenar kümesiyle yeniden üretildi.

## 4. Dürüst kısıt

- VA59 taban kenarları hâlâ bir CSV'den geliyor — ama bu CSV bir **özet değil**, VA59 jeneratorunun doğrudan kenar çıktısı; üretilebilir.
- 113 kenar, 6 jenerator grubundan geliyor; hepsi deterministik.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA73 zinciri

VA44–VA72 → **VA73: kanonik kenar listesi jenerator sabitlerinden üretildi; 113 kenar/119 düğüm birebir doğrulandı; POMC-AgRP > leptin sıralaması artefakt değil GERÇEK olarak teyit edildi; matris v10**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va73_kanonik_kenar.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
