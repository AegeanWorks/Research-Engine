# VA201 — Astrosit kaynakça çeşitlendi; matris v137

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; astrosit yalnızca destek hücresi değil, metabolik düğüm.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:astrosit` 13 kaynaklı en düşük düğümdü. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak — hepsi hipotalamik astrosit mekanizması:

| PMID | Tür | Bulgular |
|---|---|---|
| **38453901** | Fare | Hipotalamik astrosit **NAMPT–NAD⁺–CD38** kurtarma yolu, yağ yükünde iltihap yayıyor ve insulin/leptin/GLP-1 **Ca²⁺ yanıtlarını bozuyor** |
| **36477150** | Fare | MBH astrositleri beyaz yağ dokusu **sempatik çıkışı ve lipolizi** yönetiyor; POMC nöronlarını uyarıyor |
| **33513436** | Fare | Astrosit **Patched (Shh)** eksikliği glukoz metabolizmasını artırıyor (HFD ile karakterize) |

Sonuç: farklı kaynak sayısı **13 → 16**; 3 kenar eklendi.

## 2. Astrosit: destek hücresinden metabolik düğüme

Bu üç kayıt, astrositi "nöronları destekleyen hücre" olmaktan çıkarıp aktif bir metabolik regülatör olarak konumlandırıyor:

- **İltihap aracısı** (NAMPT–NAD⁺–CD38, 38453901)
- **Periferik kontrolör** (sempatik lipoliz, 36477150)
- **Glukoz sensörü** (Shh/Patched, 33513436)

Bu, grafiğin `mek:hipotalamus`, `mek:POMC-AgRP`, `mek:leptin` düğümleriyle kurduğu ağı güçlendiriyor. 36477150 doğrudan POMC bağlantısı taşıyor.

## 3. Dürüst kısıt

- Üç kaynak da fare; bu turda insan astrosit verisi yok.
- 38453901 müdahale içeriyor; §A.4 uyarınca mekanizma kanıtı.
- 33513436 genetik model; fruktoz değil genel HFD.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v137

| Ölçü | VA200 | VA201 |
|---|---|---|
| Kenar | 1090 | **1093** (+3) |
| Düğüm | 582 | **585** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 80701.2 > iştah 36152.9 > hipotalamus 30840.9 > leptin 23458.2 > POMC-AgRP 16627.6 > inflamasyon 13790.8.

## 5. AIKit iç-işleyiş bulgusu

34 uygulamanın ardından, kaynak yoğunluğu kuralının bir başka işlevi daha ortaya çıktı: bir düğümün **kavramsal rolünü** değiştirmek. Astrosit için eklenen kayıtlar "daha fazla astrosit kanıtı" değil, "astrosit nedir?" sorusunun yeniden yanıtlanması. Graf, düğümün anlamını kenar tipleriyle (iltihap, sempatik kontrol, glukoz algılama) taşıyor; sabit bir etiketle değil.

## 6. VA44 → VA201 zinciri

VA44–VA200 → **VA201: astrosit 13→16 kaynağa çıkarıldı (NAMPT-NAD⁺-CD38 iltihabı, yağ dokusu sempatik kontrolü, Shh glukoz algılama); 1093 kenar/585 düğüm; matris v137**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va201_astrosit2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
