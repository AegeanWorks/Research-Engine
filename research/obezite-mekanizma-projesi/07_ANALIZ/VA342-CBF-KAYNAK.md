# VA342 — CBF kaynakça çeşitlendi (31. tur); matris v278

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; akım/konduktans ayrımı, cinsiyet null'u ve egzersiz CBF artışı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA341-kanonik-v266.csv dosyasından sıfırdan hesaplandı. 35-kaynak katmanında **CBF** (58 kenar) vardı; hedef CBF seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va342.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42462266** (2026, J Appl Physiol) | 15 genç, 3T pcASL hiperoksi | CBF **anlamlı değişmedi** AMA serebrovasküler konduktans %12 azaldı. |
| **42631391** (2026, J Appl Physiol) | 87 genç, pcASL + 4D flow | Kadınlarda istirahat CBF'i yüksek **AMA** CO2 CVR'de cinsiyet farkı yok. |
| **42295834** (2026, Am J Physiol Regul) | Obez yetişkinler, egzersiz + intranazal insülin | Egzersiz SBP artışını baskıladı, beyin sapı/**hipotalamus CBF'ini artırdı**. |

Sonuç: farklı kaynak **35 → 38**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Altı ayrı sorgu: `cerebral blood flow+obesity+human+perfusion`, `CBF+not+changed+metabolic+mice`, `cerebral perfusion+appetite+hypothalamus`, ASL/HFD aramaları.
- **42462266** CBF değişmezken konduktansın düştüğünü gösterdi → `MEASUREMENT_ABSENT` + karşı-yön.
- **42631391** istirahat farkına karşın CVR'de cinsiyet farkı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42295834** egzersizin hipotalamik CBF'i artırdığını verdi → karşı-yön.
- 42755846, 42554911, 42978998, 41596611, 42642765, 42323164, 42196588 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Akım/konduktans:** 42462266 CBF yerine konduktansın değiştiğini gösterdi → ölçüm sınırı olarak `MEASUREMENT_ABSENT`.
- **Cinsiyet:** 42631391 istirahat ve reaktiviteyi ayırdı → `MEASUREMENT_ABSENT` (CVR null'u).
- **Hipotalamus:** 42295834 egzersiz sonrası hipotalamik perfüzyonu insan pCASL ile ölçtü → `mek:hipotalamus` köprüsü; fruktoz/iştah/leptin yok.
- **Beşli açık:** insan pcASL kohortları; fruktoz + iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (CBF null'u; CVR cinsiyet null'u; egzersiz CBF artışı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/iştah/leptin bir arada yok) |
| Ö4 — kortikal/perfüzyon | **Tuttu** (insan pcASL, 4D flow, hipotalamus) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan pcASL/4D-flow kohortları; §A.4 korundu. Hiperoksi, egzersiz ve intranazal insülin deneysel uygulamalardır, öneri değil; korelasyonel CBF–SBP ilişkisi nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v278

| Ölçü | VA341 | VA342 |
|---|---|---|
| Kenar | 2285 | **2294** (+9) |
| Düğüm | 1005 | **1008** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 190499.7 > iştah 117429.7 > hipotalamus 90603.1 > leptin 49236.3 > inflamasyon 42905.5 > CBF 32855.2.

## 8. AIKit iç-işleyiş bulgusu

175 uygulamanın ardından rule 7, CBF'yi tek bir 'obezitede azalan beyin kan akımı' anlatısından çıkarıyor: hiperoksi akımı değil konduktansı değiştiriyor, cinsiyet farkı istirahatte var reaktivitede yok ve egzersiz hipotalamik perfüzyonu artırıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA342 zinciri

VA44–VA341 → **VA342: CBF 35→38 kaynağa çıkarıldı (akım/konduktans ayrımı, CVR cinsiyet null'u, egzersiz hipotalamik CBF; hipotalamus köprüsü); 2294 kenar/1008 düğüm; matris v278**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va342_cbf_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
