# VA240 — Astrosit kaynakça çeşitlendi (3. tur); matris v176

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; tek kaynak üç düğüme yazdı, koruyucu yön ve cinsiyet/kompartman sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA239-kanonik-v164.csv dosyasından sıfırdan yeniden hesaplandı. 19 kaynaklı en düşük mek grubu: **astrosit** (24 kenar), FGF21, fMRI_food_cue, GLUT5, hipotalamik_gliosis, KHK, PET, poliyol_yolu, RS_fMRI. Hedef astrosit seçildi (son doğrudan hedef VA222; mevcut katman REVIEW_LINK ağırlıklı). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va240.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **25303559** (2015, Mol Nutr Food Res) | Sıçan + astrosit kültürü | Fruktoz hipotalamik astrogliosis ve proinflamatuar sitokinleri TLR4/MyD88/NF-κB ve HDAC3 üzerinden indükledi; POMC/MC4R+ nöron azalması; betaine yolu baskıladı. |
| **29596828** (2018, BBRC) | Fare HFD + fruktozla uyarılmış astrosit kültürü | NFATc3 HFD hipotalamusunda ve fruktozlu astrositlerde arttı; NFATc3 delesyonu iltihap/apoptozu azalttı; p38/JNK aktivasyonu yanıtı geri getirdi. |
| **38199310** (2024, J Nutr Biochem) | Maternal HFD, dişi yavru | Plazma butirat, hipokampal GPR43/TFAM/PGC-1α düştü; birincil astrositlerde GPR43 ve mitokondriyal biyogenez/OCR baskılandı; FOS/butirat/HDAC4 inhibisyonu geri çevirdi. |

Sonuç: farklı kaynak **19 → 22**; 7 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `protective`, `no effect`, `unchanged`, `deletion` (astrocyte+fructose ile).
- Doğrudan `protective`/`unchanged` sorguları **0 hit** verdi — bu, literatürde astrosit-fruktoz ilişkisinin yalnızca zararlı yönde kurulduğunu gösteren bir arama sonucu; yokluk iddiası değil, sorgu kapsamı kaydı.
- `no effect` havuzunda 41508080 (diyabetik depresyon, hipokampal astrosit laktatı) çıktı ama fruktoz maruziyeti yok; seçilmedi.
- 29596828'in NFATc3 delesyonu koruyucu yönü, lehte aramanın aleyhte sorguyla çaprazlanmasıyla bulundu: delesyon iltihabı azalttı. `IN_VITRO_MECHANISM` + `PARTIAL_MEASUREMENT` yazıldı.
- 42936480 (fruktoz + hücre-tipi transkriptom) grafikte VA174'ten beri vardı; tekrar üretilmedi.

## 4. Kopru ve sınırlar

- **Tek kaynak, üç düğüm:** 25303559 hipotalamik astrogliosis ölçtü (`mek:astrosit`), aynı hayvanlarda POMC/MC4R+ nöron azalması (`mek:POMC-AgRP`) ve TLR4/NF-κB sitokinleri (`mek:inflamasyon`) ölçtü. Tek bağlam, üç kenar; bir düğümün potansiyel nedeni başka bir düğümde sonlanım olarak görünüyor.
- **Koruyucu yön:** 29596828 NFATc3 delesyonu astrosit yanıtını azalttı; 'astrosit = zararlı' cümlesi bu kayıtla kırıldı. Ancak in vivo maruziyet HFD, fruktoz yalnızca in vitro → `PARTIAL_MEASUREMENT` (K12g).
- **Kompartman:** 38199310 hipokampus, dişi yavrular; hipotalamus/leptin/iştah ölçülmedi. `mek:bagirsak_beyin_ekseni` köprüsü ölçülmüş butirat/disbiyoz üzerinden yazıldı.
- **Beşli açık:** insan + hipotalamus + astrosit + fruktoz + iştah/leptin hiçbir kayıtta bir arada değil; insan astrosit araması glioma/eski kültür çalışmalarını getirdi, merkezi kanıt değil.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — insan veya koruyucu/karşı-yön | **Kısmen**: insan çıkmadı, koruyucu yön çıktı (NFATc3 delesyonu) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — kompartman dışı adaylar | **Tuttu** (hipokampus ve astrosit kültürü; hipotalamus yalnızca 25303559/29596828'de) |
| En çok yanlış çıkması beklenen Ö2 | Kısmen tutmadı: koruyucu yön vardı, insan yoktu |
| Taban-oran (%25) | 7 adayın 7'si EPMC'de doğrulandı; biri zaten grafikte → üyeliği kontrolü yine kritikti |

## 6. Dürüst kısıt

Üç kayıt da hayvan/hücre kültürü; birinde in vivo maruziyet HFD, birinde hipokampus. §A.4 korundu; betaine/FOS/butirat/HDAC4 inhibisyonu kaynaklarda uygulanan deneysel müdahalelerdir, proje önerisi değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v176

| Ölçü | VA239 | VA240 |
|---|---|---|
| Kenar | 1273 | **1280** (+7) |
| Düğüm | 699 | **702** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 113047.7 > iştah 50959.0 > hipotalamus 42038.6 > leptin 30658.0 > POMC-AgRP 20392.5 > inflamasyon 19065.6.

## 8. AIKit iç-işleyiş bulgusu

74 uygulamanın ardından rule 7, tek bir kaydın birden fazla düğüme yazdığı durumlarda 'kaç kaynak?' sorusunun yetersizliğini bir kez daha gösterdi: astrosit 3 kaynak arttı ama graf 7 kenar arttı, çünkü 25303559 POMC-AgRP ve inflamasyon düğümlerine de yazdı. Kaynak sayısı, kenar sayısı ve kapsam ayrı ölçüler.

## 9. VA44 → VA240 zinciri

VA44–VA239 → **VA240: astrosit 19→22 kaynağa çıkarıldı (hipotalamik fruktoz astrogliosis→POMC/iltihap köprüleri, NFATc3 koruyucu delesyon, dişi yavru hipokampusunda butirat/HDAC4); 1280 kenar/702 düğüm; matris v176**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va240_astrosit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
