# VA303 — Hipotalamik gliosis kaynakça çeşitlendi (5. tur); matris v239

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; sistemik metabolizma null'u, prenatal programlama ve bifazik astrosit yanıtı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA302-kanonik-v227.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **hipotalamik_gliosis** (49 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA286'da 25→28 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va303.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42932041** (2026, Mol Biol Rep) | HCHF sıçan, melatonin | Hipokampus/hipotalamusta GFAP+ astrosit, sitokin ve lipit peroksidasyonu azaldı, bellek düzeldi **ama** glukoz toleransı/lipid profili değişmedi. |
| **41594774** (2025, Brain Sci) | Gestasyonel HFD, fetal LHA | HFD fetal lateral hipotalamusta hücre çoğalması, oreksin nöron yoğunluğu ve **erken astrosit reaktivitesini** artırdı. |
| **43026981** (2026, Biology) | 5xFAD fare, aromataz | Hipotalamik aromataz **en erken** azaldı; astrositik aromataz bifazik (önce artıp sonra azaldı); nöronal insülin direnciyle negatif korelasyon. |

Sonuç: farklı kaynak **28 → 31**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `hypothalamic gliosis+obesity`, `hypothalamic astrogliosis+HFD`, `GFAP+hypothalamus+reactive astrocytes+metabolic`, `hypothalamic gliosis+not/reversible`.
- **42932041** gliosis/bellek düzelmesine karşın sistemik metabolizmanın düzelmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **41594774** prenatal programlamayı gösterdi; **43026981** astrosit yanıtının bifazik olduğunu kaydetti → karşı-yön/incelik.
- 42425174, 42985128, 42942979, 42722379, 40541637, 41065953 zaten grafikte; derlemeler elendi; C3aR–mikroglia baskı öncesi kaydı PMID'siz olduğu için elendi.

## 4. Kopru ve sınırlar

- **Merkezi/systemik ayrışma:** 42932041 hipotalamik gliosisi azaltıp belleği düzeltti ama glukoz/lipid düzelmedi → ayrışma `MEASUREMENT_ABSENT`; `mek:astrosit`, `mek:inflamasyon`, `mek:hipotalamus` köprüleri.
- **Prenatal köken:** 41594774 astrosit ve oreksin nöronlarının doğum öncesi birlikte programlandığını gösterdi → `mek:istah_davranis` köprüsü.
- **Bifazik astrosit:** 43026981 astrositik aromatazın önce artıp sonra azaldığını, hipotalamusun en erken etkilenen bölge olduğunu kaydetti → `mek:hipotalamus` köprüsü.
- **Beşli açık:** sıçan/fare, fruktoz verilmedi; insan + hipotalamus + gliosis + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (sistemik metabolizma null'u; bifazik yanıt) |
| Ö3 — beşli açık | **Tuttu** (fruktoz verilmedi) |
| Ö4 — fare/ARC-median eminens | **Kısmen tuttu** (hipotalamus/LHA ölçüldü; median eminens bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler/baskı öncesi elendi |

## 6. Dürüst kısıt

Sıçan/fare modelleri; §A.4 korundu. Melatonin kaynakta deneysel uygulamadır, öneri değil. 43026981'de tek yaşlı WT kontrol kullanılması yaşa bağlı gerilemeyi tamamen dışlamaz; rapor bunu açıkça belirtir. Ledger'a yazılmadı.

## 7. Graf ve matris v239

| Ölçü | VA302 | VA303 |
|---|---|---|
| Kenar | 1839 | **1853** (+14) |
| Düğüm | 888 | **891** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 154507.6 > iştah 91586.2 > hipotalamus 73126.3 > leptin 43000.9 > inflamasyon 30185.8 > POMC-AgRP 27326.6.

## 8. AIKit iç-işleyiş bulgusu

136 uygulamanın ardından rule 7, hipotalamik gliosisi tek bir 'obezitede zararlı iltihap' anlatısından çıkarıyor: gliosis düzelirken sistemik metabolizma düzelmeyebiliyor, astrosit/oreksin programı doğum öncesinde kuruluyor ve astrosit yanıtı hastalık evresine göre yön değiştiriyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA303 zinciri

VA44–VA302 → **VA303: hipotalamik_gliosis 28→31 kaynağa çıkarıldı (sistemik null, prenatal programlama, bifazik aromataz/astrosit yanıtı; astrosit/iltihap/hipotalamus/iştah köprüleri); 1853 kenar/891 düğüm; matris v239**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va303_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
