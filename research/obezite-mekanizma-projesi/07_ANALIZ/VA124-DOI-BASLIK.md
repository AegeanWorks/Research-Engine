# VA124 — PMID'siz eserlerin DOI/başlık denemesi; 1 çözüldü, 53'ü erişim sınırı; matris v60

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; kimlik doğrulaması içerik doğrulaması değil.

## 1. Deneme

VA111'deki 133 atıf eserinin **54'ü PMID'sizdi** (45'i DOI'lu, hiçbirinde PMCID yok). Bu tur:

- EPMC DOI araması (`DOI:"..."`) 45 DOI'dan **1'ini** çözdü.
- Crossref, örnek 3 DOI için **kimlik doğruladı** (başlık + yıl + yayın tipi): bunlar gerçek yayınlar — uydurma kayıt değil.
- Ancak EPMC'de PMID/PMCID olmadığı için **içerik doğrulanamıyor**; 53 eser erişim sınırında kalıyor.

Bu ayrım önemli: "doğrulanamadı" burada "yayın yok" anlamına **gelmez**; Crossref tam tersini gösteriyor.

## 2. Çözülen tek eser: falsifiye edilebilir bir preprint

**DOI 10.32388/r2nfg9** — "The KHK–Polyol Axis as a Convergent Energetic Bottleneck in Chronic Disease Persistence" (2026, kaynak PPR).

Özeti açıkça `CLAIM/HYPOTHESIS` diyor: KHK aracılı fruktoz fosforilasyonu ATP/Pi'yi tüketiyor, AMP deaminaz yoluyla adenin nükleotitleri ürik aside gidiyor, hipotalamik düğümler düşük enerjili "Cell Danger Response" durumuna geçiyor. En değerli yanı: **kendi falsifikasyon koşulunu yazması** — "KHK eksik insan fenotipinde (Essential Fructosuria) aynı metabolik stres altında bozulma sürmeye devam ederse model yanlış."

Bu nedenle grafe `PREPRINT_MECHANISM` kenarıyla bağlandı (kanıt değil, hipotez): `mek:KHK`, `mek:poliyol_yolu`, `mek:ürik_asit`, `mek:hipotalamus`, `iplik:A_purinergik_ATP_adenozin`. Son kenar, VA108'deki purinerjik ATP/adenozin ipliğini bu hipotezin öngörüsüyle ilişkilendiriyor — yine hipotez düzeyinde.

## 3. Merkezîlikte yeni bir salınım

| Düğüm | VA123 | VA124 |
|---|---|---|
| fruktoz | 22783.7 | 22669.9 |
| **hipotalamus** | 8648.3 | **8913.1** ↑ |
| leptin | 8794.8 | 8802.0 |

Hipotalamus, preprint'in 5 kenarından birini alınca yeniden leptini geçti. VA116'da leptin'i geçmesi, VA118'de geri düşmesi, şimdi tekrar geçmesi — **centrality bu grafikte eklendiğin kenar seçimine çok duyarlı**. Bu, VA116'da kaydedilen "kapsam duyarlılığı" bulgusunun doğrudan bir örneği; biyolojik bir sonuç olarak okunmamalı.

## 4. Graf ve matris v60

| Ölçü | VA123 | VA124 |
|---|---|---|
| Kenar | 513 | **518** (+5) |
| Düğüm | 293 | **294** |
| Bileşen | 1 | 1 (korundu) |

## 5. Dürüst kısıt

- 53 eserin içeriği doğrulanamadı; bu, atıf katmanının nihai kapsam sınırı.
- Preprint bağımsız gözden geçirilmemiş; `PREPRINT_MECHANISM` olarak işaretli.
- Crossref kimlik doğrulaması başlık/yıl/tip ile sınırlı; öz veya tam metin değil.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA124 zinciri

VA44–VA123 → **VA124: PMID'siz 54 eserin 1'i DOI ile çözüldü (falsifiye edilebilir KHK-poliyol preprint), 3'ü Crossref kimlik doğrulaması, 53'ü erişim sınırında; 518 kenar/294 düğüm; matris v60**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va124_doi_title.py
```

Ledger'a yazmaz; 6 çıktıyı deterministik olarak yeniden üretir (VA111 ham JSON'u girdi olarak saklanır).
