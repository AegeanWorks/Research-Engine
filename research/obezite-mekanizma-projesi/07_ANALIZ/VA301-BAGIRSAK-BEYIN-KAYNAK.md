# VA301 — Bağırsak–beyin ekseni kaynakça çeşitlendi (4. tur); matris v237

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; vagal bağımsızlık, yanlaşmalı vagal rol ve insan virom katmanı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA300-kanonik-v225.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **bağırsak–beyin ekseni** (35 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA252). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va301.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42155998** (2026, Br J Pharmacol) | DIO fare, periferik CB1 antagonistleri | Yeme baskılandı, NTS/AP/PBN ve ARC/PVH aktive oldu; **subdiafragmatik vagotomi beyin sapı aktivasyonunu sildi ama hipotalamusu/iştahı etkilemedi**; CCK/GLP-1 antagonistleri de etkilemedi. |
| **42866261** (2026, iScience) | Fare vagal Oxtr nöronları | **Sol** vagotomi yeme baskılanmasını, **sağ** vagotomi anksiyete/sosyalliği ortadan kaldırdı → yanlaşmalı rol. |
| **42912803** (2026, Gut Microbes) | İnsan Obez+T2D FMT RCT | Virom değişimi LDL yanıtını %84.8 ile ayırt etti; donor viral kolonizasyonu FMT'de %58-65, sham'da %5.6. |

Sonuç: farklı kaynak **28 → 31**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `gut-brain axis+obesity`, `microbiota-gut-brain+appetite`, `vagus+gut-brain+metabolic`, `FMT+obesity+randomized`, `vagotomy+food intake+obesity`, `microbiota depletion+antibiotics+appetite`, `microbiota+vagal+eating mice`.
- **42155998** vagal kesinin metabolik faydayı ortadan kaldırmadığını gösterdi → `MEASUREMENT_ABSENT`.
- **42866261** vagal etkilerin yana göre ayrıştığını kaydetti → karşı-yön/yanlaşma.
- 42942979 zaten grafikte; çok sayıda derleme birincil olmadığı için elendi.
- 42620154 (stres FMT'de hipokampal değişimin transfer edilmemesi) null kaydı 3-kaynak sınırı nedeniyle eklenmedi.

## 4. Kopru ve sınırlar

- **Vagal bağımsızlık:** 42155998 periferik CB1 baskısının hipotalamik devreleri vagus olmadan da işe aldığını gösterdi → `mek:hipotalamus`, `mek:CVO`, `mek:istah_davranis` köprüleri; 'bağırsak–beyin = vagus' anlatısı koşullandı.
- **Yanlaşma:** 42866261 aynı vagal reseptör popülasyonunun solunda yeme, sağında duygusal davranışı kontrol ettiğini gösterdi → `mek:hipotalamus`, `mek:istah_davranis` köprüleri.
- **İnsan viromu:** 42912803 FMT yanıtının bakteriyom kadar viromla da öngörülebildiğini kaydetti → ekolojik katman; `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan FMT viromu ve fare vagal devreleri; fruktoz + leptin + hipotalamus aynı kayıtta yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (vagal bağımsızlık; yanlaşmalı rol) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin ölçümü yok) |
| Ö4 — mikrobiyota/vagus/klinik | **Tuttu** (üçü de bu kompartmanlarda) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 11 adayın 11'i EPMC'de doğrulandı; 1'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare vagal/CB1 modelleri ve insan FMT RCT'si; §A.4 korundu. JD5037/AM6545 ve vagotomi deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v237

| Ölçü | VA300 | VA301 |
|---|---|---|
| Kenar | 1816 | **1828** (+12) |
| Düğüm | 882 | **885** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 154420.6 > iştah 88502.7 > hipotalamus 71163.0 > leptin 42855.1 > inflamasyon 29937.8 > POMC-AgRP 27193.9.

## 8. AIKit iç-işleyiş bulgusu

134 uygulamanın ardından rule 7, bağırsak–beyin eksenini tek bir 'vagus yolu' anlatısından çıkarıyor: metabolik fayda vagus olmadan da sürebiliyor, aynı vagal sinyaller yana göre yeme ya da duygusal davranışı kontrol ediyor ve insan FMT yanıtı viromla da öngörülüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA301 zinciri

VA44–VA300 → **VA301: bağırsak–beyin ekseni 28→31 kaynağa çıkarıldı (vagal bağımsızlık, yanlaşmalı Oxtr kontrolü, insan virom katmanı; hipotalamus/CVO/iştah köprüleri); 1828 kenar/885 düğüm; matris v237**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va301_bagirsak_beyin_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
