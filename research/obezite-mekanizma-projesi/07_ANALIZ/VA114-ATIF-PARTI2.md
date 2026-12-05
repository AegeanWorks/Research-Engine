# VA114 — Atıf katmanı 2. parti: 13 doğrulama, poliyol/gut–brain boşluğu doldu; matris v50

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; doğrulanmayan esere kenar eklenmez.

## 1. İkinci doğrulama partisi

VA111'de 133 atıf eserinin 17'si doğrulanmıştı. Bu tur, PMCID'li ve mekanizmayla ilgili **22** kandidattan **13'ü** Europe PMC core abstract ile doğrulandı. Yalnızca bunlar grafe bağlandı; kalan 9'u doğrulanmadığı için bağlanmadı.

| Doğrulanan tür | PMID'ler |
|---|---|
| İnsan | 29352524, 30401926 (fMRI food-cue), 27760995 (resting-state fMRI + hormone), 31484186 (hipotalamik MRS/Glx, anoreksiya), 29504262 (ad libitum yem) |
| Hayvan | 27583555 (minipig, 7 ay şeker + 18FDG PET), 33841723 (sıçan, 14 hafta şeker + leptin), 36335736 (civciv, oral fruktoz → yem alımı + hipotalamik gen) |
| Derleme | 31905727, 37596353, 34497431, 40724577, 41998215 |

## 2. Haritanın adlandırılmamış boşluğu

Veri seti "hipotalamus–fruktoz–**poliyol**–leptin" olarak tanımlanmasına rağmen 360 kenarlık grafikte **poliyol / endojen fruktoz / gut–brain ekseni diye hiçbir düğüm yoktu**. Bu tur, abstract'lerde açıkça geçen ölçümlerden dört düğüm türetildi:

| Yeni düğüm | Dayanak |
|---|---|
| `mek:endojen_fruktoz_yolu` | 41998215 — glukozdan fruktoz üreten endojen yol (VA97–99'daki tuz→endojen fruktoz mekanizmasının insan derleme karşılığı) |
| `mek:bagirsak_beyin_ekseni` | 31905727 — diyet şekerlere ait periferik ve merkezi etkiler; 34497431 — brain–gut–liver ekseni |
| `mek:PET_beyin_metabolizma` | 27583555 — 7 aylık fruktoz/glukoz diyet sonrası 18FDG PET; 34497431 — PET görüntüleme |
| `mek:RS_fMRI` | 27760995 — insan resting-state fMRI + plazma hormonları; 25131690 — insan hipotalamik RS-fc |

⚠ `mek:endojen_fruktoz_yolu` **derleme düzeyinde** bir bağlantı; VA97–99'daki fare nedensellik kanıtının yerine geçmez. K12e korundu.

## 3. Graf ve matris v50

| Ölçü | VA113 | VA114 |
|---|---|---|
| Kenar | 360 | **394** (+34) |
| Düğüm | 217 | **234** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 12290.4 > leptin 6711.5 > hipotalamus 6604.5 > POMC-AgRP 5937.5 > iddia2263 4102.3 > üçlü çalışma 2803.9. Hipotalamus leptin'e iyice yaklaştı; yeni CNS/gut düğümleri merkezî ağı genişletti.

## 4. Dürüst kısıt

- 13 eser core **abstract** düzeyinde doğrulandı; tam metin değil.
- 133 atıf eserinin yaklaşık 89'u hâlâ doğrulanmamış veya ilgisiz; grafe bağlanmadı — bu yokluk kanıtı değil.
- Derleme kenarları (`REVIEW_LINK`) birincil deney kanıtı değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA114 zinciri

VA44–VA113 → **VA114: atıf katmanının 2. partisi — 13 yeni doğrulama, poliyol/endojen fruktoz, gut–brain, PET ve resting-fMRI düğümleri eklendi; 394 kenar/234 düğüm, tek bileşen; matris v50**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va114_citing_batch2.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir (VA111 ham JSON'u girdi olarak saklanır).
