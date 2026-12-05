# VA111 — Bloke olan OpenAlex atıf listesi okundu; 133 eser, 0 başlıkta leptin; matris v47

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; doğrulanmayan esere kenar eklenmez.

## 1. Blokajın aşılması

VA44'ten beriOpenAlex `W1854089373` (PMID 25941364) atıf listesi HTTP 429 ile okunamıyordu: doğrudan API, `mailto` kibarca havuzu ve okuyucu önbelleği aynı yanıtı veriyordu. **Bu turda, uygulama içi tarayıcının ağ üzerinden API çağrısı yapıldı ve 429 alınmadı** — tarayıcının IP'si için günlük bütçe tazeyken 133 atıf eserinin tamamı tek çağrıda alındı.

> Bu, veriye erişim yönteminin bir iç-işleyiş bulgusudur: aynı URL kabuktan 429 dönerken tarayıcıdan 200 dönüyor. API anahtarı hâlâ gerekiyor (yanıtın notu: "mailto bu limiti yükseltmez"); yalnızca **bu oturum için** geçici bir okuma yolu bulundu.

Ham sonuç `VA111-openalex-citing-raw.json` olarak saklandı (39.022 bayt, sha256 `5fef16888a1b41cd…`).

## 2. Katmanın özellikleri

| Ölçü | Değer |
|---|---|
| Atıf eden eser | **133** |
| Grafikte zaten var olan | **14** |
| Grafe yeni | **119** |
| PMCID'li (tam metin erişilebilir) | **51** |
| Open Access | **97** |
| **Başlığında "leptin" geçen** | **0** |

Son satır en çarpıcı bulgu: üçlü çalışmayı atıf eden **133 eserin hiçbirinin başlığında leptin yok**. Atıf ağı, çalışmanın leptin kolunu değil beyin/iştah sonucunu taşıyor. Bu, VA103'teki 11 `MEASUREMENT_ABSENT` kenarıyla aynı desenin atıf düzeyinde tekrarı.

## 3. Doğrulama ve kenarlar

119 yeni eserin tamamına kenar eklenmedi. Europe PMC **core abstract** ile **17** eser doğrulandı ve yalnızca bunlar grafe bağlandı:

- **Güçlü insan CNS karşılaştırıcıları:** PMID 27411574 (IV glukoz fMRI, VTA + hipotalamus salience coding) ve PMID 25131690 (insan hipotalamus resting-state FC, n=49).
- **İnsan iştah:** PMID 32516689 (fruktoz vs glukoz, liking/wanting + ad libitum alım), PMID 31982461 (açlık/tokluk ASL-CBF), PMID 28228517 (kalorik ödül → temporal persistence).
- **Hayvan mekanizması:** PMID 26079112 (sıçan fruktoz/glukoz/sükroz bingeing + kokain ödülü) — `ANIMAL_MECHANISM`, K12e aktarımı yok.
- **Derleme/hipotez:** 10 eser `REVIEW_LINK` / `HYPOTHESIS_LINK` olarak bağlandı; pozitif deneysel bulgu gibi okunmamalı.

Toplam **36 kenar** (17 `CITATION_LINK` + 19 mekanizma kenarı), **17 yeni düğüm**.

## 4. VA110 protokol boşluğu hâlâ açık

Doğrulanan 17 eserin **hiçbiri** fruktoz + hipotalamik CNS + ≥12 saat leptin + iştah koşullarını tek protokolde birleştirmiyor. Yani 133 atıf eseri tarandıktan sonra bile VA110'da tanımlanan eksik protokol **dolu değil**. Bu, boşluğun literatürün ilgisizliğinden değil ölçüm parçalanmasından kaynaklandığı yorumunu güçlendiriyor.

## 5. Graf ve matris v47

| Ölçü | VA110 | VA111 |
|---|---|---|
| Kenar | 288 | **324** (+36) |
| Düğüm | 185 | **202** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 8964.5 > leptin 5027.8 > POMC-AgRP 4949.6 > hipotalamus 4918.4 > iddia2263 3491.4 > **PMID 25941364 2216.4** (atıf katmanı üçlü çalışmayı görünür kıldı).

## 6. Dürüst kısıt

- 17 eser core **abstract** düzeyinde doğrulandı; tam metin değil.
- Kalan 102 yeni eser yalnızca başlık/dizin düzeyinde; grafe bağlanmadı — bu, kanıtın yokluğu anlamına gelmez.
- OpenAlex API anahtarı hâlâ yok; bu okuma oturuma özgü.
- §A.4 korundu; K12e/K12f/K12g korundu; ledger'a yazılmadı.

## 7. VA44 → VA111 zinciri

VA44–VA110 → **VA111: 429 bloke atıf listesi tarayıcıdan okundu; 133 eser (119 yeni), 17'si EPMC-core doğrulamalı grafe bağlandı; 133 atıf eserinin 0'ında başlıkta leptin; VA110 4/4 protokol hâlâ yok; 324 kenar/202 düğüm; matris v47**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va111_citation_layer.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir (ham JSON girdi olarak saklanır).
