> ## ⚠⚠⚠ SAĞLAMLIK TESTİ YAPILDI (2026-10-04) — SONUÇ BÖLÜNMÜŞ: bölge özgüllüğü GEÇTİ, alt-dönem ayrıştırması GEÇMEDİ
> Betik: [`_va23_saglamlik.py`](betik/_va23_saglamlik.py) · çıktı: [`cikti/va23_saglamlik.csv`](cikti/va23_saglamlik.csv) · testler **veri görülmeden** yazıldı (P1-P4)
>
> **Gerekçe:** VA-25'in osmolalite pillar'ı "karıştırıcı kontrolünden geçti ama sağlamlık testinden geçmedi" diye çökmüştü; VA-23 o testlerden **hiç geçmemişti.** Üstelik projenin kendi emsali vardı: **VA-22'nin seküler kolu "DXA çağ artefaktı" olduğu için geri çekilmişti.**
>
> ### ✅ GEÇTİ — bölge özgüllüğü (ve bu, bulgunun şimdiye kadarki EN GÜÇLÜ kanıtı)
> Omurga (L1-L4) ve femur **aynı tarayıcıda, aynı vizitte, aynı kişilerde** ölçülüyor. Kalibrasyon/çağ artefaktı ikisini birlikte kaydırırdı:
>
> | Bölge (eşlenik örneklem, n=17.147) | β (YIL10) | p |
> |---|---|---|
> | **Femur boynu** | **−0.01603** | **0.00015** |
> | **Omurga L1-L4** | **+0.00054** | **0.909 (DÜZ)** |
>
> **Aynı insanlarda femur düşüyor, omurga düşmüyor → küresel kalibrasyon artefaktı ELENDİ.** (Total femur da düşüyor: β=−0.00852, p=0.038.) **Öngörüm P3 ("omurga da düşecek") YANLIŞ çıktı — bulgu lehine.**
>
> ### ❌ GEÇMEDİ — alt-dönem ayrıştırması: eğim SÜREKLİ BİR TREND DEĞİL, BASAMAK
> | Alt dönem | β (YIL10) | p |
> |---|---|---|
> | 2005-2010 | −0.00684 | **0.58 (null)** |
> | 2013-2020 | **+0.01526** | **0.158 (POZİTİF, anlamsız)** |
>
> **Hiçbir homojen pencerede düşüş yok; ikinci pencerede eğim POZİTİF.** Döngü ortalamaları da basamak gösteriyor: 0.8478 → 0.8512 → 0.8459 → **0.7898** → 0.7717 (2009-2010 ile 2013-2014 arasında **~0.056'lık sıçrama**, ve arada 2011-2012 femur DXA verisi **yok**).
>
> **→ "Seküler düşüş" aslında iki ölçüm dönemi arasındaki BİR BASAMAK farkıdır, kademeli bir biyolojik drift değil.**
>
> ### ⚠ Kalan artefakt adayı: FEMUR-ÖZGÜL yazılım/protokol değişimi
> Omurga etkilenmediği için **küresel** kalibrasyon elendi; ama basamak femura özgü olduğundan **femur-özgül bir analiz yazılımı / ROI yerleşimi / pozisyonlama değişikliği** (ör. kalça ROI algoritması) açıklama olarak **ayakta.** Bu, CDC DXA dokümantasyonundan kontrol edilmeli — **yapılmadı.**
>
> ### ◐ BMI tabakası: düşüş obezlerde İKİ KAT dik
> BMI<30: β=−0.01085 (p=0.02) · **BMI≥30: β=−0.02200 (p=0.00024)**. Truncation artefaktı bunu üretmez (obezde zayıflatırdı), ama **DXA ölçüm hatası yumuşak doku kalınlığıyla artar** — yazılım değişimi gövde kalınlığına bağlı olarak farklı etki yapmış olabilir. **Biyolojik olarak ilginç, ama ayrıştırılmadı.**
>
> ### KARAR
> **VA-23'ün iddiası düşürülmelidir:** *"sabit kiloda femur KMY'si her 10 yılda %1.93 düşüyor (sürekli seküler eğilim)"* → ***"2005-2010 ile 2013-2020 ölçüm dönemleri arasında, femura ÖZGÜL (omurgada yok) ve obezlerde iki kat belirgin bir KMY farkı var; nedeni çözülmemiş — kademeli biyolojik drift olarak sunulamaz."*** Bölge özgüllüğü gerçek ve güçlü; **zaman yapısı değil.**
>
> ## ⚠⚠ ÇİFT SAYIM HATASI DÜZELTİLDİ (2026-10-03) — bkz. [DÜZELTME-2026-10-03 §B](DUZELTME-2026-10-03.md)
> Betik, 2017-2018 katılımcılarını hem "2017-2018" hem "2017-Mar2020" döngüsünde (iki farklı SEQN ile) tutuyordu — **aynı kişiler seküler analize iki ayrı zaman noktasında giriyordu**, bu yalnızca kesinliği değil eğimi de bozar. `KANONIK_SERI` filtresiyle yeniden hesaplandı ([`_va23_mukerrersiz.py`](betik/_va23_mukerrersiz.py)):
>
> | Model | Eski (çift sayımlı) | **Düzeltilmiş** |
> |---|---|---|
> | KİLO modeli | −0.0187, **−%2.27/10 yıl**, p=4×10⁻⁷, n=19.234 | **−0.0161, −%1.93/10 yıl**, p=1.5×10⁻⁴, n=17.389 |
> | + eGFR | −0.0173, **−%2.10/10 yıl**, p=3.8×10⁻⁶ | **−0.0143, −%1.72/10 yıl**, p=7.4×10⁻⁴, n=16.586 |
>
> **Seküler düşüş sağlam kalıyor** (yön ve anlamlılık korunuyor) ama ~%15-18 daha küçük, ve "p<0.0001" artık geçerli değil. Aşağıdaki metindeki −0.0187/−0.0173/−%2.26 rakamları çift sayımlıdır.
>
> ## ⚠⚠ CONFOUNDER KONTROLSÜZ + ÇOK BASAMAKLI ZİNCİR — bkz. [DÜZELTME-2026-09-25 §A.1, A.2, §B](DUZELTME-2026-09-25.md)
> eGFR (böbrek fonksiyonu) kontrol edilmeden kilo/KMY ilişkisi kuruluyor — projenin kendi VA-07 dersi ("α-klotho ilişkisi eGFR ile kayboluyor") burada uygulanmamış. "Beyin kilosunu 80 kilo sanır" gibi ara adımlar hiç ölçülmedi.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-26).** `va23_kmy_gravitostat.py`'ye eGFR eklendi. **Seküler eğilim sağlam kalıyor**: YIL10 katsayısı −0.0187 (p<0.0001) → eGFR eklenince −0.0173 (p<0.0001) — yalnızca ~%7.5 küçülme. Sabit kiloda femur KMY'nin 10 yılda azalması, popülasyonun ortalama böbrek fonksiyonundaki değişimle açıklanmıyor. **Ara adımlar (vazopressin düzeyi, beyin algısı) hâlâ ölçülmedi** — bu, seküler KMY-azalma bulgusunun kendisini güçlendiriyor ama 4 basamaklı nedensel zinciri kanıtlamıyor.

# VA-23: Gravitostat Yıkımı (Set-Point Kayması) Testi

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES DXA Kemik Taramaları (n=19,234)

## 1. Analizin Amacı
Modelimizin 5. Fazında (Set-Point Tuzağı), obezite hastalarının kilo verseler bile neden geri aldıklarını (Bozuk Set-Point) açıklayan "Gravitostat" mekanizması yer alıyordu. 
Fizyolojik kural şudur: Vücudun yük (kilo) taşıyan kemiklerinin (Femur) içindeki osteosit hücreleri vücudun ağırlığını tartar (Kilo Sensörü). Kilo artarsa kemik baskı hisseder, beyni uyarır ve iştahı keserek kişiyi zayıflatır.
Ancak hipotezimize göre; yüksek Vazopressin (V1a) ve kronik Redüktif stres kemik dokusunu "eritmektedir". Kemik eridiğinde tartı kırılır. Beyin, vücudun aslında olduğundan daha hafif olduğunu sanır ve Set-Point'i yukarı taşır (obeziteyi savunur).

Bunu test etmek için aynı kiloya (veya BMI'a) sahip insanların femur kemik yoğunluğunun (KMY) yıllar içindeki (seküler) trendini test ettik.

## 2. İstatistiksel Bulgular

### Kemik Tartısı (Gravitostat) Eriyiyor Mu?
*   **Sabit Kilo Modelinde:** 1999'dan günümüze, aynı kiloya sahip insanların Femur Kemik Mineral Yoğunluğu (KMY) her 10 yılda **-0.0187 g/cm² (Ortalamanın %2.26'sı)** oranında ERİMİŞTİR (p=0.0000).
*   **Sabit BMI Modelinde:** Sonuç aynıdır (-0.0218 g/cm², p=0.0000).

## 3. Karar ve Büyük Senteze Etkisi (2026-09-26'da hedge edildi)
**Ölçülen ve sağlam olan tek şey:** Aynı kiloya (veya BMI'a) sahip insanların Femur KMY'si, 1999'dan günümüze her 10 yılda ortalama %2.26 (eGFR kontrolünden sonra %7.5 küçülerek de olsa) anlamlı şekilde düşüyor. Bu, eGFR-kontrollü ve tekrarlanabilir bir bulgu.
**Ölçülmeyen ve spekülatif kalan kısım:** "Beyin kendini daha hafif sanır", "Set-Point'i yukarı taşır", "diyet sırasında panikler ve BMR'ı düşürür" cümleleri — vazopressin düzeyi, osteosit sinyali ve beynin gerçekten ağırlığı nasıl "algıladığı" bu analizde hiç ölçülmedi (bkz. [DUZELTME §A.2](DUZELTME-2026-09-25.md)). Bu, modelin **test edilmemiş bir yorumu**dur, KMY bulgusunun kendisinin bir uzantısı değil. "Anatomik olarak kesinleşmiştir" ifadesi geri çekildi: kesinleşen yalnızca KMY'nin düştüğüdür, bunun beyin/iştah üzerindeki varsayılan etkisi değil.
