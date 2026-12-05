# VA281 — BBB kaynakça çeşitlendi (4. tur); matris v217

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; geçirgenlik/null'u, hipotalamik taşıyıcı ve koruyucu OEA ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA280-kanonik-v205.csv dosyasından sıfırdan hesaplandı. 23/24 katmanları temizlendi; 25-kaynak katmanında **BBB** (32 kenar) vardı; hedef BBB seçildi (son doğrudan hedef VA267). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va281.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42322577** (2026, Cell Mol Biol) | Sıçan 12 ay HSD/HFD | İki diyet de merkezi obezite, BBB geçirgenliği ve bellek bozukluğu yarattı **ama** ZO-1/Occludin değişmedi; Aβ yalnızca HFD'de arttı. |
| **40790693** (2025, Food Res Int) | Sıçan HF obezite | Hipotalamik MFSD2a ω-3 taşıyıcısı **arttı** (ARK/PVN); i.c.v TNFα/palmitat değiştirmedi; ω-3 yağı santral biyoerileşabilirliği etkilemedi. |
| **42248472** (2026, Biochem Pharmacol) | İn-vitro BBB ko-kültür | LPS+palmitat geçirgenliği artırdı; OEA claudin-5'ı stabilize edip geçirgenliği **önledi**; PPAR-α antagonisti etkiyi blokladı; astrosit MMP2 salımı azaldı. |

Sonuç: farklı kaynak **25 → 28**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `BBB+obesity+leptin transport`, `BBB+HFD+permeability`, `BBB+fructose+inflammation`, `BBB+tanycyte/median eminence`.
- **42322577** geçirgenlik artarken sıkı bağlantı proteinlerinin değişmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **40790693** TNFα/palmitatın taşıyıcıyı etkilemediğini kaydetti → `MEASUREMENT_ABSENT`.
- **42248472** koruyucu OEA etkisi verdi; zaten grafikteki **40418654** (BBB/hormon taşıması değişmedi) aynı yönde. 40186867, 40904345 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Geçirgenlik≠sıkı bağlantı:** 42322577 Evans blue ile geçirgenlik artışı olmasına karşın ZO-1/Occludin aynı kaldı → ölçüm düzeyi ayrı kenar tipi; `mek:hipokampus` köprüsü (Aβ/bellek).
- **Hipotalamus köprüsü:** 40790693 MFSD2a'yı doğrudan hipotalamik çekirdeklerde ölçtü → `mek:hipotalamus` köprüsü; mekanizma i.c.v. manipülasyonla çözülmedi.
- **Koruyucu yön:** 42248472 OEA'nın claudin-5/PPAR-α üzerinden bariyeri koruduğunu gösterdi → astrosit/mikroglia ko-kültür köprüleri; OEA deneysel uygulamadır, öneri değil.
- **Beşli açık:** hayvan/in-vitro; fruktoz doğrudan ölçülmedi. İnsan + hipotalamus + BBB + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (TJ proteinleri değişmedi; TNFα/palmitat etkilemedi; OEA koruyucu) |
| Ö3 — beşli açık | **Tuttu** (fruktoz ölçülmedi) |
| Ö4 — hayvan/median eminens/hipotalamus | **Kısmen tuttu** (hipotalamus ölçüldü; in-vitro BBB ağırlıklı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 3'ü zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Hayvan ve in-vitro modeller; §A.4 korundu. OEA, ω-3 yağı ve i.c.v. manipülasyonlar kaynaklarda deneysel koşullardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v217

| Ölçü | VA280 | VA281 |
|---|---|---|
| Kenar | 1602 | **1614** (+12) |
| Düğüm | 822 | **825** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 142061.6 > iştah 74388.2 > hipotalamus 60115.5 > leptin 39332.2 > POMC-AgRP 25629.9 > inflamasyon 24643.5.

## 8. AIKit iç-işleyiş bulgusu

114 uygulamanın ardından rule 7, BBB için üç katmanı ayırıyor: geçirgenlik artışının sıkı bağlantı değişimi olmadan gerçekleşmesi, hipotalamik ω-3 taşıyıcının obezitede artması ve OEA'nın reseptör aracılı koruyucu etkisi. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA281 zinciri

VA44–VA280 → **VA281: BBB 25→28 kaynağa çıkarıldı (TJ null'u, hipotalamik MFSD2a, OEA→claudin-5/PPAR-α koruyucu yön; hipokampus/hipotalamus/astrosit/mikroglia köprüleri); 1614 kenar/825 düğüm; matris v217**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va281_bbb_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
