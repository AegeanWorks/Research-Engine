# VA245 — PET beyin metabolizması kaynakça çeşitlendi (3. tur); matris v181

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; bölgesel ters yön, sistemik null sonuç ve yöntem tekrarlanabilirliği ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA244-kanonik-v169.csv dosyasından sıfırdan hesaplandı. 19 kaynaklı en düşük mek grubunda **PET_beyin_metabolizma** (22 kenar) vardı; hedef PET seçildi (son doğrudan hedef VA217). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va245.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **39644424** (2025, Endocrine) | İnsan n=9 pilot | Gastrik bypass sonrası normoglisemik FDG alımı kortikal kontrol bölgelerinde azalma eğilimindeyken **hipotalamusta artış** eğilimi; hipotalamus/amigdala hypo→normo oranı diğer bölgeler gibi artmadı. |
| **37353036** (2023, Brain Res Bull) | Sıçan %10 fruktoz 45 gün + NTG migren | FDG mikro-PET: NTG hipotalamik glukoz alımını artırdı; fruktoz+NTG üst/alt kolikullarda metabolizmayı artırdı; **serum glukoz ve LDH değişmedi**. |
| **40775126** (2025, EJNMMI Res) | İnsan T2DM/obezite | FDG-PET/MRI+klamp tekrarlanabilirliği: M-value ICC 0.95, iskelet kası 0.94, **beyin yalnızca iyi-ila-orta**; tam analiz seti daha düşük. |

Sonuç: farklı kaynak **19 → 22**; 8 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `no significant`, `obesity+not`, `insulin resistance+increased`, `FDG repeatability`.
- `repeatability` sorgusu **40775126'yı** getirdi: yöntemin beyin için güvenilirliği sınırlı → `PARTIAL_MEASUREMENT` (biyolojik bulgu değil, ölçüm sınırı).
- `insulin resistance+increased` havuzunda 34728775 (obezite riskiyle beyin glukoz metabolizması değişirken μ-opioid/CB1 reseptör uygunluğu azalıyor) çıktı; aynı 'farklı katman, farklı yön' kategorisi, ayrı kenar üretilmedi.
- 42816435 (FDG-PET+rs-fMRI bütünleşmesi) zaten grafikte (VA217); tekrar sayılmadı.

## 4. Belirsizlik kataloğu

- **Bölgesel ters yön:** 39644424 aynı kişilerde hipotalamus ve kortikal kontrol bölgelerinde zıt FDG değişimi gösterdi → `PARTIAL_MEASUREMENT`. 'Obezite tedavisi beyin metabolizmasını artırır' cümlesi bölge belirtmek zorunda.
- **Sistemik null:** 37353036 fruktozun merkezi etkisini görürken serum glukoz/LDH değiştirmedi → `MEASUREMENT_ABSENT`. Periferik ölçümün değişmemesi merkezi etkiyi geçersiz kılmaz; iki düzey ayrı tutuldu.
- **İki hipotalamus köprüsü:** 39644424 (insan, cerrahi) ve 37353036 (sıçan, fruktoz) hipotalamik glukoz alımını doğrudan ölçtü → `mek:hipotalamus` düğümüne iki ayrı `EVIDENCE_LINK`.
- **Beşli açık:** insan + hipotalamus + PET + fruktoz + iştah/leptin hiçbir kayıtta bir arada değil; insan kaydı cerrahi, sıçan kaydı migren modeli.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (39644424 bölgesel ters yön; 37353036 sistemik null; 40775126 yöntem sınırı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — kompartman/tracer sınırı | **Tuttu** (hepsi FDG-glukoz; hiçbiri fruktoz tracer değil) |
| En çok yanlış çıkması beklenen Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü seçildi |

## 6. Dürüst kısıt

FDG glukoz tracer'dır, fruktoz ölçmez; bu düğümdeki tüm kayıtlar dolaylıdır. §A.4 korundu; RYGB cerrahi müdahalesi kaynakta yapılmıştır, öneri değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v181

| Ölçü | VA244 | VA245 |
|---|---|---|
| Kenar | 1307 | **1315** (+8) |
| Düğüm | 714 | **717** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 116094.4 > iştah 53387.1 > hipotalamus 45191.5 > leptin 31858.5 > POMC-AgRP 20813.1 > inflamasyon 19368.9.

## 8. AIKit iç-işleyiş bulgusu

79 uygulamanın ardından rule 7, aynı yöntemin (FDG-PET) üç farklı güvenilirlik düzeyini taşıyor: bölgesel ters yön, sistemik null ve ölçüm tekrarlanabilirliği. Bir görüntüleme yöntemi 'kanıt' değil, 'kanıtın hangi koşulda neyi gördüğü' olarak kaydediliyor.

## 9. VA44 → VA245 zinciri

VA44–VA244 → **VA245: PET 19→22 kaynağa çıkarıldı (bypass sonrası hipotalamus/korteks ters yönü, sıçan fruktoz+NTG'de sistemik null, insan klamp-PET tekrarlanabilirlik sınırı); 1315 kenar/717 düğüm; matris v181**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va245_pet_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
