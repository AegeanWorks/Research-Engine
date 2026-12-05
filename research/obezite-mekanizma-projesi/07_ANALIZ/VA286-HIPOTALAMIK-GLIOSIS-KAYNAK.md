# VA286 — Hipotalamik gliosis kaynakça çeşitlendi (5. tur); matris v222

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; geri çevrilebilirlik ve koruyucu glial modülasyon ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA285-kanonik-v210.csv dosyasından sıfırdan hesaplandı. 25-kaynak katmanının **son düğümü hipotalamik_gliosis** (43 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA255). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va286.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42425174** (2026, Behav Brain Res) | Fare HFD ± Alisol A | Kilo/glukozu iyileştirdi, hipotalamik **mikroglial/astrositik aktivasyonu** ve sitokinleri azalttı; MRS/rs-fMRI/ultrayapı ile desteklendi. |
| **38336379** (2024, JPET) | Fare DIO, NLRP3 inhibitörleri | NT-0249/NT-0796 obeziteyi **geri çevirdi**, hipotalamik GFAP'ı **blokladı**; beyin maruziyeti etki için gerekli. |
| **39590331** (2024, Curr Issues Mol Biol) | Fare HFD + empagliflozin | Hipotalamik astrosit belirteçlerini ve proinflamatuvar mRNA'yı **NF-κB** yoluyla düzenledi. |

Sonuç: farklı kaynak **25 → 28**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `hypothalamic gliosis+obesity 2024-2026`, `hypothalamic inflammation+astrocyte+HFD`, `GFAP+hypothalamus+reactive astrocytes+fructose`, `hypothalamic gliosis+not/reversible`.
- Üç kayıt da **koruyucu/geri çevrilebilir** yön verdi: gliosis tek yönlü zararlı değil, farmakolojik olarak baskılanabiliyor.
- 40741982, 41242536, 40240914 zaten grafikte; 'C3aR+lipid-associated microglia' baskı ÖNCESİ (PMID yok) nedeniyle elendi.
- `GFAP+hypothalamus+fructose` sorgusu **0 hit**; merkezi fruktoz boşluğu korundu.

## 4. Kopru ve sınırlar

- **Geri çevrilebilirlik:** 38336379 NLRP3 inhibitörlerinin yerleşik obeziteyi geri çevirip hipotalamik GFAP'ı blokladığını gösterdi → 'gliosis kalıcıdır' anlatısı kırıldı; `mek:inflamasyon` köprüsü.
- **Hücresel katmanlar:** 42425174 mikroglia ve astrosit aktivasyonunu ayrı ayrı ölçtü → `mek:astrosit`, `mek:mikroglia`, `mek:inflamasyon` köprüleri.
- **NF-κB:** 39590331 astrosit reaktivitesini NF-κB yoluyla düzenledi → `mek:astrosit` ve `mek:inflamasyon` köprüleri.
- **Beşli açık:** üçü de fare HFD, fruktoz verilmedi; insan + hipotalamus + gliosis + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (üçü de koruyucu/geri çevrilebilir yön) |
| Ö3 — beşli açık | **Tuttu** (fruktoz sorgusu 0 hit) |
| Ö4 — fare/ARC kompartmanı | **Tuttu** (hipotalamus doğrudan ölçüldü) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 7 adayın 7'si EPMC'de doğrulandı; 3'ü zaten grafikte, 1'i baskı öncesi nedeniyle elendi |

## 6. Dürüst kısıt

Fare HFD modelleri; §A.4 korundu. Alisol A, NT-0249/NT-0796 ve empagliflozin kaynaklarda deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v222

| Ölçü | VA285 | VA286 |
|---|---|---|
| Kenar | 1655 | **1667** (+12) |
| Düğüm | 837 | **840** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 145515.5 > iştah 76397.0 > hipotalamus 62145.0 > leptin 39791.1 > inflamasyon 27018.9 > POMC-AgRP 25949.7.

## 8. AIKit iç-işleyiş bulgusu

119 uygulamanın ardından rule 7, hipotalamik gliosisi tek bir 'kalıcı nöroinflamasyon' anlatısından çıkarıyor: NLRP3 baskısı GFAP'ı geri çeviriyor, Alisol A mikroglia ve astrositi ayrı ayrı düzenliyor ve empagliflozin NF-κB üzerinden astrosit aktivasyonunu baskılıyor. Bu turdan sonra 25-kaynak katmanı da bitti.

## 9. VA44 → VA286 zinciri

VA44–VA285 → **VA286: hipotalamik_gliosis 25→28 kaynağa çıkarıldı (NLRP3 ile geri çevrilen GFAP, Alisol A ile mikroglia/astrosit baskısı, empagliflozin→NF-κB; astrosit/mikroglia/iltihap köprüleri); 1667 kenar/840 düğüm; matris v222; 25-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va286_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
