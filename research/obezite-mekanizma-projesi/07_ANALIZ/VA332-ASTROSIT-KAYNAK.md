# VA332 — astrosit kaynakça çeşitlendi (21. tur); matris v268

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; bölgesel glikolitik özelleşme, iltihap-metabolizma ayrışması ve koruyucu reaktivite ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA331-kanonik-v256.csv dosyasından sıfırdan hesaplandı. 33-kaynak katmanında **astrosit** (43 kenar) vardı; hedef astrosit seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va332.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40708167** (2025, Glia) | Fare/insan hipotalamik vs kortikal astrosit | Hipotalamik astrositler daha glikolitik: PKM2/MCT4 yüksek, AMPK'ya bağlı laktat; glutamata **glikoliz yanıtı yok** (kortikalde var). |
| **41305664** (2025, Nutrients) | Dişi sıçan CAF vs FFD diyeti | CAF ağır metabolik sendrom, FFD orta ama **her ikisi de** nöroiltihap/sosyal eksiklik. |
| **41615759** (2026, PNAS) | Fare astrosit Rev-ERBα/β KO | Spontan STAT3 reaktivitesi **ama** α-synüklein yayılmasını azalttı. |

Sonuç: farklı kaynak **33 → 36**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Dokuz ayrı sorgu: `hypothalamic astrocyte+obesity+mice+glucose`, `astrocyte+not+food intake+KO+metabolic`, `astrocyte+leptin+hypothalamus+mice`, `astrocyte specific KO+obesity+glucose+mice`, `astrocyte lactate+food intake+hypothalamus`, `astrocyte+obesity+inflammation+KO+mice`.
- **40708167** hipotalamik astrositlerin glutamata glikolitik yanıt vermediğini kaydetti → `MEASUREMENT_ABSENT`.
- **41305664** daha hafif metabolik fenotipte de nöroiltihap olduğunu gösterdi → karşı-yön.
- **41615759** astrosit reaktivitesinin hastalığı hafiflettiğini verdi → koruyucu karşı-yön.
- 42722379, 42453293, 42985128, 42811021, 41082168, 42441404, 42392258, 41594774 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Bölgesel özelleşme:** 40708167 hipotalamusu glukoz algılama, korteksi aktiviteye bağlı enerji desteği için ayrı glikolitik programlarla çalıştı → `mek:hipotalamus`, `mek:AMPK` köprüleri.
- **İltihap ayrışması:** 41305664 nöroiltihabın metabolik şiddetten bağımsız olabileceğini gösterdi → `mek:inflamasyon` köprüsü.
- **Koruyucu reaktivite:** 41615759 STAT3 reaktivitesinin α-synüklein patolojisini sınırladığını gösterdi → `mek:inflamasyon` köprüsü; Parkinson modeli, obezite değil.
- **Beşli açık:** astrosit kültürleri/sıçan diyetleri; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (glutamat null'u; iltihap ayrışması; koruyucu reaktivite) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — hipotalamus/CNS | **Tuttu** (hipotalamik astrosit, nöroiltihap, CNS reaktivite) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/insan astrosit kültürleri ve sıçan diyet modelleri; §A.4 korundu. Genetik KO ve diyet protokolleri deneysel uygulamalardır, öneri değil; 41615759 Parkinson modelidir, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v268

| Ölçü | VA331 | VA332 |
|---|---|---|
| Kenar | 2160 | **2174** (+14) |
| Düğüm | 975 | **978** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 178141.9 > iştah 112259.0 > hipotalamus 84962.7 > leptin 47769.2 > inflamasyon 39266.9 > POMC-AgRP 30029.1.

## 8. AIKit iç-işleyiş bulgusu

165 uygulamanın ardından rule 7, astrosit'ü tek bir 'destek hücresi' anlatısından çıkarıyor: hipotalamik astrositler glukozu doğrudan algılıyor, obezite iltihabı metabolik şiddetten bağımsız seyrediyor ve STAT3 reaktivitesi nörodejenerasyonda koruyucu olabiliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA332 zinciri

VA44–VA331 → **VA332: astrosit 33→36 kaynağa çıkarıldı (bölgesel glikoliz, iltihap ayrışması, koruyucu reaktivite; hipotalamus/AMPK/iltihap köprüleri); 2174 kenar/978 düğüm; matris v268**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va332_astrosit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
