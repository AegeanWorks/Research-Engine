# VA270 — CVO kaynakça çeşitlendi (6. tur); matris v206

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; lezyon null'u, insan otoantikor kanıtı ve endotel nöroiltihap ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA269-kanonik-v194.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **CVO** (31 kenar) vardı; hedef CVO seçildi (son doğrudan hedef VA262). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va270.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **20106992** (2010, Am J Physiol Regul) | Sıçan AP/SFO lezyonları | Lezyonlar Ex-4'ün hipotalamik/limbik c-fos aktivasyonunu değiştirdi **ama** anorektik etkisini engellemedi. |
| **27338632** (2017, Brain Pathol) | İnsan 3 hasta | SFO (bir olguda OVLT) otoantikorları, MRI'da hipotalamik lezyon olmadan adipsik hipernatremiye yol açtı; hasta Ig'si farelerde aynı fenotipi üretti. |
| **39647283** (2025, Int Immunopharmacol) | Fare, AnGII hipertansif kalp yetmezliği | SFO endotel SGLT2'si arttı, cGAS ubikuitinasyonunu önleyip nöroiltihabı ve sempatoeksitasyonu artırdı; knockdown/empagliflozin geri çevirdi. |

Sonuç: farklı kaynak **23 → 26**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `AP lesions+hypophagic`, `autoantibodies+SFO+adipsic`, `SGLT2+SFO+neuroinflammation`, `CVO+fructose`.
- `AP lesions+hypophagic` havuzunda **20106992** çıktı: CVO lezyonu anoreksiyi engellemedi → `MEASUREMENT_ABSENT`.
- `CVO+fructose` **0 hit**: merkezi iddiadaki CVO+fruktoz boşluğunun doğrudan arama kanıtı.
- 42740470 ve 41638399 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Lezyon null'u:** 20106992 CVO'ların GLP-1'in iştah baskılayıcı etkisi için gerekli olmadığını gösterdi → `MEASUREMENT_ABSENT`; buna karşı c-fos aktivasyonunu düzenliyorlar → `EVIDENCE_LINK`. İki iddia aynı kaynakta ayrı kenar tipleriyle duruyor.
- **İnsan nedenselliği:** 27338632 otoantikorlar ile hasta Ig transferi arasında nedensel zincir kurdu; nadir hastalık → `PARTIAL_MEASUREMENT`; BBB'siz CVO istisnası → `mek:BBB` köprüsü.
- **İltihap köprüsü:** 39647283 SFO endotelinde cGAS nöroiltihabını ölçtü → `mek:inflamasyon` düğümüne `EVIDENCE_LINK`; kompartman kardiyovasküler.
- **Beşli açık:** CVO+fruktoz araması 0 hit; insan + hipotalamus + CVO + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (20106992 CVO lezyonu anoreksiyi engellemedi) |
| Ö3 — beşli açık | **Tuttu** (CVO+fructose 0 hit) |
| Ö4 — hayvan/kardiyovasküler | **Tuttu** (nadir insan otoimmün istisna dışında) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu; dar alanda yeni birinciller bulundu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Hayvan lezyon/ilaç modelleri ve nadir insan otoimmün hastalığı; fruktoz maruziyeti ölçülmedi. §A.4 korundu; empagliflozin deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v206

| Ölçü | VA269 | VA270 |
|---|---|---|
| Kenar | 1500 | **1510** (+10) |
| Düğüm | 789 | **792** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 133673.7 > iştah 67594.8 > hipotalamus 56603.9 > leptin 36817.0 > POMC-AgRP 24486.9 > inflamasyon 22163.3.

## 8. AIKit iç-işleyiş bulgusu

103 uygulamanın ardından rule 7, CVO'nun tek bir 'kan-beyin bariyeri dışı kapı' anlatısını üç katmanda dağıtıyor: lezyon iştah etkisini değiştirmiyor, otoantikorlar susuzluk merkezini doğrudan bozuyor ve endotel SGLT2 nöroiltihabı artırıyor. Merkezi fruktoz iddiası bu katmanlara aktarılmıyor.

## 9. VA44 → VA270 zinciri

VA44–VA269 → **VA270: CVO 23→26 kaynağa çıkarıldı (lezyon null'u, insan SFO otoantikoru, SGLT2-cGAS nöroiltihabı); 1510 kenar/792 düğüm; matris v206**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va270_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
