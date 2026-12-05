# VA299 — ChREBP kaynakça çeşitlendi (6. tur); matris v235

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; karaciğer koruması, kas kırılganlığı ve doku zıtlığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA298-kanonik-v223.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **ChREBP** (47 kenar) vardı; hedef ChREBP seçildi (son doğrudan hedef VA283'te 25→28 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va299.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40311678** (2025, JBC) | Fare karaciğer ChREBP knockdown | ChREBP baskısı insulin duyarlılığını **artırdı**; PTEN azaldı, FGF21 salımı arttı; quercetin etkiyi taklit etti. |
| **41510823** (2026, J Endocrinol) | Chrebp−/− Ins2Akita diyabet fare | Chrebp eksikliği sarkopeniyi **ağırlaştırdı** (kilo/kavrama/kas kütlesi düştü), hiperglisemi benzerdi. |
| **42020920** (2026, GeroScience) | 5 uzun yaşayan fare modeli | Karaciğerde ChREBP/FASN/ACC1 **azaldı**, BAT'ta **arttı** → doku zıtlığı. |

Sonuç: farklı kaynak **28 → 31**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `ChREBP+fructose+liver 2024-2026`, `ChREBP+KO+not`, `MLXIPL/ChREBP+insulin resistance`, `ChREBP+intestine/adipose+fructose`.
- **40311678** karaciğer ChREBP baskısının faydalı olduğunu bildirdi → karşı-yön.
- **41510823** Chrebp kaybının kas kaybını artırdığını kaydetti → koruyucu yön.
- **42020920** karaciğer/BAT arasında zıt lipojenik programlar gösterdi → doku farkı.
- 42653001, 41373582, 41196673, 38532128, 41983435, 29107286 zaten grafikte; derlemeler elendi.
- İki EPMC sorgusu geçici zaman aşımı verdi; kısa sözdizimi ve EXT_ID ile yeniden sorgulandı — kanıt boşluğu yok.

## 4. Kopru ve sınırlar

- **Karaciğer koruması:** 40311678 ChREBP–PTEN–FGF21 eksenini insulin duyarlılığını artırıcı olarak gösterdi → `mek:FGF21`, `mek:DNL` köprüleri; quercetin deneyseldir.
- **Kas kırılganlığı:** 41510823 aynı transkripsiyon faktörünün eksikliğinin diyabetik kası zayıflattığını gösterdi → 'ChREBP her yerde zararlı' anlatısı kırıldı.
- **Doku zıtlığı:** 42020920 uzun ömürlü modellerde karaciğer DNL'si düşerken BAT DNL'sinin arttığını kaydetti → `mek:DNL` köprüsü; doku bağlamı kritik.
- **Beşli açık:** fare karaciğer/kas/BAT; insan + hipotalamus + ChREBP + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (baskı faydalı; eksiklik kası bozdu; doku zıtlığı) |
| Ö3 — beşli açık | **Tuttu** (fare/merkezi olmayan kompartmanlar) |
| Ö4 — karaciğer/adipoz | **Kısmen tuttu** (karaciğer/kas/BAT; adipoz alt tipi sınırlı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (zaman aşımı yeniden sorguyla çözüldü) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare karaciğer/kas/BAT modelleri; §A.4 korundu. Quercetin ve genetik manipülasyonlar deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v235

| Ölçü | VA298 | VA299 |
|---|---|---|
| Kenar | 1797 | **1806** (+9) |
| Düğüm | 876 | **879** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 151538.8 > iştah 87076.3 > hipotalamus 70331.3 > leptin 42748.0 > inflamasyon 29791.4 > POMC-AgRP 27032.3.

## 8. AIKit iç-işleyiş bulgusu

132 uygulamanın ardından rule 7, ChREBP'i tek bir 'lipojenik transkripsiyon faktörü' anlatısından çıkarıyor: karaciğerde baskılanması insulin duyarlılığını artırıyor, eksikliği kası zayıflatıyor ve uzun ömürlü modellerde karaciğer/BAT lipogenezleri zıt yönlere gidiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA299 zinciri

VA44–VA298 → **VA299: ChREBP 28→31 kaynağa çıkarıldı (PTEN/FGF21 koruması, sarkopeni karşı-yönü, karaciğer/BAT doku zıtlığı; FGF21/DNL köprüleri); 1806 kenar/879 düğüm; matris v235**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va299_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
