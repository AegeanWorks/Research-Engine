# VA266 — Hipokampus kaynakça çeşitlendi (6. tur); matris v202

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; izokalorik null, TSPO null'u ve cinsiyet özgüllüğü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA265-kanonik-v190.csv dosyasından sıfırdan hesaplandı. 22 kaynaklı mek grubunda **hipokampus** (35 kenar) vardı; hedef hipokampus seçildi (son doğrudan hedef VA253). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va266.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **25892667** (2015, Sci Rep) | Fare, izokalorik fruktoz vs glukoz | Fruktoz yağ kütlesini artırıp aktiviteyi azalttı; **hipokampal nörogenez ve bilişte fark yok**. |
| **40926735** (2025, Diabetes Obes Metab) | İnsan, 12 MZ ikiz çifti | Obezite BGU ve istirahat aktivitesini artırdı ama **TSPO nöroiltihabını artırmadı**; 6 aylık egzersiz BGU/TSPO'yu değiştirmedi. |
| **39049753** (2024, Food Funct) | Fare, aralıklı oruç | Hipokampal nörogenez dişilerde belirgin; mikrobiyota çeşitliliği değişti, fruktoz-1-fosfat sentezi azaldı. |

Sonuç: farklı kaynak **22 → 25**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `isocaloric glucose+hippocampal neurogenesis`, `TSPO+obesity+no effect`, `intermittent fasting+sex-specific`, `fructose+hippocampus+no differences`.
- `isocaloric glucose+neurogenesis` havuzunda **25892667** çıktı: fruktozun etkisi yağ/aktivite düzeyinde, hipokampusta yok → `MEASUREMENT_ABSENT`.
- `TSPO+no effect` havuzunda **40926735** çıktı: nöroiltihap artmadı → `MEASUREMENT_ABSENT` + PET köprüsü.
- 40722643, 33269659 ve 42082725 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **İzokalorik null:** 25892667 aynı kaloriyle fruktozun vücut yağını artırdığını ama hipokampusu etkilemediğini gösterdi → 'fruktoz hipokampusu bozar' genellemesi bu doz/tasarımda desteklenmiyor.
- **PET köprüsü:** 40926735 aynı ikizlerde FDG-PET, TSPO-PET ve fMRI ölçtü → `mek:PET_beyin_metabolizma` düğümüne gerçek eş-ölçüm `EVIDENCE_LINK`.
- **Gut-brain köprüsü:** 39049753 mikrobiyota ve F-1-P ölçtü → `mek:bagirsak_beyin_ekseni` düğümüne `EVIDENCE_LINK`; maruziyet aralıklı oruç, `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan ikiz verisi var ama hipotalamus, fruktoz maruziyeti ve iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (25892667 nörogenez null; 40926735 TSPO null) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — AD/diyet/kognisyon kompartmanı | **Tuttu** (merkezi hipotalamus ölçülmedi) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan doz tasarımı ve insan ikiz kohortu; korelasyonel sonlanımlar. §A.4 korundu; egzersiz/oruç deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v202

| Ölçü | VA265 | VA266 |
|---|---|---|
| Kenar | 1464 | **1472** (+8) |
| Düğüm | 777 | **780** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 131959.9 > iştah 64800.7 > hipotalamus 54713.8 > leptin 36200.3 > POMC-AgRP 23877.5 > inflamasyon 20993.8.

## 8. AIKit iç-işleyiş bulgusu

99 uygulamanın ardından rule 7, hipokampus için 'etki var mı?' sorusunu doz ve ölçüm katmanına bağlıyor: izokalorik fruktozda nörogenez değişmez, obezitede glukoz alımı artarken TSPO sabit kalır, aralıklı oruçta etki cinsiyete bağlıdır. Aynı düğüm bu üç okunuşu ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA266 zinciri

VA44–VA265 → **VA266: hipokampus 22→25 kaynağa çıkarıldı (izokalorik nörogenez null, TSPO null'u, dişi-aralıklı oruç gut-brain köprüsü); 1472 kenar/780 düğüm; matris v202**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va266_hipokampus_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
