# VA276 — Poliyol yolu kaynakça çeşitlendi (5. tur); matris v212

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; koruyucu yön, doz-yanıt ve kemik/iltihap kompartmanı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA275-kanonik-v200.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **yalnızca poliyol_yolu** (31 kenar) kaldı; hedef poliyol_yolu seçildi (son doğrudan hedef VA262). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va276.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **35894077** (2022, Obesity) | Fare Akr1b3 KO / zopolrestat + HFD | AR ve senesans obez insan/fare adipose'ta arttı; genetik delesyon veya AR blokaji HFD obezitesini **azalttı**, senesans belirteçlerini düşürdü, lipolizi artırdı. |
| **42940272** (2026, Foods) | Sıçan WNIN/GR-Ob, 6 ay | AR inhibisyonu/AGE baskısı ile kilo artışı %9/%22, yağ kütlesi %8/%23 azaldı; her iki dozda dolaşan **leptin düştü**. |
| **42926079** (2026, Pharmacol Res) | Fare diyabet/OVX/iltihap kemik modelleri, epalrestat | Klinik onaylı AR inhibitörü osteoklastogenezi ve kemik kaybını baskıladı; Akr1b3/Sord susturması zıt yönlerde; oksidatif stres, Ca²⁺ salınımı ve iltihap azaldı. |

Sonuç: farklı kaynak **23 → 26**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `polyol+sorbitol+fructose`, `aldose reductase+diabetic+oxidative`, `polyol+obesity/metabolic syndrome`, `SORD+fructose+liver`, `AR inhibitor+no effect/failed`, `polyol+not+obesity`, `epalrestat+no significant`, `sorbitol+sex differences`.
- K5 havuzu **42926079** ve **42940272**'yi geri getirdi: inhibitör/AR baskısı patolojiyi azaltıyor → koruyucu yön. **35894077** aynı yönde genetik delesyon kanıtı verdi.
- `10.1101/2024.09.23.614395` baskı ÖNCESİ — elendi.
- 42511318, 40973819, 39567724, 40837338, 39891559, 42480131, 41897445, 42386885, 40040471 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Koruyucu yön:** üç kayıt da yolun baskılanmasının patolojiyi azalttığını gösteriyor → 'poliyol yolu her zaman zararlı' tek anlatısı delesyon/inhibitör kontrolleriyle destekleniyor.
- **Endojen fruktoz köprüsü:** 35894077 AR'ı ölçtü → poliyol yolunun glukozu fruktoza çevirmesi üzerinden `mek:endojen_fruktoz_yolu` düğümüne `EVIDENCE_LINK` (enzim-yol düzeyi, doğrudan fruktoz ölçümü değil).
- **Leptin köprüsü:** 42940272 dolaşan leptini ölçtü → `mek:leptin` düğümüne `EVIDENCE_LINK`.
- **İltihap köprüsü:** 42926079 iltihap/osteolitik modelde azalma ölçtü → `mek:inflamasyon` düğümüne `EVIDENCE_LINK`.
- **Beşli açık:** kompartmanlar adipose/kemik/diyabet; insan + hipotalamus + poliyol + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — koruyucu/karşı-yön | **Tuttu** (üçü de inhibisyon/delesyon ile patoloji azalması) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — diyabet/komplikasyon kompartmanı | **Tuttu** (adipose, kemik, diyabetik; merkeze aktarım yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 11 adayın 11'i EPMC'de doğrulandı; 9'u zaten grafikte, 1'i baskı öncesi nedeniyle elendi |

## 6. Dürüst kısıt

Hayvan/moleküler modeller; §A.4 korundu. Zopolrestat, fonksiyonel gida karisimi ve epalrestat kaynaklarda deneysel uygulamalardir, öneri değil. 35894077 → endojen fruktoz köprüsü enzim-yol düzeyindedir, doğrudan fruktoz ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v212

| Ölçü | VA275 | VA276 |
|---|---|---|
| Kenar | 1554 | **1563** (+9) |
| Düğüm | 807 | **810** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 137163.7 > iştah 71691.5 > hipotalamus 58429.3 > leptin 38233.0 > POMC-AgRP 25044.2 > inflamasyon 23739.3.

## 8. AIKit iç-işleyiş bulgusu

109 uygulamanın ardından rule 7, poliyol yolunu tek bir 'diyabet komplikasyonu' anlatısından çıkarıyor: AR delesyonu obeziteyi azaltıyor, AR inhibisyonu leptin ve yağı düşürüyor ve epalrestat kemikte redox/Ca²⁺ dengesini düzenliyor. Bu turdan sonra 23 kaynaklı mek düğümü kalmadı.

## 9. VA44 → VA276 zinciri

VA44–VA275 → **VA276: poliyol_yolu 23→26 kaynağa çıkarıldı (AR delesyonu/inhibisyonu koruyucu, leptin ve iltihap köprüleri, endojen fruktoz yolu bağlantısı); 1563 kenar/810 düğüm; matris v212; 23-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va276_poliyol_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
