# VA260 — Tanycit kaynakça çeşitlendi (4. tur); matris v196

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; leptın null'u, transsitoz koprusu ve glial röle ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA259-kanonik-v184.csv dosyasından sıfırdan hesaplandı. 21 kaynaklı kalan mek grubunda **tanycit** (30 kenar) vardı; hedef tanycit seçildi (son doğrudan hedef VA235). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va260.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **32173924** (2020, Glia) | Fare, tanycit ablasyonu | BOS–hipotalamus bariyeri geçirgenleşti **ama** kan–hipotalamus bariyeri ve leptın-pSTAT3 değişmedi; erkeklerde visseral yağ/insülin direnci arttı, kilo ve yeme alımı aynı kaldı. |
| **39047908** (2024, Mol Metab) | Fare, transsitoz engeli | Leptın MBH'ye taşınamadı; **normal kiloda** santral obezite, yeme/abdominal yağ artışı, glukoz intoleransı ve uzamsal bellek bozulması. |
| **41945430** (2026, PNAS) | Fare hipotalamik kesit/kültür | Tanycit laktatı astrosit HCAR1'i aktive edip glutamat salımını ve POMC nöron uyarılabilirliğini artırdı; siRNA ve hemikanal inhibitörü ile bloke oldu. |

Sonuç: farklı kaynak **21 → 24**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `ablation+leptin+not`, `transcytosis+food intake`, `HCAR1+tanycyte+POMC`, `tanycyte+fructose`.
- `ablation+leptin+not` havuzunda **32173924** çıktı: leptın sinyali değişmedi → `MEASUREMENT_ABSENT` (leptın düğümüne).
- `tanycyte+fructose` yalnızca 35807744 ve 27036089 sonuçlarını verdi; ikisi zaten grafikte → insan tanycit+fruktoz boşluğu korundu.
- 41945430 doğrudan glial röle mekanizmasını getirdi; üç ayrı köprü yazıldı.

## 4. Kopru ve sınırlar

- **Üç komşu:** 32173924 → `mek:hipotalamus`; 39047908 → `mek:istah_davranis`; 41945430 → `mek:POMC-AgRP` ve `mek:astrosit`. Tanycit düğümü tek turda dört düğüme yazdı.
- **Null'un anlamı:** 32173924 tanycit ablasyonunda leptın pSTAT3'ü değiştirmedi. 'Tanycit leptın sinyalini zorunlu taşır' hükmü bu modelde desteklenmiyor; buna karşı 39047908 transsitoz engeli leptın taşınmasını bloke etti. İki sonuç farklı müdahaleleri ölçüyor, birbirini geçersiz kılmaz.
- **Beşli açık:** üçü de hayvan; insan + hipotalamus + tanycit + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (32173924 leptın-pSTAT3 null; 39047908 normal kiloda obezite) |
| Ö3 — beşli açık | **Tuttu** (insan tanycit+fruktoz 0 yeni kayıt) |
| Ö4 — hayvan kompartmanı | **Tuttu** (MBH/ARC/PVH; merkezi kompartman korundu) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Hayvan müdahale modelleri; fruktoz maruziyeti yok. §A.4 korundu; botulinum toksini/AAV deneysel araçlardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v196

| Ölçü | VA259 | VA260 |
|---|---|---|
| Kenar | 1418 | **1428** (+10) |
| Düğüm | 759 | **762** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 125930.0 > iştah 62397.5 > hipotalamus 53371.4 > leptin 35030.1 > POMC-AgRP 23357.2 > inflamasyon 20449.8.

## 8. AIKit iç-işleyiş bulgusu

93 uygulamanın ardından rule 7, aynı hücre tipine yönelik iki farklı müdahalenin zıt sonuç verdiğini kaydediyor: ablasyonda leptın pSTAT3 korunuyor, transsitoz engelinde leptın taşınması bozuluyor. Müdahale tipi, sonlanımın anlamını belirliyor; tek bir 'tanycit leptını taşır' cümlesi yeterli değil.

## 9. VA44 → VA260 zinciri

VA44–VA259 → **VA260: tanycit 21→24 kaynağa çıkarıldı (leptın-pSTAT3 null, transsitoz engelinde santral obezite, laktat–HCAR1–POMC glial rölesi); 1428 kenar/762 düğüm; matris v196**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va260_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
