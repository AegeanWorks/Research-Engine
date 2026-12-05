# VA239 — ChREBP kaynakça çeşitlendi (5. tur); matris v175

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; insan genetik null sonucu, cinsiyet/karaciğer sınırı ve tür dışı hipotalamus yakın kaçışı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA238-kanonik-v163.csv dosyasından sıfırdan yeniden hesaplandı. 18 kaynaklı kalan tek mek düğümü **ChREBP** (28 kenar). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va239.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **29098321** (2018, Diabetologia) | İnsan meta-analiz, n=34748 | Her ek SSB porsiyonu yüksek açlık glukozu (β=0.014 mmol/l, p=1.5×10⁻³) ve insülini (β=0.030, p=2.0×10⁻¹⁰) ile ilişkili; **18 ChREBP-FGF21 yolu SNP'si bu ilişkiyi değiştirmedi**; KLB rs1542423 keşif sinyali replikasyonda doğrulanmadı. |
| **38532128** (2024, EMBO reports) | Fare, hepatosit-spesifik KO | Yüksek fruktoz + gebelik hepatik ChREBP'yi aşırı aktive etti, MTTP üzerinden progesteron sentezini artırıp insülin direncini kötüleştirdi; hepatosit ChREBP delesyonu hem annede hem dişi yavruda IR'yi engelledi. |
| **30225518** (2018, J Comp Physiol A) | Göküşağı balığı hipotalamusu | İn vivo ICV ve in vitro glukoz/oleat: chrebpα mRNA ikisiyle de düştü, protein oleatla düştü/glukozla arttı; yem alımını düzenleyen nöropeptitlerle ilişkilendirildi. **Fruktoz yok, tür dışı.** |

Sonuç: farklı kaynak **18 → 21**; 5 kenar eklendi (önceki turlardan daha az kenar: üç kaydın ikisi yalnızca sınır/near-miss taşıyor).

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `independent+fructose`, `deficiency+no effect`, `knockout+did not`, `hypothalamus+food intake`.
- `independent` havuzunda **41408829** (BAT fruktoz alımının ChREBP'den bağımsızlığı) çıktı **ama bu kayıt grafikte VA181'den beri vardı**. Yeni kaynak sanılıp tekrar üretilmedi; yapi.csv'de `rejected_duplicate` olarak kaydedildi. Bu, arama sonucunun düğüm üyeliğiyle karıştırılmaması gerektiğinin bir örneği.
- `knockout+did not` havuzunda 35152269 (BAT ChREBP KO: DNL↓ ama termogenez etkilenmedi) ve 29098321'in genetik null sonucu vardı; ikincisi seçildi.
- `hypothalamus+food intake` sorgusunda **tek sonuç 30225518** çıktı: gerçek hipotalamik ChREBP ölçümü var ama göküşağı balığında ve glukoz/oleat ile. K12e gereği memeli/insan hipotalamusuna aktarım yapılmadı; `PARTIAL_MEASUREMENT` olarak tutuldu.

## 4. Belirsizlik kataloğu

- **İnsan genetik null:** 29098321 SSB↔glukoz/insülin ilişkisini buldu ama ChREBP-FGF21 yolu varyantlarının bu ilişkiyi değiştirmediğini gösterdi → `EVIDENCE_LINK` + `MEASUREMENT_ABSENT` aynı kaynaktan. Önceki null'lar ölçüm (VA236 CBF) ve reseptör (VA237 GLP-1R) düzeyindeydi; bu tur **genetik etkileşim** düzeyinde.
- **K12g sınırı:** SSB, izole fruktoz ölçümü değil. Kayıt 'fruktoz ile' diye etiketlenmedi.
- **Cinsiyet/kompartman:** 38532128 yalnızca dişi yavrular ve karaciğer; 'ChREBP eksikliği insülin direncini engeller' cümlesi bu bağlama özel (`PARTIAL_MEASUREMENT`).
- **Tür dışı yakın kaçış:** 30225518 hipotalamik ChREBP ölçen tek komşu ama fruktoz yok ve balık. 'Hipotalamik ChREBP kanıtı yok' hükmü artık 'memeli/insan hipotalamusunda ve fruktozla ölçülmedi' olarak daraltılmalı; VA592'deki ChREBP boşluğu bu incelikle korunuyor.
- **Beşli açık:** insan + hipotalamus + fruktoz + ChREBP + iştah/leptin hiçbir kayıtta bir arada değil.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — insan birincili veya null | **Tuttu** (29098321 her ikisi) |
| Ö3 — beşli açık kalacak | **Tuttu** |
| Ö4 — çoğu aday periferik | **Tuttu** (karaciğer, BAT, balık hipotalamusu; hiçbiri memeli hipotalamusu değil) |
| En çok yanlış çıkması beklenen Ö1 | Tuttu; literatür tükenmedi |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; biri zaten grafikteydi → doğrulama değil **düğüm üyeliği** kontrolü kritikti |

## 6. Dürüst kısıt

İnsan kaydı genetik etkileşim düzeyinde; ChREBP aktivitesini ölçmedi. Hayvan kaydı karaciğer ve gebelikle sınırlı. Balık kaydı hipotalamusu ölçtü ama fruktoz ve memeli değil. §A.4 korundu; doz/porsiyon bilgileri yalnızca ölçülmüş maruziyet kaydı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v175

| Ölçü | VA238 | VA239 |
|---|---|---|
| Kenar | 1268 | **1273** (+5) |
| Düğüm | 696 | **699** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 112417.2 > iştah 50759.9 > hipotalamus 41838.4 > leptin 30440.3 > POMC-AgRP 20142.2 > inflamasyon 18564.3.

## 8. AIKit iç-işleyiş bulgusu

73 uygulamanın ardından rule 7'nin belirsizlik kataloğü **genetik etkileşim düzeyinde ölçümde etki yok** ve **tür dışı yakın kaçış** ile genişledi. Daha da önemlisi: K5 havuzunda grafikte zaten bulunan bir kaynak (41408829) çıktı ve yeni sanılmadı. Denetim yalnızca 'kaynak var mı?' değil, 'bu kaynak bu düğümde zaten var mı?' sorusunu da sormalı.

## 9. VA44 → VA239 zinciri

VA44–VA238 → **VA239: ChREBP 18→21 kaynağa çıkarıldı (insan SSB-genetik null, hepatosit KO'da dişi/gebelik sınırı, göküşağı hipotalamusu near-miss); 1273 kenar/699 düğüm; matris v175**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va239_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
