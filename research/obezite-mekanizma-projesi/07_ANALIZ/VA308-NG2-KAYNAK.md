# VA308 — NG2-glia kaynakça çeşitlendi (8. tur); matris v244

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; mikroglia karşı-yönü, siponimod null'u ve perfüzyon–oligodendrogenezi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA307-kanonik-v232.csv dosyasından sıfırdan hesaplandı. 29-kaynak katmanında **NG2_glia** (44 kenar) vardı; hedef NG2_glia seçildi (son doğrudan hedef VA289'da 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va308.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41508773** (2026, Glia) | Fare kuprizone kortikal demiyelinizasyon | Reaktif mikroglia OPC farklılaşmasını geçici baskıladı; mikroglia tüketimi oligodendrosit yoğunluğunu **artırdı**. |
| **42939313** (2026, Brain Sci) | Naif fare, siponimod 19 gün | Periferik T hücre yeniden dağılımı oldu, ilaç CNS'ye girdi **ama** OPC/oligodendrosit/mikroglia ve davranış **değişmedi**. |
| **42836739** (2026, J Pineal Res) | PWMI sıçan, melatonin | Serebral oksijenasyon/kan akımı arttı, OPC çoğalma/farklılaşması AKT/GSK-3β/β-catenin ile arttı, bilişsel/motor bozukluk düzeldi. |

Sonuç: farklı kaynak **29 → 32**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `NG2 glia+inflammation+remyelination`, `OPC+metabolic+not`, `NG2 glia+injury+differentiation`.
- **41508773** mikroglia tüketiminin oligodendrosit yoğunluğunu artırdığını gösterdi → karşı-yön.
- **42939313** CNS'ye giren ilacın glial hücreleri ve davranışı etkilemediğini kaydetti → `MEASUREMENT_ABSENT`.
- 42742406, 41801572, 41957643, 42782771, 41331284 zaten grafikte; çok sayıda derleme birincil olmadığı için elendi.

## 4. Kopru ve sınırlar

- **Mikroglia karşı-yönü:** 41508773 geçici reaktif mikroglianın kortikal OPC farklılaşmasını baskıladığını gösterdi → `mek:mikroglia` köprüsü; zamanlama kritik.
- **Siponimod null'u:** 42939313 güçlü CNS penetrasyona karşın glial sonlanım olmadığını kaydetti → `MEASUREMENT_ABSENT` + mikroglia/hipokampus köprüleri.
- **Perfüzyon–oligodendrogenezi:** 42836739 melatoninin kan akımını artırıp OPC çoğalmasını desteklediğini gösterdi → `mek:CBF`, `mek:hipokampus` köprüleri.
- **Beşli açık:** fare/sıçan MS/PWMI modelleri; insan + hipotalamus + NG2 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (mikroglia tüketimi faydalı; siponimod glial etkisiz) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/hipotalamus yok) |
| Ö4 — MS/tümör/hipokampus | **Kısmen tuttu** (MS/PWMI; tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/sıçan demiyelinizasyon modelleri; §A.4 korundu. Csf1r inhibitörü, siponimod ve melatonin kaynaklarda deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v244

| Ölçü | VA307 | VA308 |
|---|---|---|
| Kenar | 1900 | **1912** (+12) |
| Düğüm | 903 | **906** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 157578.8 > iştah 93653.5 > hipotalamus 73217.8 > leptin 44215.3 > inflamasyon 32765.9 > POMC-AgRP 27632.9.

## 8. AIKit iç-işleyiş bulgusu

141 uygulamanın ardından rule 7, NG2-glia'yı tek bir 'onarıcı öncü hücre' anlatısından çıkarıyor: reaktif mikroglia farklılaşmayı baskılayabiliyor, CNS'ye giren bir ilaç glia'yı hiç etkilemeyebiliyor ve perfüzyon artışı oligodendrogeneziyi destekliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA308 zinciri

VA44–VA307 → **VA308: NG2-glia 29→32 kaynağa çıkarıldı (mikroglia karşı-yönü, siponimod null'u, CBF/oligodendrogenezi; 4 köprü); 1912 kenar/906 düğüm; matris v244**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va308_ng2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
