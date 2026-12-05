# VA385 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (74. tur); matris v321

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yöntemsel uygulanabilirlik, keton karşı-yönü ve eğilim null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA384-kanonik-v309.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (82 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA367'de 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va385.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42122474** (2026, Sensors) | 3 sağlıklı, HP 13C-aKG MRS | aKG ve glutamat sinyali tekrarlanabilir; ilk insan uygulaması. |
| **42384016** (2026, Diabetes) | T1DM hipoglisemi, MRS + MCT diyeti | BHB katkısı yüksek, bellek iyileşti **AMA** hormonlar değişmedi. |
| **42951684** (2026, Schizophr Bull) | 64 psikoz + 42 akraba + 43 kontrol, 7T MRS | NAA düşük, beyin glukozu yüksek; NAAG sadece **eğilim**. |

Sonuç: farklı kaynak **42 → 45**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `hyperpolarized 13C+brain+metabolism+human`, `MRS+brain+metabolic+human+cognition`, `deuterium metabolic imaging+brain`; K5 no-change/not-significant/no-difference sorguları.
- **42384016** kontraregülatör hormon yanıtlarının değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **42951684** NAAG farkının yalnızca eğilim düzeyinde olduğunu verdi → `MEASUREMENT_ABSENT`.
- **42122474** yöntemsel uygulanabilirliği gösterdi (n=3); 42613015/42216701/41934329/40273422 zaten grafikte.

## 4. Kopru ve sınırlar

- **Yöntem:** 42122474 HP aKG MRS'in insan beyninde uygulanabilirliğini verdi → beyin-metabolizma görüntüleme köprüsü.
- **Keton:** 42384016 BHB'nin hipoglisemide beyin metabolizmasını desteklediğini, MCT diyetinin belleği iyileştirdiğini gösterdi → görüntüleme köprüsü + karşı-yön.
- **Psikoz:** 42951684 NAA/glukoz değişimlerini verdi; NAAG eğilim düzeyinde → `MEASUREMENT_ABSENT`.
- **Beşli açık:** insan MRS; hipotalamus + MRS_BRAIN_FRUCTOZ + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (hormon null'u; NAAG eğilimi; keton karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan MRS/hayvan görüntüleme | **Tuttu** (üçü de insan MRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan MRS kohortları; §A.4 korundu. MCT diyeti deneysel müdahaledir, öneri değil; bu turda fruktoza özgü MRS ölçümü yapılmadı ve 42122474 yalnızca üç kişide uygulanabilirlik göstergesidir. Ledger'a yazılmadı.

## 7. Graf ve matris v321

| Ölçü | VA384 | VA385 |
|---|---|---|
| Kenar | 2815 | **2825** (+10) |
| Düğüm | 1134 | **1137** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 235764.6 > iştah 154969.4 > hipotalamus 109788.2 > inflamasyon 57440.7 > leptin 54315.2 > CBF 42348.1.

## 8. AIKit iç-işleyiş bulgusu

218 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u tek bir 'beyin fruktozu MRS ile görülür' anlatısından çıkarıyor: hiperpolarize aKG sinyali uygulanabilir, ketonlar hipoglisemide beyin enerjisini destekliyor ve psikozda NAA düşüşüne karşın NAAG yalnızca eğilimde kalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA385 zinciri

VA44–VA384 → **VA385: MRS_BRAIN_FRUCTOZ 42→45 kaynağa çıkarıldı (HP-aKG yöntemi, keton karşı-yönü, NAAG null'u; görüntüleme köprüleri); 2825 kenar/1137 düğüm; matris v321**. 42-kaynak katmanında 5 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va385_mrs_beyin_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
