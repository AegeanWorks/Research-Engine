# VA264 — PET beyin metabolizması kaynakça çeşitlendi (5. tur); matris v200

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; periferik null sonuç, yaş özgüllüğü ve çift-modalite köprüsü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA263-kanonik-v188.csv dosyasından sıfırdan hesaplandı. 22 kaynaklı mek grubunda **PET_beyin_metabolizma** (26 kenar) vardı; hedef PET seçildi (son doğrudan hedef VA254). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va264.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41348591** (2026, Am J Physiol Endocrinol Metab) | İnsan n=10 PET crossover | İntranazal insulin beyin glukoz alımını **azalttı** (etki viseral yağla ilişkili); kas, karaciğer ve yağ dokusunda **anlamlı etki yok**. |
| **40604159** (2024, npj Metab Health Dis) | İnsan n=79 PET/MR | Insulin direnci genç erişkinlerde bölgesel beyin glukoz metabolizmasını düşürdü; **aynı ilişki yaşlılarda yok**; düşük metabolizma çalışma belleğiyle ilişkili. |
| **37824728** (2024, J Cereb Blood Flow Metab) | İnsan obez/zayıf, ¹H-MRS + FDG-PET | Klamp sırasında BGU glutamin/glutamat, total kolin ve total kreatin ile pozitif ilişkili; obezitede total NAA düşük; kilo kaybı sonrası yalnızca kreatin arttı. |

Sonuç: farklı kaynak **22 → 25**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `intranasal insulin+no significant effect`, `cerebral glucose+IR+older adults`, `FDG-PET+MRS+obesity`, `brain hypometabolism+obesity+not significant`.
- `intranasal insulin+no effect` havuzunda **41348591** çıktı: merkezi etki var, periferik yok → `MEASUREMENT_ABSENT` (periferik sonlanım).
- `FDG-PET+MRS+obesity` havuzunda **37824728** çıktı; aynı kişilerde iki modalite ölçüldü → gerçek çapraz-modalite köprüsü.
- 39644424, 37353036 ve 40775126 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Yön tersinmesi:** 41348591 insülinin beyin glukoz alımını artırmak yerine azalttığını gösterdi → `EVIDENCE_LINK`; periferik dokularda etki yok → `MEASUREMENT_ABSENT`. 'Central insulin peripheral metabolizmayı iyileştirir' varsayımı bu kohorta göre desteklenmiyor.
- **Yaş özgüllüğü:** 40604159 ilişkiyi gençlerde bulup yaşlılarda bulmadı → `PARTIAL_MEASUREMENT`; 'IR her yaşta beyin metabolizmasını düşürür' cümlesi sınırlandı.
- **MRS köprüsü:** 37824728 aynı kişilerde PET ve MRS ölçtü → `mek:MRS_BRAIN_FRUCTOZ` düğümüne `EVIDENCE_LINK` (gerçek eş-ölçüm, varsayımsal aktarım değil).
- **Beşli açık:** üçü de insan ama hipotalamus, fruktoz maruziyeti ve iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (41348591 periferik null ve beyin yönü ters; 40604159 yaşlı null) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — AD/T2DM kompartmanı | **Tuttu** (PET/MR kortikal ölçümler; K12g korundu) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

İnsan PET çalışmaları kortikal/bölgesel ölçümler; FDG glukoz izleyicidir, fruktoz değil. §A.4 korundu; intranazal insulin deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v200

| Ölçü | VA263 | VA264 |
|---|---|---|
| Kenar | 1450 | **1457** (+7) |
| Düğüm | 771 | **774** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 130022.2 > iştah 63654.3 > hipotalamus 54251.7 > leptin 35957.1 > POMC-AgRP 23703.6 > inflamasyon 20859.1.

## 8. AIKit iç-işleyiş bulgusu

97 uygulamanın ardından rule 7, PET sinyalinin yönünü tek başına varsaymayı reddediyor: insulin beyin glukoz alımını azaltabiliyor, periferik etki yok, yaş grubu ilişkiyi değiştiriyor. Aynı kişilerde PET+MRS ölçümü, iki yöntem düğümü arasında kanıt temelli bir köprü kuruyor.

## 9. VA44 → VA264 zinciri

VA44–VA263 → **VA264: PET 22→25 kaynağa çıkarıldı (intranazal insülinin periferik null'u, IR'nin yaşa özgü etkisi, PET–MRS eş-ölçüm köprüsü); 1457 kenar/774 düğüm; matris v200**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va264_pet_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
