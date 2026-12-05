# VA421 — BBB kaynakça çeşitlendi (110. tur); matris v357

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-8 alt-ajan raporu yeniden doğrulandı; leptin taşıma null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA420-kanonik-v345.csv'den sıfırdan hesaplandı. 49-kaynak katmanında **BBB** vardı (son doğrudan VA395, 46→49). K13: scratch/k13-va421.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28990588 (2018, Int J Obes)** | Trigliserit izleyici + insan/sıçan | BBB geçişi merkezi leptin/insülin direnci yarattı. |
| **29748097 (2018, Mol Metab)** | HFD fare, hipotalamik perfüzyon | Leptin taşınması **değişmedi** (null). |
| **34803583 (2021, Front Neurosci)** | Kısa HFD fare, hipokampus | TNF-α BBB geçirgenliğini artırdı, inhibitör düzeltti. |

Sonuç: farklı kaynak **49 → 52**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd815e30effeoWMy5XubW9R4pO) EPMC core taraması; üç PMID yeniden doğrulandı. Grafikteki/derleme/in-vitro/yanlış bariyer adaylar elendi.

## 4. Kopru ve sınırlar
**leptin**, **hipotalamus**, **astrosit** ve **iltihap** köprüleri; CVO yalnızca spekülatif olduğu için kenar kurulmadı.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (leptin taşıma null'u), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan/fare).

## 6. Dürüst kısıt
Gemfibrozil/TNF-α inhibitörü deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA420 | VA421 |
|---|---|---|
| Kenar | 3290 | **3303** (+13) |
| Düğüm | 1242 | **1245** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
254 uygulamanın ardından rule 7, BBB'yi 'leptin girişinin bozulduğu bariyer' anlatısından çıkarıyor: dirençli farelerde taşıma normal, trigliseritler ise bariyeri geçip merkezi direnç yaratıyor ve kısa diyet hipokampal geçirgenliği iltihapla artırıyor.

## 9. VA44 → VA421 zinciri
VA44–VA420 → **VA421: BBB 49→52 kaynağa çıkarıldı; 49-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va421_bbb_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
