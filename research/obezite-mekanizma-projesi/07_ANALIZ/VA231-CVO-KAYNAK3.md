# VA231 — CVO kaynakça çeşitlendi (3. tur); matris v167

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; bariyersiz organlar bile kendi bariyerini kuruyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CVO` 17 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **39456189** | Fare SFO | Duyusal sirkümventriküler organ; **insulin reseptörleri** birden fazla hücre tipinde, dolaşıma doğrudan maruziyet |
| **39112471** | Fare ME/ARH | **Aggrekan difüzyon bariyeri** metabolik sinyal erişimini kapıyor; **oruç** tutunca bariyer güçleniyor |
| **35681242** | Derleme | Median eminence perivasküler makrofajları, uzun süreli HFD iltihabına adaptasyon |

Sonuç: farklı kaynak sayısı **17 → 20**; 5 kenar eklendi.

## 2. Bariyerin bariyeri

CVO'lar kan–beyin bariyerinin **olmadığı** bölgeler olarak bilinir. 39112471 tam da burada bir bariyer buluyor: oreksijenik ARH nöronlarının salgıladığı **aggrekan**, kan kaynaklı moleküllerin ARH'ye difüzyonunu sınırlıyor — üstelik bu bariyer **oruçla güçleniyor**. Yani "bariyersiz" bir organ, kendi dinamik filtresini kuruyor. `TEMPORAL_CONTEXT` olarak kaydedildi.

Aynı kayıt, **istah_davranis** düğümüne de köprü yazdı: bariyeri kuran hücreler oreksijenik nöronlar. Yerel hedef, küresel etki.

## 3. Dürüst kısıt

- 39456189 ve 39112471 fare; 35681242 derleme. İnsansal CVO verisi yok.
- 35681242 `REVIEW_LINK` olarak saklandı; birincil deney değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v167

| Ölçü | VA230 | VA231 |
|---|---|---|
| Kenar | 1220 | **1225** (+5) |
| Düğüm | 672 | **675** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 104776.9 > iştah 47568.5 > hipotalamus 39720.6 > leptin 28953.2 > POMC-AgRP 19225.0 > inflamasyon 17135.0.

## 5. AIKit iç-işleyiş bulgusu

65 uygulamanın ardından rule 7, **yapısal istisnaları** kaydediyor: CVO'lar "BBB yok" kuralının istisnası gibi görünürken, aslında başka bir filtre mekanizması (aggrekan) devrede. Graf, bu istisnayı da bir kenar tipi olarak tutuyor. Bir sonraki turda "bariyer var mı?" sorusu, "hangi bariyer, hangi enerji durumunda?" biçiminde sorulmak zorunda.

## 6. VA44 → VA231 zinciri

VA44–VA230 → **VA231: CVO 17→20 kaynağa çıkarıldı (SFO insulin reseptörleri, oruçla güçlenen aggrekan bariyeri + istah köprüsü, perivasküler makrofaj derlemesi); 1225 kenar/675 düğüm; matris v167**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va231_cvo_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
