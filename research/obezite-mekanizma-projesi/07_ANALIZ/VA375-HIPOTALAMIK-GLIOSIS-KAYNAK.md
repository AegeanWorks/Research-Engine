# VA375 — hipotalamik_gliosis kaynakça çeşitlendi (64. tur); matris v311

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; bölgesel CD8 null'u, polifenol onarımı ve açlıkta körelen yanıt ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA374-kanonik-v299.csv dosyasından sıfırdan hesaplandı. 40-kaynak katmanında **hipotalamik_gliosis** (82 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA357'te 37→40 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va375.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **37814324** (2023, Acta Neuropathol Commun) | İnsan otopsi + fare AAV | CD8+ T hücreleri obezlerin **%40'unda** ME/Arc'da arttı, diğer çekirdeklerde yok; caspase-3/PAR yüksek. |
| **36299984** (2022, Front Nutr) | HFD fare, MBH polifenol | Aktive mikroglia ve sitokinler **azaldı**, beslenme ritmi düzeldi. |
| **40553808** (2025, Physiol Behav) | Sıçan, glial endozepin | Dişiler ODN'a duyarlı **AMA** açlıkta yanıt her iki cinste körelndi. |

Sonuç: farklı kaynak **40 → 43**; 19 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `hypothalamic GFAP+astrogliosis+HFD+mice`, `hypothalamic microglia activation+obesity+KO`, `arcuate gliosis+fructose+mice`; K5 no-difference/not-changed/no-activation sorguları.
- **37814324** CD8 infiltrasyonunun bölge özgül ve obezlerin yalnızca %40'unda olduğunu verdi → `MEASUREMENT_ABSENT`.
- **40553808** açlık sonrası ODN anoreksisinin köreldiğini kaydetti → `MEASUREMENT_ABSENT`.
- **41652508** hipokampal gliosis ölçtü, kapsam dışı; 42997298/40603647/40240914/42392258/42805954/42440439 zaten grafikte.

## 4. Kopru ve sınırlar

- **İnsan:** 37814324 ME/Arc'daki CD8 infiltratını insan obezitesiyle ilişkilendirdi → hipotalamus/iltihap/POMC/CVO köprüleri.
- **Mikroglia:** 36299984 polifenolün arcuate mikrogliayı azaltıp beslenme ritmini düzelttiğini verdi → iştah/mikroglia/hipotalamus köprüleri.
- **Endozepin:** 40553808 cinsiyete özgü glial DBI tonunu ve açlıkta yanıt kaybını kaydetti → iştah/hipotalamus köprüsü.
- **Beşli açık:** insan otopsi + fare/sıçan; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (bölgesel CD8 null'u; açlık null'u; polifenol onarımı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz aynı protokolde yok) |
| Ö4 — hayvan hipotalamusu | **Tuttu** (insan yanında fare/sıçan ARC/ME/DVC) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan otopsi kohortu ve fare/sıçan modelleri; §A.4 korundu. Polifenol ve ODN uygulaması deneyseldir, öneri değil; CD8 infiltratı obezlerin yalnızca bir alt kümesinde görüldü ve hipotalamik gliosis ile fruktoz aynı kayıtta ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris v311

| Ölçü | VA374 | VA375 |
|---|---|---|
| Kenar | 2690 | **2709** (+19) |
| Düğüm | 1104 | **1107** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 226077.9 > iştah 146656.7 > hipotalamus 107459.0 > inflamasyon 54201.4 > leptin 52827.2 > CBF 39106.4.

## 8. AIKit iç-işleyiş bulgusu

208 uygulamanın ardından rule 7, hipotalamik_gliosis'u tek bir 'obezitede artan iltihap' anlatısından çıkarıyor: adaptif CD8 infiltratı yalnızca bir alt grupta ve belirli çekirdeklerde görülüyor, polifenol mikrogliayı geri döndürüyor ve açlık glial endozepin anoreksisini köreltiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA375 zinciri

VA44–VA374 → **VA375: hipotalamik_gliosis 40→43 kaynağa çıkarıldı (bölgesel CD8 null'u, polifenol onarımı, açlık null'u; hipotalamus/iltihap/POMC/CVO/iştah/mikroglia köprüleri); 2709 kenar/1107 düğüm; matris v311**. 40-kaynak katmanında yalnızca ürik_asit kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va375_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
