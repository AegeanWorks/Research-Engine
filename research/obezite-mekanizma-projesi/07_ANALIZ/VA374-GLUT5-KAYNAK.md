# VA374 — GLUT5 kaynakça çeşitlendi (63. tur); matris v310

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan biyopsi null'u, tümör derecesi sınırı ve amiloid null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA373-kanonik-v298.csv dosyasından sıfırdan hesaplandı. 40-kaynak katmanında **GLUT5** (75 kenar) vardı; hedef GLUT5 seçildi (alfabetik ilk; son doğrudan hedef VA356'da 37→40 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va374.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **34130330** (2021, Z Gastroenterol) | 223 FM + 42 kontrol + 29 çölyak | Duodenal GLUT5 FM'de **farklı değil**, H2 ile ilişkisiz; çölyakta farklı. |
| **41194024** (2025, BMC Cancer) | RCC hücre/hasta örnekleri | circ_001024 → miR-145-3p → GLUT5; GLUT5 sadece WHO/ISUP derecesiyle ilişkili. |
| **39970850** (2025, J Neuroimmunol) | 5XFAD fare, dekstroz vs fruktoz | Slc2a5 azaldı, mikroglia yanıtı değişti **AMA** plak yükü aynı. |

Sonuç: farklı kaynak **40 → 43**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `GLUT5+SLC2A5+KO+fructose+mice`, `GLUT5+tumor+human+expression`, `GLUT5+kidney+fructose+rats`; K5 not-required/no-effect/inhibition-no-change sorguları.
- **34130330** GLUT5'un fruktoz malabsorpsiyonunu açıklamadığını verdi → `MEASUREMENT_ABSENT`.
- **39970850** şeker kaynağına karşın amiloid plak yükünün aynı olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42074334** butiratın GLUT5 yanıtının hücre hattına bağlı değiştiğini gösterdi (kapsam sınırı).
- 41224716, 42360090, 41843684, 41205649, 42675041, 39953803, 42787161 zaten grafikte; 42003899 GLUT8 odaklı olduğu için elendi.

## 4. Kopru ve sınırlar

- **İnsan biyopsi:** 34130330 duodenal GLUT5'in FM belirteci olmadığını gösterdi → fruktoz köprüsü + null.
- **RCC:** 41194024 circRNA/miR eksenini GLUT5'e bağladı; klinik ilişki yalnızca derece ile sınırlı → `PARTIAL_MEASUREMENT`.
- **Mikroglia:** 39970850 Slc2a5 azalmasını ve şeker kaynağına bağlı yanıtı ölçtü → mikroglia/fruktoz köprüleri.
- **Beşli açık:** insan+hipotalamus+GLUT5+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (FM null'u; plak null'u; Slc2a5 azalması) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz+iştah ölçümü yok) |
| Ö4 — bağırsak/böbrek/tümör/karaciğer | **Kısmen tuttu** (bağırsak/tümör/beyin; karaciğer bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan duodenal biyopsi/RCC örnekleri ve fare AD modeli; §A.4 korundu. circRNA ekseni ve diyet müdahalesi deneysel uygulamalardır, öneri değil; GLUT5 ifadesi FM'de belirteç değildir ve plak yükü şeker kaynağından bağımsız kalmıştır. Ledger'a yazılmadı.

## 7. Graf ve matris v310

| Ölçü | VA373 | VA374 |
|---|---|---|
| Kenar | 2677 | **2690** (+13) |
| Düğüm | 1101 | **1104** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 225928.0 > iştah 145356.1 > hipotalamus 106828.7 > inflamasyon 53820.3 > leptin 52828.6 > CBF 39071.0.

## 8. AIKit iç-işleyiş bulgusu

207 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz taşıyıcısı, arttıkça kötü' anlatısından çıkarıyor: duodenal ifade malabsorpsiyonu açıklamıyor, RCC'de yalnızca tümör derecesiyle ilişkileniyor ve AD mikroglibinde azalırken plak yükü değişmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA374 zinciri

VA44–VA373 → **VA374: GLUT5 40→43 kaynağa çıkarıldı (insan biyopsi null'u, RCC derece sınırı, mikroglia plak null'u; fruktoz/mikroglia köprüleri); 2690 kenar/1104 düğüm; matris v310**. 40-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va374_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
