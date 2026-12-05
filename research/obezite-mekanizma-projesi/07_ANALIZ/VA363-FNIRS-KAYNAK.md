# VA363 — fNIRS kaynakça çeşitlendi (52. tur); matris v299

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; açlık null'u, yöntemsel kapsam ve inme kapsamı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA362-kanonik-v287.csv dosyasından sıfırdan hesaplandı. 38-kaynak katmanında **fNIRS** (70 kenar) vardı; hedef fNIRS seçildi (alfabetik ilk; son doğrudan hedef VA345'te 35→38 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va363.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39277924** (2024, Appetite) | 44 yetişkin, fNIRS go/no-go | Gıda inhibisyonu açlıkta da kötü; **açlık PFC aktivitesini etkilemedi**; BMI ile ilişki yok. |
| **42067987** (2026, CNS Neurosci Ther) | 30 kişi, fNIRS + EGG | Yemek öncesi/sonrası hayal kurma sınıflandırması **%90.77**; yöntemsel bulgu. |
| **43080265** (2026, Front Hum Neurosci) | 60 inme sonrası MCI, fNIRS | iTBS+HBOT sonrası MMSE ve prefrontal Oxy-Hb **arttı**; inme kohortu. |

Sonuç: farklı kaynak **38 → 41**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `fNIRS+food+appetite+prefrontal`, `fNIRS+obesity+cognitive`, `fNIRS+sugar+intake+brain`; K5 no-difference/not-significant/hunger-no-effect sorguları.
- **39277924** açlığın prefrontal aktiviteyi etkilemediğini kaydetti → `MEASUREMENT_ABSENT`.
- 42545988, 42189484, 40770924, 42018158, 42483644, 39198481, 42631037, 43027547 zaten grafikte; derlemeler ve protokoller elendi.

## 4. Kopru ve sınırlar

- **İştah:** 39277924 gıdaya özgü inhibisyon eksikliğini açlık durumlarında ölçtü → iştah köprüsü.
- **Bağırsak-beyin:** 42067987 eşzamanlı EGG + fNIRS ile yemek durumu sinyallerini sınıflandırdı → bağırsak-beyin köprüsü (yöntemsel kapsam).
- **CBF:** 43080265 kortikal Oxy-Hb'yi inme sonrası MCI'da ölçtü → CBF köprüsü (metabolik olmayan kohort).
- **Beşli açık:** fNIRS kortikal yüzey ölçer; hipotalamus + fNIRS + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (açlık PFC null'u; BMI ilişkisi yok) |
| Ö3 — beşli açık | **Tuttu** (kortikal yüzey ölçümü) |
| Ö4 — insan prefrontal | **Tuttu** (üçü de insan fNIRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Kısmen tuttu (çok sayıda aday zaten grafikteydi) |
| Taban-oran (%30) | adayların çoğu zaten grafikte/derleme; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan prefrontal fNIRS; §A.4 korundu. tDCS/HBOT ve sınıflandırma yöntemleri deneysel/ölçümsel uygulamalardır, öneri değil; 43080265 inme kohortudur, obezite bulgusu değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v299

| Ölçü | VA362 | VA363 |
|---|---|---|
| Kenar | 2541 | **2551** (+10) |
| Düğüm | 1068 | **1071** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 210341.7 > iştah 135607.5 > hipotalamus 101835.0 > leptin 51811.2 > inflamasyon 50951.5 > CBF 37987.0.

## 8. AIKit iç-işleyiş bulgusu

196 uygulamanın ardından rule 7, fNIRS'i tek bir 'obezite beyin görüntüleme aracı' anlatısından çıkarıyor: gıda inhibisyonu açlıktan bağımsız bozuluyor, yemek durumu EGG ile birlikte sınıflandırılıyor ve inme sonrası kortikal oksijenasyon artıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA363 zinciri

VA44–VA362 → **VA363: fNIRS 38→41 kaynağa çıkarıldı (açlık null'u, bağırsak-beyin yöntemsel köprü, inme Oxy-Hb kapsamı); 2551 kenar/1071 düğüm; matris v299**; 38-kaynak katmanında yalnızca poliyol_yolu kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va363_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
