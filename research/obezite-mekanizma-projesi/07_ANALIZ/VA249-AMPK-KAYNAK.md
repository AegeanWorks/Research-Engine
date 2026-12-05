# VA249 — AMPK kaynakça çeşitlendi (5. tur); matris v185

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; transkript/protein ayrımı, ALDOB metilasyonu ve koruyucu AMPK yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA248-kanonik-v173.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı en düşük mek grubunda **AMPK** (26 kenar) vardı; hedef AMPK seçildi (son doğrudan hedef VA233). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va249.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **39922455** (2025, Metabolism) | Mat1a-KO fare + birincil hepatosit | ALDOB R173 hipometilasyonu aktif tetrameri ve yüksek AMPK sinyalini destekliyor; **fruktoz, glukozdan bağımsız olarak** AMPK'yi baskılayıp karaciğer yağını artırdı. |
| **32492936** (2020, IJMS) | İnsan pankreas adacıkları + INS-1E | Kronik fruktoz AMPK mRNA'sını ve alt birim transkriptlerini **değiştirmedi**; protein düzeyinde fasting-benzeri AMPK aktivasyonu görüldü. |
| **43103266** (2026, Tissue Cell) | Fare, karaciğere özgü FFAR2 KO | HFF diyette FFAR2 kaybı steatozu ağırlaştırdı, AMPK fosforilasyonunu düşürdü, ER stresini artırdı; AICAR ile düzeltmeleri geri çevirdi. |

Sonuç: farklı kaynak **20 → 23**; 6 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `unchanged`, `AMPK activation+did not`, `p-AMPK+obesity`, `paradox`.
- `AMPK activation+did not` sorgusu **32492936'yı** getirdi: transkript değişmez ama protein aktif → aynı kaynaktan `EVIDENCE_LINK` + `MEASUREMENT_ABSENT`.
- `unchanged` havuzunda 43030109 (pubertal sükroz) zaten grafikte; tekrar sayılmadı.
- `paradox` havuzunda 27372863 (fruktoz AMPK hasarı) zaten grafikte; tekrar üretilmedi.
- 41525196/41775972/39403317 gibi adaylar zaten grafikteydi; üyelik kontrolü yine kritikti.

## 4. Belirsizlik kataloğu

- **Ölçüm düzeyi:** 32492936 mRNA'da etki yok, proteinde var. 'Fruktoz AMPK'yi değiştirmez' hükmü yalnızca transkript düzeyinde geçerli; bu ayrım grafikte iki kenar tipiyle tutuldu.
- **Mekanizma:** 39922455 ALDOB metilasyonunun AMPK sinyalini belirlediğini ve fruktozun bu sinyali glukozdan bağımsız baskıladığını gösterdi → `PARTIAL_MEASUREMENT` (karaciğer, genetik model).
- **Koruyucu yön:** 43103266 AMPK'yı hastalığın değil korumanın parçası olarak gösterdi (`ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT`). 'AMPK düşüşü her zaman kötüdür' cümlesi bağlama bağlı.
- **Beşli açık:** insan adacık verisi var ama pankreas; hipotalamus ve iştah/leptin ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (32492936 transkript null; 43103266 koruyucu AMPK) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — periferik adaylar | **Tuttu** (karaciğer, pankreas; merkeze aktarım yok) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 7 adayın 7'si EPMC'de doğrulandı; 4'ü zaten grafikte → üyelik kontrolü belirleyiciydi |

## 6. Dürüst kısıt

Hayvan kayıtları karaciğer, insan kaydı pankreas; hiçbiri hipotalamik AMPK ölçmedi. §A.4 korundu; AICAR deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v185

| Ölçü | VA248 | VA249 |
|---|---|---|
| Kenar | 1337 | **1343** (+6) |
| Düğüm | 726 | **729** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 118312.0 > iştah 56712.0 > hipotalamus 46354.1 > leptin 32677.3 > POMC-AgRP 21203.4 > inflamasyon 19826.5.

## 8. AIKit iç-işleyiş bulgusu

83 uygulamanın ardından rule 7, aynı molekülün üç ölçüm katmanını ayırıyor: mRNA (değişmez), protein (aktif) ve genetik bağlam (ALDOB metilasyonu). 'AMPK aktivasyonu' tek bir hüküm değil, hangi katmanda sorulduğuna bağlı bir ölçüm.

## 9. VA44 → VA249 zinciri

VA44–VA248 → **VA249: AMPK 20→23 kaynağa çıkarıldı (ALDOB metilasyonu→AMPK, insan adacıklarında transkript null/protein aktivasyonu, hepatik FFAR2 kaybında koruyucu AMPK); 1343 kenar/729 düğüm; matris v185**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va249_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
