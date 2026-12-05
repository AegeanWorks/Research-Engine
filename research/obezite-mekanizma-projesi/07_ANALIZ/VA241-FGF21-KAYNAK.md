# VA241 — FGF21 kaynakça çeşitlendi (4. tur); matris v177

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; insan null sonucu, ters-yön nedensellik ve makrobesin etkileşimi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA240-kanonik-v165.csv dosyasından sıfırdan yeniden hesaplandı. 19 kaynaklı en düşük mek grubunda **FGF21** (26 kenar) vardı; hedef FGF21 seçildi (son doğrudan hedef VA226). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va241.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **38178259** (2024, J Physiol Anthropol) | İnsan, crossover + 2 haftalık RCT | Tek fruktoz yükü plazma FGF21'i 2 saatte yükseltti **ama** soğukla uyarılan BAT termogenezini aktifleştirmedi; 2 haftalık günlük fruktoz da BAT aktivitesini değiştirmedi. |
| **40445899** (2025, Am J Physiol Endocrinol Metab) | Fare, HFHSD + OXT-Klb cKO | HFHSD FGF21 hipersekresyonu yaptı ama rekombinant FGF21'in PVN oksitosin nöronlarını aktive etmesi zayıfladı; OXT'e özgü reseptör delesyonu şeker tercih/iştahını artırdı, yağı değil; HFHSD'de kilo artışı. |
| **37729024** (2023, Am J Physiol Endocrinol Metab) | İnsan crossover, n=203 | Sükroz içeceği postprandiyal FGF21 iAUC'sini yükseltti (484±127); sükroz+protein bastırdı (−35±49); sükroz+yağ farklı değil. |

Sonuç: farklı kaynak **19 → 22**; 7 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `food intake+no effect`, `sugar+not`, `resistance+obesity`, `appetite+inconsistent`.
- `resistance+obesity` havuzunda **41287584** (eksogen FGF21'e seçici direnç, tüm-beyin haritalama) ve `appetite+inconsistent` havuzunda **43039447** (24 RCT'lik sistematik derleme: insan iştah kanıtı sınırlı ve tutarsız) çıktı. İkisi de kayıt olarak incelendi; 38178259'nin insan null sonucuyla aynı belirsizlik kategorisini doğruluyor, ayrı kenar üretilmedi.
- `food intake+no effect` havuzunda 40167255 (GFRAL delesyonu dişi farelerde FGF21'in kilo düşürücü etkisini köreltti) çıktı; seçilen üç kayıtla aynı 'FGF21 her zaman etkili değil' katmanı, tekrar edilmedi.

## 4. Belirsizlik kataloğu

- **İnsan null:** 38178259 FGF21 yükseliyor ama beklenen aşağı akış etkisi (BAT termogenezi) yok → `EVIDENCE_LINK` + `MEASUREMENT_ABSENT` aynı kaynaktan. Önceki null'lar ölçüm (VA236), reseptör (VA237), genetik etkileşim (VA239) düzeyindeydi; bu tur **aşağı akış fizyoloji** düzeyinde.
- **Ters yön nedensellik:** 40445899 obezitenin FGF21-OXT sistemini bozduğunu, bozukluğun da şeker iştahını artırdığını gösteriyor. 'FGF21 şeker iştahını baskılar' cümlesi artık 'sistem sağlam olduğunda' koşulunu taşıyor (`PARTIAL_MEASUREMENT`). Aynı kayıt iştah düğümüne de yazdı.
- **K12g:** 37729024 sükroz ölçtü, fruktoz değil; ayrıca iştah ölçmedi. `PARTIAL_MEASUREMENT` ile sınırlandırıldı; 'protein FGF21'i bastırır' bulgusu fruktoza aktarılmadı.
- **Beşli açık:** insan + hipotalamus + FGF21 + fruktoz + iştah/leptin hiçbir kayıtta bir arada yok; iki insan çalışması olsa da hipotalamus ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — karşı-yön/null | **Tuttu** (38178259 null; 40445899 ters yön; 43039447 tutarsızlık) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — periferik/korelasyon adayları | **Tuttu** (insan kohortları, karaciğer/BAT; korelasyon nedensellik sanılmadı) |
| En çok yanlış çıkması beklenen Ö1 | Tuttu; literatür tükenmedi |
| Taban-oran (%25) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü seçildi → temkinli tahmin |

## 6. Dürüst kısıt

İnsan çalışmalarında hipotalamus ölçülmedi; fare çalışmasında maruziyet HFHSD (sükroz+yağ), izole fruktoz değil. §A.4 korundu; rekombinant FGF21 uygulaması kaynaklarda yapılmış deneysel müdahaledir, protokol önerisi değil. Ledger'a yazılmadı.

## 7. Graf ve matris v177

| Ölçü | VA240 | VA241 |
|---|---|---|
| Kenar | 1280 | **1287** (+7) |
| Düğüm | 702 | **705** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 113995.5 > iştah 51833.7 > hipotalamus 42173.3 > leptin 30754.8 > POMC-AgRP 20479.2 > inflamasyon 19136.5.

## 8. AIKit iç-işleyiş bulgusu

75 uygulamanın ardından rule 7'nin belirsizlik kataloğü **aşağı akışta etki yok** ve **ters yön nedensellik** ile genişledi. Bir molekülün yükselmesi ile o molekülün bilinen etkisinin gerçekleşmesi artık ayrı kenar tipleriyle temsil ediliyor; ayrıca 'X, Y'yi baskılar' hükmü 'Y'nin bozulması X'i bozar' hükmüyle yan yana durabiliyor.

## 9. VA44 → VA241 zinciri

VA44–VA240 → **VA241: FGF21 19→22 kaynağa çıkarıldı (insanda fruktoz→FGF21 var, BAT yok; obezite kaynaklı FGF21-OXT disfonksiyonu şeker iştahını artırıyor; insan sükroz+protein etkileşimi); 1287 kenar/705 düğüm; matris v177**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va241_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
