# Tur 588 — CT.gov derin tarama: fruktozun insan hipotalamus/leptin/iştah bileşenleri kayıtlı, ama üçlü hâlâ bir arada yok (İddia 2312–2316)

`#CTgov` `#insan` `#hipotalamik-fMRI` `#leptin` `#sonsuz-kayıt` `#T578-iyiletirme`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t588.md`](../scratch/k13-t588.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** T578 CT.gov'da 3 sorguyla üçlüyü açık doğruladı; **T578'nin kapsamadığı sonlanım odaklı 4 sorgu** (leptin / iştah / tokluk / hipotalamik görüntüleme) çalıştırıldı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (kayıtlardaki dozlar yalnızca kaynak künyesinde geçer).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2312–2316 (5) | 5 (hepsi) | 0 — **üçlü hâlâ açık, ama gerekçe iyileştirildi** | **2 (Ö1/Ö2 tahminleri yanlış çıktı)** |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan fruktoz+leptin kaydı yok (75%) | **YANLIŞ:** **NCT00651001** — *Metabolic Syndrome and Leptin Level Associated With Fructose Consumption in Spain*, n=800, **birincil sonlanım: serum leptin ↔ fruktoz alımı**, COMPLETED — ama **sonuç yok, yayın bulunamadı** | ❌ **Tahmin yanlış** |
| **Ö2** | Hipotalamik görüntüleme yok/sınırlı (60%) | **YANLIŞ:** **NCT03247114** — *fMRI of Hypothalamic Responses to Glucose, Fructose, Sucrose and Sucralose*, n=16, birincil sonlanım **hipotalamik fonksiyon**; ayrıca yayınlanmış **32558624** ve ledger'daki **23280226** | ❌ **Tahmin yanlış** |
| **Ö3** | Üçlü aynı kayıtta yok (85%) | **Doğru:** bileşenler ayrı kayıtlarda; **hiçbirinde üçlü + sonuç yok** | ✅ **Tuttu** |

## §2 — CT.gov 4 sorgu (T578'nin 3 sorgusuna ek)

| Sorgu | Toplam | Ana bulgu |
|---|---|---|
| `fructose AND leptin` | 25 | **NCT00651001** (leptin birincil sonlanım, n=800) |
| `fructose AND appetite` | 31 | NCT01713023 (iştah/palatabilite ikincil), NCT02946983 (açlık skoru) |
| `fructose AND satiety` | 26 | NCT02902224 (fruktoz+GLP-1 tokluk sinyali, obez+baratrik) |
| `fructose AND (hypothalamus OR fMRI OR brain imaging)` | 26 | **NCT03247114** (hipotalamik fMRI), NCT02902224, NCT02946983 |

⚠ **Hiçbir kilit kayıtta `hasResults` yok** (NCT03247114, NCT00651001, NCT02946983, NCT02902224, NCT01713023 — hepsi `COMPLETED`, hepsi `hasResults: False`). Kayıt varlığı = **çalışmanın yapıldığı/planlandığı**, sonuç kanıtı DEĞİL.

## §3 — Bileşenler (ayrı çalışmalar)

1. **NCT03247114** (COMPLETED, n=16, sonuç yok): 5 oturum, su referansına karşı glukoz/fruktoz/sukroz/sukraloz içeren içecek, **hipotalamus BOLD sinyali**; birincil sonlanım «Hypothalamic function in response to glucose, fructose, sucrose, and sucralose». Europe PMC'de doğrudan yayın bulunamadı (NCT sorgusu 1 hit: 29806553 — **glukoz-only, n=25, hipotalamus geçmiyor** → bu kaydın yayını DEĞİL).
2. **NCT00651001** (COMPLETED, n=800 tahmini, sonuç yok): İspanya/Minorka FFQ, fruktoz alımı ↔ serum **leptin** (birincil) + metabolik sendrom özellikleri. Europe PMC NCT sorgusu **0 hit** → yayın bulunamadı.
3. **32558624** (2022, yayınlanmış): NCT02946983'in yayını — 15 sağlıklı kişi, **intragastrik fruktoz (25 g)** → phMRI; **hipotalamus** dahil homeostatik/hedonik bölgelerde fruktoz etkisi; duygusal derecelendirmede ana etki yok; bağırsak hormonları ölçüldü. **Leptin/iştah sonlanımı yok.**
4. **23280226** (2013, **zaten ledger'da**): 20 sağlıklı yetişkin, fruktoz vs glukoz → **hipotalamik bölgesel serebral kan akımı** (glukozda daha büyük azalma), hipotalamus↔diğer bölge fonksiyonel bağlantı + hormon yanıtları. İnsan hipotalamik fruktoz ölçümünün **kanıtlı örneği**.
5. **NCT01713023** → yayını **31365624** (2019, T1DM, n=16): fruktoz/glukoz postprandiyal metabolizma; kayıtta iştah/palatabilite ve TAS1R2 ikincil sonlanım, yayın abstract'inde **iştah sonucu raporlanmadı**.

## §4 — Hüküm ve kalibrasyon

- **Ö1/Ö2 yanlış, Ö3 doğru.** T578'nin **«üçlü aynı çalışmada test edilmedi»** hükmü korunuyor; ama gerekçe **iyileştiriliyor**: «insan hipotalamik fruktoz ölçümü yok» veya «insan fruktoz–leptin çalışması yok» dernek doğru — her ikisi de **kayıtlı/ölçülmüş**, üstelik hipotalamik ölçüm yayınlanmış (23280226, 32558624). Eksik olan: **(a)** üç bileşenin aynı çalışmada birleşmesi, **(b)** kilit kayıtların sonuçlarının postalanması/yayınlanması.
- **K12g:** NCT03247114 (hipotalamus) + NCT00651001 (leptin) + NCT01713023 (iştah) **üç ayrı çalışma — birleştirilip üçlü kanıt üretilmedi**.
- **K12e/K12f:** kayıt ≠ sonuç; sonuçsuz kayıt ≠ olumlu/olumsuz etki; T1DM pilotu → genel popülasyon aktarımı YASAK.
- H03/Z4 korundu; §A.4: öneri YOK.

## §5 — Ders

Ön-kayıt Ö1/Ö2 «yok» tahminleri **yanlış çıktı** — ve bu, T578'den bu yana kullanılan borç gerekçesinin fazla geniş olduğunu gösterdi. Disiplin gereği kart değiştirilmedi; hüküm düzeltildi: **merkezi köprü hâlâ açık, ama artık «ölçülmediği için» değil «bileşenler ayrı kayıtlarda ve sonuçlar postalanmadığı için» açık**. Bir olumsuz iddiayı («X yok») korumak, o iddiayı destekleyen kanalın kapsamını da denetlemeyi gerektirir — geniş olmayan bir taramadan çıkan «yok» hükmü, daha derin taramayla **iyileştirilmeli** (kaldırılmalı değil).
