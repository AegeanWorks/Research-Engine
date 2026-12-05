# VA354 — ChREBP kaynakça çeşitlendi (43. tur); matris v290

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; LYPLAL1 karşı-yönü, GYS2/ChREBP ve çoklu DNL baskısı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA353-kanonik-v278.csv dosyasından sıfırdan hesaplandı. 37-kaynak katmanında **ChREBP** (69 kenar) vardı; hedef ChREBP seçildi (alfabetik ilk; son doğrudan hedef VA336'da 34→37 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va354.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41786251** (2026, J Lipid Res) | UKBB exom + hepatoma KO | LYPLAL1 LOF MASLD'yi azalttı **AMA** MLXIPL/PPARα arttı, yağ alımı azaldı. |
| **41407267** (2026, J Lipid Res) | Fare GYS2 KO + AAV kurtarma | Yağ birikimi ChREBP/AKT-mTOR1/SREBP1 ile arttı; ChREBP baskısı yağı azalttı. |
| **42460009** (2026, Front Pharmacol) | HepG2 + sıçan MASLD | JNK türevleri PKL/FASN/ACACA/SCD1/SREBP1/**ChREBP**'i baskılayıp steatozu azalttı. |

Sonuç: farklı kaynak **37 → 40**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `ChREBP+KO+fructose+liver+mice`, `ChREBP+not+DNL+obesity`, `MLXIPL+human+variants+metabolic`; KO/beta hücre/adipoz aramaları.
- **41786251** koruma ile birlikte MLXIPL'in arttığını verdi → karşı-yön.
- **41407267** ChREBP/SREBP1 baskısının yağı azalttığını kaydetti → karşı-yön.
- **42460009** çoklu lipojenik faktörün birlikte baskılandığını gösterdi → `PARTIAL_MEASUREMENT`.
- 42356398, 41973151, 41408829, 43024666, 42064763, 42626966, 41975073 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **LYPLAL1:** 41786251 nadir varyantların koruyuculuğunu MLXIPL artışıyla birlikte verdi → `PARTIAL_MEASUREMENT` + DNL köprüsü.
- **GYS2:** 41407267 glikojen metabolizmasını ChREBP aracılı lipogeneze bağladı → DNL köprüsü.
- **JNK:** 42460009 çok hedefli baskının DNL programını zayıflattığını gösterdi → DNL köprüsü.
- **Beşli açık:** insan genetiği/hücre ve fare/sıçan karaciğer; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (koruma+MLXIPL artışı; ChREBP baskısı yağı azalttı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — karaciğer/adipoz/böbrek | **Kısmen tuttu** (karaciğer odaklı; adipoz/böbrek bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan genetiği/hücre ve fare/sıçan modelleri; §A.4 korundu. CRISPR KO, AAV ve JNK inhibitörleri deneysel uygulamalardır, öneri değil; çoklu hedefli bileşiklerde tek hedef atfedilemez. Ledger'a yazılmadı.

## 7. Graf ve matris v290

| Ölçü | VA353 | VA354 |
|---|---|---|
| Kenar | 2436 | **2447** (+11) |
| Düğüm | 1041 | **1044** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 200384.2 > iştah 128341.3 > hipotalamus 98400.7 > leptin 50641.0 > inflamasyon 47122.4 > CBF 34291.2.

## 8. AIKit iç-işleyiş bulgusu

187 uygulamanın ardından rule 7, ChREBP'i tek bir 'fruktoz-lipogenez transkripsiyon faktörü' anlatısından çıkarıyor: koruyucu bir varyant MLXIPL'i artırıyor, glikojen eksikliği ChREBP üzerinden yağ biriktiriyor ve ilaç benzeri baskı birden fazla lipojenik faktörü düşürüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA354 zinciri

VA44–VA353 → **VA354: ChREBP 37→40 kaynağa çıkarıldı (LYPLAL1 karşı-yönü, GYS2/ChREBP, çoklu DNL baskısı; DNL köprüleri); 2447 kenar/1044 düğüm; matris v290**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va354_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
