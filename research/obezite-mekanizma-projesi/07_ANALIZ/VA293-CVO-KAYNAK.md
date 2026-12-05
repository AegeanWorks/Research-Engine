# VA293 — CVO kaynakça çeşitlendi (4. tur); matris v229

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; bariyer null'u, bölgesel zıtlık ve makrofaj iNOS koruması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA292-kanonik-v217.csv dosyasından sıfırdan hesaplandı. 23-26 katmanları temizlendi; 27-kaynak katmanında **CVO** (38 kenar) vardı; hedef CVO seçildi (son doğrudan hedef VA271). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va293.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **29284375** (2019, Nutr Neurosci) | Sıçan 1 hafta fcHFHS | Median eminence BBB geçirgenliği, ZO-1/claudin-5/okludin ve GLUT-1 **değişmedi**; açlıkta da fark yok. |
| **42498824** (2026, Nat Metab) | Fare AP vs hipotalamus Gipr KO | AP KO iştah baskısını azalttı; hipotalamik KO liraglutid sinerjisini **ortadan kaldırdı** → bölgeye göre zıt rol. |
| **30355499** (2018, Cell Rep) | Fare HFD, makrofaj iNOS | HFD ARC makrofajlarını genişletti; iNOS inhibisyonu iltihap, astrogliosis, BBB geçirgenliği ve lipit birikimini **durdurdu**; glukozu düzeltti, adipoziteyi etkilemedi. |

Sonuç: farklı kaynak **27 → 30**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `circumventricular organ+metabolic 2024-2026`, `area postrema+GLP-1/amylin+food intake`, `median eminence+HFD+permeability`, `CVO+leptin/insulin+sensing`.
- **29284375** kısa süreli diyetin BBB bariyerini bozmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **42498824** aynı reseptörün AP ve hipotalamusta **zıt işlevler** üstlendiğini gösterdi → karşı-yön/kompartman kaydı.
- 39112471, 39456189, 39822067 zaten grafikte; amilin/GIPR derlemeleri birincil olmadığı için elendi.
- 42260119 (kagrilintid DVC atlası, Calcr/Prlh) taramada görüldü ancak 3-kaynak sınırı nedeniyle eklenmedi; 'AP Calcr/Ramp3 aktivasyonu etkisiz' null'u kayıt olarak tutuldu.

## 4. Kopru ve sınırlar

- **Bariyer null'u:** 29284375 median eminence'de geçirgenlik ve sıkı bağlantı proteinlerinin değişmediğini gösterdi → 'HFD her zaman BBB'yi bozar' anlatısına karşı kayıt; `mek:hipotalamus`, `mek:BBB` köprüleri.
- **Bölgesel zıtlık:** 42498824 GIPR'nin AP'de iştah, hipotalamusta sinerji aracısı olduğunu gösterdi → `mek:hipotalamus`, `mek:istah_davranis` köprüleri.
- **Makrofaj iNOS:** 30355499 CVO median eminence makrofajlarının obezitede iltihap ve bariyer kaçağını sürdürdüğünü, iNOS baskısının bunu geri çevirdiğini gösterdi → `mek:inflamasyon`, `mek:BBB`, `mek:hipotalamus` köprüleri.
- **Beşli açık:** sıçan/fare CVO çalışmaları, fruktoz doğrudan verilmedi; insan + hipotalamus + CVO + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (BBB null'u, bölgesel zıtlık, iNOS koruması) |
| Ö3 — beşli açık | **Tuttu** (fruktoz ölçülmedi) |
| Ö4 — AP/NTS/median eminens | **Tuttu** (üçü de CVO kompartmanı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 3'ü zaten grafikte, 1'i 3-kaynak sınırı nedeniyle eklenmedi |

## 6. Dürüst kısıt

Sıçan/fare modelleri; §A.4 korundu. Kısa süreli diyet null'u uzun süreli maruziyeti dışlamaz. Liraglutid/kagrilintid deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v229

| Ölçü | VA292 | VA293 |
|---|---|---|
| Kenar | 1729 | **1742** (+13) |
| Düğüm | 858 | **861** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 146924.3 > iştah 82080.1 > hipotalamus 67046.2 > leptin 42296.5 > inflamasyon 29273.1 > POMC-AgRP 26574.0.

## 8. AIKit iç-işleyiş bulgusu

126 uygulamanın ardından rule 7, CVO'yu tek bir 'kan-beyin bariyeri deliği' anlatısından çıkarıyor: kısa diyet bariyeri bozmuyor, aynı reseptör AP ve hipotalamusta zıt işlev görüyor ve makrofaj iNOS bariyer kaçağını düzenliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA293 zinciri

VA44–VA292 → **VA293: CVO 27→30 kaynağa çıkarıldı (bariyer null'u, AP/hipotalamus GIPR zıtlığı, makrofaj iNOS koruması; hipotalamus/BBB/iltihap/iştah köprüleri); 1742 kenar/861 düğüm; matris v229**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va293_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
