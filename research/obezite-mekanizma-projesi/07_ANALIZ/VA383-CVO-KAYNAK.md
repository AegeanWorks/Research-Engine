# VA383 — CVO kaynakça çeşitlendi (72. tur); matris v319

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; AP nöron null'u, GIPR çift-yönü ve CVO erişim sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA382-kanonik-v307.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında **CVO** (74 kenar) vardı; hedef CVO seçildi (alfabetik ilk; son doğrudan hedef VA353'te 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va383.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42260119** (2026, Nat Metab) | DVC atlas, kagrilintid | AP Calcr nöron aktivasyonu yeme/kiloyu **etkilemedi**; DVC Prlh KD sadece kagrilintidi bozdu. |
| **41679433** (2026, Mol Metab) | GIPR ± PYY, sıçan | Agonism halsizliği azalttı, antagonism hipofajiyi **artırdı**; AP c-Fos azaldı. |
| **40681104** (2025, Mol Metab) | Tirzepatide, fare | Giriş CVO'larla **sınırlı**; DVC ve Nts CeA gerekli. |

Sonuç: farklı kaynak **42 → 45**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `CVO+area postrema+food intake+obesity+mice`, `SFO+metabolic+drinking+KO`, `median eminence+leptin+food intake`; K5 no-effect/no-difference/not-required sorguları.
- **42260119** AP nöron aktivasyonunun uzun süreli yeme/kilo üzerinde etkisiz olduğunu verdi → `MEASUREMENT_ABSENT`.
- **41679433** GIPR'ın iki yönde de faydalı olabileceğini gösterdi → karşı-yön.
- **40681104** tirzepatide girişinin CVO'larla sınırlı olduğunu kaydetti → kapsam sınırı.
- 41638399, 42568179, 42472974, 42498824, 41443331, 41920739 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **AP:** 42260119 transkripsiyonel değişimi davranışsal etkiden ayırdı → iştah köprüsü + null.
- **GIPR:** 41679433 PYY'nin halsizlik ve iştah etkilerini area postrema'da modüle etti → iştah köprüsü.
- **Erişim:** 40681104 CVO aracılı ilaç girişini ve DVC/CeA bağımlılığını verdi → iştah köprüsü.
- **Beşli açık:** insan+hipotalamus+CVO+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (AP null'u; GIPR çift-yönü; ilaç erişim sınırı) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — hayvan CVO/beyinsapı | **Tuttu** (fare/sıçan/makak) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare/sıçan/makak DVC-AP modelleri; §A.4 korundu. Kagrilintid, tirzepatid ve GIPR manipülasyonları deneysel uygulamalardır, öneri değil; transkripsiyonel değişim davranışsal etki kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v319

| Ölçü | VA382 | VA383 |
|---|---|---|
| Kenar | 2790 | **2803** (+13) |
| Düğüm | 1128 | **1131** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 232505.9 > iştah 153981.5 > hipotalamus 109188.0 > inflamasyon 57094.6 > leptin 54091.0 > CBF 42149.6.

## 8. AIKit iç-işleyiş bulgusu

216 uygulamanın ardından rule 7, CVO'yu tek bir 'kan-beyin bariyeri dışındaki giriş kapısı' anlatısından çıkarıyor: AP nöronlarının transkripsiyonu değişiyor ama davranışı sürmüyor, GIPR hem agonist hem antagonist yolla PYY etkilerini iyileştiriyor ve tirzepatide girişi CVO'larla sınırlı kalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA383 zinciri

VA44–VA382 → **VA383: CVO 42→45 kaynağa çıkarıldı (AP null'u, GIPR çift-yönü, CVO erişim sınırı; iştah köprüleri); 2803 kenar/1131 düğüm; matris v319**. 42-kaynak katmanında 7 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va383_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
