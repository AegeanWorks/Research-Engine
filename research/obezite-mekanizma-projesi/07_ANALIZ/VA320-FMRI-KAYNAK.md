# VA320 — fMRI_food_cue kaynakça çeşitlendi (9. tur); matris v256

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; pilot null'u, gruplararası karşı-yön ve iştah fenotipi faz ayrımı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA319-kanonik-v244.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında **fMRI_food_cue** (47 kenar) vardı; hedef fMRI_food_cue seçildi (son doğrudan hedef VA301'de 28→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va320.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42949946** (2026, PLoS One) | İnsan, n=17 pilot fMRI | Dinamik (video) vs statik yemek ipucu ödül/iştah bölgelerinde **anlamlı değişim yapmadı**; yalnızca sağ oksipital fusiformda etki. |
| **42657320** (2026, Front Psychiatry) | İnsan GHADD, es-sigara/AUD/obezite | Eski sigara içicileri yüksek kalorili yemek ipucuna obezite grubundan **daha güçlü** BOLD verdi (çekicilik eşit). |
| **42431322** (2026, J Affect Disord) | İnsan MDD iştah fenotipleri | HypoMDD yemek ipucuna yüksek/parasal ipucuna düşük bağlantı; HyperMDD tersi (beklenme/sonuç fazlarında). |

Sonuç: farklı kaynak **31 → 34**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ayrı sorgu: `fMRI+food cue+obesity+reward`, `fMRI+food cue+weight loss+not+increase`, `fMRI+appetite+leptin+hypothalamus+human`.
- **42949946** ipucu formatının ödül bölgelerinde etkisiz olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42657320** eski sigara içicilerinde yemek yanıtının obezite grubundan yüksek olduğunu gösterdi → karşı-yön grup farkı.
- **42431322** iştah fenotiplerinde zıt devre profilleri verdi → seçici/koşullu etki.
- 43051149, 43030110, 42762879, 42912392, 42477311, 42723978, 42258747, 42776350 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Pilot null'u:** 42949946 dinamik/sunum formatının tek başına ödül yanıtını değiştirmediğini gösterdi → `MEASUREMENT_ABSENT` + `PARTIAL_MEASUREMENT` (n=17).
- **Gruplararası karşı-yön:** 42657320 yemek ipucu reaktivitesinin obezitede değil eski sigara içicilerinde yüksek olabileceğini gösterdi → `mek:istah_davranis` köprüsü (VAS/ad libitum yemek ölçüldü).
- **Faz ayrımı:** 42431322 beklenme ve sonuç fazlarında zıt bağlantı profilleri verdi → `TEMPORAL_CONTEXT` + `mek:istah_davranis` köprüsü.
- **Beşli açık:** üçü de insan fMRI; ödül/striatum/OFC bölgeleri ölçüldü, hipotalamus + fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (format null'u; es-sigara > obezite; zıt MDD fenotipleri) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz/leptin bir arada yok) |
| Ö4 — insan fMRI/klinik | **Tuttu** (üçü de insan fMRI) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 11 adayın 11'i EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan fMRI korelasyonel ölçümleri; §A.4 korundu. Video/statik ipucu, ad libitum test yemeği ve parasal teşvik görevi deneysel protokollerdir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v256

| Ölçü | VA319 | VA320 |
|---|---|---|
| Kenar | 2024 | **2034** (+10) |
| Düğüm | 939 | **942** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 168549.8 > iştah 102494.1 > hipotalamus 78416.2 > leptin 45068.9 > inflamasyon 36243.3 > POMC-AgRP 28617.5.

## 8. AIKit iç-işleyiş bulgusu

153 uygulamanın ardından rule 7, fMRI_food_cue'yu tek bir 'obezitede artan ödül yanıtı' anlatısından çıkarıyor: sunum formatı ödül bölgelerini değiştirmiyor, yanıt obezitede değil eski sigara içicilerinde yükseliyor ve iştah fenotipi yemek/para devrelerini zıt yönlendiriyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA320 zinciri

VA44–VA319 → **VA320: fMRI_food_cue 31→34 kaynağa çıkarıldı (pilot null'u, es-sigara karşı-yönü, MDD faz ayrımı; iştah köprüleri); 2034 kenar/942 düğüm; matris v256**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va320_fmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
