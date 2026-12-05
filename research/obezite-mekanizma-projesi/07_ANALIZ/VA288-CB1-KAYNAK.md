# VA288 — CB1 kaynakça çeşitlendi (6. tur); matris v224

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; merkezi bağımlılık, adiponektin ayrımı ve kombine maruziyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA287-kanonik-v212.csv dosyasından sıfırdan hesaplandı. 26-kaynak katmanında **CB1** (40 kenar) vardı; hedef CB1 seçildi (son doğrudan hedef VA258). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va288.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **21799481** (2011, Obesity) | Fare CNS-spesifik CB1 KD | Kilo/yag/besleme verimliligi azaldi, insulin/leptin dustu, adiponektin artti; **rimonabant etkisi belirgin azaldi**. |
| **34754376** (2021, World J Diabetes) | Fare CB1-/- ve çift KO | Kilo/yag azaldi, enerji harcamasi/BAT termogenezi artti **ama gida alimi degismedi**; adiponektin enflamasyonu aracilar, metabolizmayi degil. |
| **31634502** (2020, Neurosci Lett) | Fare hipotalamik çekirdekler | CB1R ark/PVN/lateral çekirdeklerde yaygin; **yalnız HFD+nikotin kombinasyonu** artirdi, tekli maruziyet etkilemedi. |

Sonuç: farklı kaynak **26 → 29**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `CB1 receptor+obesity+lipid 2024-2026`, `cannabinoid receptor 1+HFD+hypothalamus`, `CB1+KO+food intake`, `endocannabinoid+fructose+steatosis`.
- **21799481** merkezi CB1 knockdown sonrası rimonabant etkisinin azaldığını gösterdi → `MEASUREMENT_ABSENT`.
- **34754376** CB1-null farelerde gida alımının değişmediğini kaydetti → `MEASUREMENT_ABSENT`; esterkil etki adiponektin'den bağımsız.
- **31634502** tek başına HFD veya nikotinin CB1R'yi etkilemediğini bildirdi → `MEASUREMENT_ABSENT`.
- 39366030 ve 42004545 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Merkezi bağımlılık:** 21799481 CNS-spesifik CB1 kaybının rimonabant etkisini zayıflattığını gösterdi → 'periferik blokaj yeterli' anlatısına karşı kayıt; `mek:hipotalamus`, `mek:leptin`, `mek:istah_davranis` köprüleri.
- **Adiponektin ayrımı:** 34754376 CB1'ın enerji metabolizmasını adiponektin'den bağımsız, enflamasyonu bağımlı düzenlediğini gösterdi → `mek:inflamasyon` köprüsü; gida alımı null'u ayrı kenar tipi.
- **Kombine maruziyet:** 31634502 hipotalamik CB1R artışının yalnızca HFD+nikotin birlikteyken görüldüğünü kaydetti → `mek:hipotalamus` köprüsü.
- **Beşli açık:** fare modelleri, fruktoz verilmedi; insan + hipotalamus + CB1 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (üç kayıt da null/koşullu sonuç verdi) |
| Ö3 — beşli açık | **Tuttu** (fruktoz verilmedi) |
| Ö4 — karaciğer/adipoz/CNS | **Kısmen tuttu** (hipotalamus/adipoz ölçüldü; karaciğer bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 2'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri ve hipotalamik doku analizi; §A.4 korundu. Rimonabant, nikotin ve diyet manipülasyonları kaynaklarda deneysel koşullardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v224

| Ölçü | VA287 | VA288 |
|---|---|---|
| Kenar | 1683 | **1696** (+13) |
| Düğüm | 843 | **846** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 143776.1 > iştah 77495.8 > hipotalamus 63506.8 > leptin 41762.2 > inflamasyon 28514.6 > POMC-AgRP 26111.7.

## 8. AIKit iç-işleyiş bulgusu

121 uygulamanın ardından rule 7, CB1'i tek bir 'iştah artırıcı reseptör' anlatısından çıkarıyor: merkezi CB1 olmadan anti-obezite ilacı etkisini yitiriyor, yağ kaybı yemek azaltmadan gerçekleşebiliyor ve hipotalamik reseptör yalnızca kombine maruziyette artıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA288 zinciri

VA44–VA287 → **VA288: CB1 26→29 kaynağa çıkarıldı (merkezi CB1 bağımlılığı, adiponektin enflamasyon ayrımı, kombine maruziyet null'u; hipotalamus/leptin/iştah/iltihap köprüleri); 1696 kenar/846 düğüm; matris v224**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va288_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
