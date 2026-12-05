> ## ⚠ Bu betik önceden hiç çalışmıyordu — bkz. [INDEX §6n](../INDEX.md)
> Orijinal `va38_tiroid_sentezi.py`, ana birleşik veri setinde bulunmayan `LBXSNASI` (serum sodyumu) sütununu doğrudan okumaya çalışıyordu ve `KeyError` ile çöküyordu — bu yüzden hiç sonuç üretmemiş, hiç raporlanmamıştı. 2026-09-26'da VA-25/27'deki BIOPRO birleştirme yöntemiyle düzeltildi ve eGFR kontrolü eklendi.

# VA-38: Tiroid, Redüktif Stres, Osmolalite ve Visseral Yağ — Birleşik Test

**Durum:** 🔍 Test Edildi, Ana Hipotezler Desteklenmedi/Ters Çıktı
**Tarih:** 2026-09-26
**Kullanılan Veri:** NHANES 2007-2012 (Tiroid Profili kısıtı; TEST 1 n=3.463, TEST 2/3 n=864 — DXA+Tiroid kesişimi küçük)

## 1. Analizin Amacı
VA-20a, 1988-2012 arası Serbest T3/T4 oranının (deiyodinaz aktivitesi) seküler olarak çöktüğünü bulmuş ve bunu iki olası mekanizmaya bağlamıştı: (1) Redüktif Stres (yüksek NADH/GGT, T4→T3 dönüşümünü durdurur), (2) Osmotik Kilit (yüksek sodyum, metabolizmayı su tutmak için yavaşlatır). VA-38 bu iki mekanizmayı aynı modelde doğrudan test eder ve ayrıca deiyodinaz çöküşünün visseral/subkütan yağlanmayı tetikleyip tetiklemediğine bakar.

Modeller:
- TEST 1: `Deiyodinaz (FT3/FT4) ~ LOG_GGT + Sodyum + BMI + Yaş + Kadın` (+ eGFR kontrollü versiyon)
- TEST 2: `Visseral Yağ ~ Deiyodinaz + Subkütan Yağ + BMI + Yaş + Kadın`
- TEST 3: `Subkütan Yağ ~ Deiyodinaz + BMI + Yaş + Kadın`

## 2. İstatistiksel Bulgular

### TEST 1 — Redüktif Stres ve Sodyum, Deiyodinaz'ı Bozar mı? (n=3.463)

| Değişken | Katsayı (eGFR'siz) | p | Katsayı (eGFR'li) | p |
|---|---|---|---|---|
| LOG_GGT | **+0.1828** | **<0.0001** | +0.1806 | <0.0001 |
| Sodyum (LBXSNASI) | +0.0180 | 0.127 | +0.0196 | 0.100 |
| BMI | +0.0080 | 0.006 | +0.0088 | 0.002 |
| eGFR | — | — | +0.0042 | 0.001 |

### TEST 2 — Deiyodinaz Çöküşü Visseral Yağı Artırır mı? (n=864)
Deiyodinaz katsayısı +16.78, p=0.127 (anlamsız).

### TEST 3 — Deiyodinaz Çöküşü Subkütan Yağı Artırır mı? (n=864)
Deiyodinaz katsayısı −23.58, p=0.254 (anlamsız).

## 3. Yorum (K13 öngörümle karşılaştırma)

**Öngörmüştüm:** VA-35'teki (sodyum→FT3, n=3.115) zayıf/anlamsız sonuca benzer şekilde, burada da GGT ve sodyumun deiyodinaz üzerindeki etkisinin zayıf/anlamsız çıkmasını bekliyordum.

**Gerçekleşen, kısmen öngörümün tersi:**
- **Sodyum → Deiyodinaz:** Öngörüldüğü gibi anlamsız (p=0.10-0.13) — VA-35 ile tutarlı, "osmotik kilit" mekanizması burada da desteklenmiyor.
- **GGT (Redüktif Stres) → Deiyodinaz:** **Öngörümün tersine, GÜÇLÜ ve anlamlı** (p<0.0001) — ama **yön de hipotezin tersi**: GGT arttıkça deiyodinaz aktivitesi (FT3/FT4) **DÜŞMÜYOR, YÜKSELİYOR**. Orijinal VA-20a/VA-38 anlatısı "redüktif stres deiyodinazı durdurur" derken, veri "GGT yüksek olanlarda FT3/T4 oranı daha yüksek" gösteriyor — modelin öngördüğünün tam tersi. eGFR eklenince neredeyse hiç değişmiyor (0.1828→0.1806), yani bu bir böbrek-fonksiyonu karışıklığı değil.
- **Deiyodinaz → Visseral/Subkütan Yağ:** Her ikisi de anlamsız (p=0.127, p=0.254) — "deiyodinaz çöküşü visseral yağlanmayı tetikler" zincirinin son halkası da desteklenmiyor.

**Sonuç:** VA-38, VA-20a'nın önerdiği **iki mekanizmayı da (redüktif stres, osmotik kilit) desteklemiyor** — biri null (sodyum), diğeri anlamlı ama ters yönde (GGT). Bu, VA-20a'nın ham seküler bulgusunu (FT3/T4 oranının 1988-2012 arası düştüğünü) çürütmez, ama o düşüşün *nedeni* olarak önerilen iki mekanizma da bu kesitsel test ile desteklenemedi. GGT'nin burada pozitif çıkması, [VA-34](VA34-RAPOR.md) ve [VA-37](VA37-RAPOR.md)'de de görülen bir örüntüyle uyumlu: GGT tek-yönlü bir "redüktif stres" göstergesi olarak davranmıyor, daha karmaşık/çok-nedenli bir hepatik-metabolik belirteç gibi davranıyor.

**Metodolojik not:** TEST 2/3'ün örneklemi (n=864) hem tiroid profili hem DXA taramasının aynı bireyde bulunmasını gerektirdiği için küçük — bu iki testin null sonucu, güç yetersizliğinden de kaynaklanabilir, kesin bir çürütme olarak okunmamalı.

**Büyük Sentez'e etkisi:** [two-axis-synthesis.tex](../06_MAKALELER/two-axis-synthesis.tex)'te kaynak olarak **kullanılmadı**. Makale VA-20a'nın ham trend bulgusunu mekanizma iddiası olmadan kullanıyor; bu analiz o kullanımı etkilemiyor, ama gelecekte "redüktif stres BMR'ı tiroid üzerinden çökertir" biçiminde bir nedensel iddia yazılırsa bu dosyaya (ve VA-35'e) bakılmalı — ikisi de böyle bir iddiayı desteklemiyor.
