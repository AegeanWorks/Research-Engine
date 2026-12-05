# VA390 — AMPK kaynakça çeşitlendi (79. tur); matris v326

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; AKT null'u/AMPK telafisi ve iki AMPK bağımlı bitkisel etki ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA389-kanonik-v314.csv dosyasından sıfırdan hesaplandı. 43-kaynak katmanında **AMPK** (67 kenar) vardı; hedef AMPK seçildi (alfabetik ilk; son doğrudan hedef VA365'te 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va390.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42417559** (2026, J Cachexia Sarcopenia Muscle) | AKT izoform KO fare | Adipoz AKT2 gerekli **AMA** iskelet kasında glukoz alımı korundu; AMPK devreye girdi. |
| **42944621** (2026, Phytother Res) | HFFD MASH + magnoflorin | AMPKα lipofajiyi artırdı; susturma faydayı **engelledi**. |
| **42504684** (2026, Food Funct) | HFFD MASLD + Rosa polisakkariti | AMPK/autofaji ile steatoz azaldı, DNL düştü. |

Sonuç: farklı kaynak **43 → 46**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `AMPK+skeletal muscle+obesity+KO`, `AMPK+metformin+human+trial`, `AMPK+fructose+liver+activation`; K5 not-required/no-effect/independent sorguları.
- **42417559** AKT'ın iskelet kasında glukoz alımı için gerekli olmadığını, AMPK'nın telafi ettiğini verdi → `MEASUREMENT_ABSENT` + karşı-yön.
- **42944621** AMPKα susturmasının magnoflorin faydasını bozduğunu kaydetti → karşı-yön.
- **42504684** polisakkaridin AMPK yoluyla katabolik yeniden programlama yaptığını gösterdi → karşı-yön.
- 43103266, 42653692, 43024104, 42954343, 42555357, 42810392 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Kas:** 42417559 dokusal AKT bağımlılığını ayırdı ve AMPK telafisini ölçtü → null + karşı-yön.
- **Lipofaji:** 42944621 magnoflorinin AMPKα'ya bağımlılığını susturma ile kanıtladı → DNL/fruktoz köprüleri.
- **Autofaji:** 42504684 AMPK/autofaji eksenini DNL azalmasıyla ilişkilendirdi → DNL/fruktoz köprüleri.
- **Beşli açık:** insan+hipotalamus+AMPK+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (AKT null'u/AMPK telafisi; iki AMPK bağımlı onarım) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — karaciğer/adipoz/kas | **Tuttu** (kas ve karaciğer kompartmanları) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare kas/karaciğer modelleri; §A.4 korundu. Magnoflorin ve polisakkarit deneysel uygulamalardır, öneri değil; AMPK'nın AKT yokluğundaki telafisi kas dokusuna özgüdür. Ledger'a yazılmadı.

## 7. Graf ve matris v326

| Ölçü | VA389 | VA390 |
|---|---|---|
| Kenar | 2872 | **2886** (+14) |
| Düğüm | 1149 | **1152** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 238673.9 > iştah 158941.6 > hipotalamus 112416.4 > inflamasyon 57931.4 > leptin 54952.0 > CBF 44026.2.

## 8. AIKit iç-işleyiş bulgusu

223 uygulamanın ardından rule 7, AMPK'i tek bir 'enerji sensörü, aktivasyonu iyi' anlatısından çıkarıyor: iskelet kası AKT olmadan AMPK ile glukoz alımını koruyor, bitkisel bileşikler AMPKα olmadan MASH faydasını yitiriyor ve polisakkarit katabolik yeniden programlama yapıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA390 zinciri

VA44–VA389 → **VA390: AMPK 43→46 kaynağa çıkarıldı (AKT null'u/AMPK telafisi, iki AMPK bağımlı karaciğer onarımı; DNL/fruktoz köprüleri); 2886 kenar/1152 düğüm; matris v326**. 43-kaynak katmanında 4 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va390_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
