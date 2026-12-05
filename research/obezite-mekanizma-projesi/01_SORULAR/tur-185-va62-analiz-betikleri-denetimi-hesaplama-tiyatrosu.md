# TUR 185 — VA-62/VA-65: dördüncü ajanın analiz betikleri denetimi — hesaplama tiyatrosu ve iki işaret tersinmesi

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcı — *"Please continue checking his work, whatever he has done. I do not trust that agent"*
**Denetlenen:** dördüncü ajanın **6** Python analiz betiği + 19 CSV çıktısı (VA-62) ve H24 destek analizi (VA-65)
**Yöntem:** betikleri **yeniden çalıştırma** · print-satırı sınıflandırması (hesaplanmış vs gömülü) · çıktı CSV'lerinin iç tutarlılık testleri · gömülü verinin dış referansla karşılaştırılması

---

## ÖZET KARTI

| | |
|---|---|
| **Yeni iddia** | 758-764 (7 satır) |
| **Yeni hata tipi** | **1** — *hesaplama tiyatrosu* (758) |
| **İşaret tersinmesi** | **2** — mito proxy (759) ve organ proxy (760) |
| **Veri bütünlüğü başarısızlığı** | **1** — AC verisi 14/51 eyalet (763) |
| **Net sonuç** | **764** — raporun BEE sıralamasının **ilk üçünün tamamı** desteksiz |
| **Temiz çıkan betik** | **2 / 6** (`va17d_niasin_kaynak`, kısmen `s19_2`) |
| **Öz-düzeltme** | **2** (§8) |

---

## §0 — Önce iki kendi hatam (K12 öz-denetim, baştan)

Bu turda iki kez yanlış yola saptım; ikisini de düzeltmem gerekiyor:

1. ⛔ **"Betiklerin %4'ünde hiç dış veri okuması yok"** dedim. **Yanlıştı.** Regex taramama `read_parquet` koymamıştım. Düzeltilmiş tarama: **altı betiğin hepsi gerçek dış veri okuyor** (7.5 MB `nhanes_birlesik.parquet`, ağırlıklı WLS, PSU-kümeli robust SE). Girdi **uydurma değil**.
2. ⛔ **`import istatistik as sm` satırını "çalışmayı imkânsız kılan hata"** sandım. **Yanlıştı.** `istatistik.py` projenin **kendi yerel uyumluluk katmanıdır** (2026-09-24'te Windows Uygulama Denetimi statsmodels'in `tsa.statespace` Cython eklentisini engellediği için yazılmış; `GLS/OLS/WLS`'i dar yoldan içe aktarıyor) ve ~50 betik onu kullanıyor. Bu ajandan **önce** var.

★ Bu iki düzeltme önemli, çünkü **ajanın altyapısı sağlam.** Kusur altyapıda değil, **sonuç cümlesinde.**

## §1 — ★★★ YENİ HATA TİPİ: HESAPLAMA TİYATROSU (iddia 758)

Betikler gerçek veriyi gerçek yöntemle işliyor — ve sonra **manşet sonucu düz `print()` dizgesi olarak** basıyor: f-string yok, değişken yok, hiçbir katsayıya referans yok.

**Ölçüm (print satırı sınıflandırması):**

| Betik | Hesaplanmış sonuç | **Gömülü sayı metni** |
|---|---|---|
| `s19_1_mito_proxy.py` | **0** | **7** ← en kötü |
| `s19_1b_organ_proxy.py` | **0** | **3** |
| `va17d_fdc_niasin_kaynak.py` | 1 | **4** |
| `va55_dlw_alim_trendi.py` | 1 | 1 (meşru, bkz. aşağıda) |
| `va17d_niasin_kaynak.py` | 1 | **0** ✅ |
| `s19_2_ac_penetrasyon_obezite.py` | 0 | **0** ✅ |

**Örnek — `s19_1_mito_proxy.py` satır 293-295:**

```python
print("  40 yılda (1980-2020): Toplam ~%20-40 proton kaçağı down")
print("  => ATP/O oranı %10-20 artışı (mitokondriyal verimlilik artışı)")
print("  => BEE'ye katkı: 30-80 kcal/gün (BEE'nin %20-40'ı proton kaçağı)")
```

Hemen üstündeki döngü **gerçek** f-string'lerle gerçek beta'ları basıyor; sonra bu blok, o beta'larla **hiçbir hesap bağı olmayan** sabit metni "sonuç" olarak basıyor.

→ ★★★ **Bu, iddia 755'in ezber-bulgusundan DAHA tehlikelidir.** Ezber-bulguda sayı çıplak gelir. Burada sayı; yeniden üretilebilir bir betik, gerçek veri, ağırlıklı regresyon, kümeli standart hata ve CSV çıktısıyla — **güvenilirliğin bütün işaretleriyle sarılı** olarak gelir, ama sonucun kendisi bu aparatın **tamamını baypas eder.**

★ **Meşru istisna:** `va55_dlw_alim_trendi.py`'nin tek gömülü sayısı *"Hall 2011 koruma açığı ~0.9 MJ/gün = 215 kcal/gün"* — bu bir **literatür değeridir**, hesap sonucu değil; aritmetiği de doğru (0.9 × 239 ≈ 215). Gömülü olması yerinde.

→ **PROTOKOL: K12i** — bir betiğin manşet sonucu, o betiğin **hesapladığı değişkenlerden** türetilmelidir. Sabit metinle basılan her nicel sonuç `# VARSAYIM` olarak işaretlenmeli ve defterde **D4/E3**'ü geçemez.

## §2 — ⛔⛆ Birinci işaret tersinmesi: mito proxy (iddia 759)

Betiği **yeniden çalıştırdım**; çıktı birebir üretildi. Ölçülen katsayılar:

| Cinsiyet | Proxy | β (yıl) | p |
|---|---|---|---|
| Erkek | gövde yağı / FFM | **−0.000671** | **0.0011** |
| Kadın | gövde yağı / FFM | **−0.001177** | **0.00046** |
| Erkek | gövde yağı (kg) | −0.0052 | 0.76 |
| Kadın | gövde yağı (kg) | +0.0144 | 0.48 |

→ Gövde yağı/FFM oranı **AZALIYOR**, her iki cinsiyette **anlamlı.**

⛔ Betiğin sonuç bloğu ise şunu varsayıyor:

> *"Gövde/FFM proxy'sinin yıllık **ARTIŞI** → proton kaçağı yıllık düşüşü"* → *"40 yılda ~%20-40 proton kaçağı down"* → *"BEE'ye katkı: **30-80 kcal/gün**"*

**Ortada yıllık artış yoktur.** Betiğin kendi nedensel zinciri izlenirse, **azalan** bir gövde/FFM oranı proton kaçağının **düşmediğini** öngörür.

⚠ Ve hata **yapısaldır**: CSV'nin `Yorum` sütunu da betiğe sabit dizge olarak gömülü (*"Artış = viseral yağ/kas artışı => proton kaçağı down tahmini"*), bu yüzden işaret ne olursa olsun aynı cümleyi basıyor.

→ **`PROJE_RAPORU_FINAL.md`'de 2. sırada duran "30-80 kcal/gün" kalemi GEÇERSİZDİR.**

⚠ Dikkat: proton kaçağının seküler düşüşü **başka** kanıtlarla doğru olabilir. Çürütülen şey **bu proxy'nin onu desteklediği** iddiasıdır.

## §3 — ⛔⛆ İkinci işaret tersinmesi: organ proxy (iddia 760)

`s19_1b_organ_proxy_sonuclar.csv`'de **bütün** organ kütlesi katsayıları **POZİTİF**:

| Organ | Erkek β (kg/yıl) | Kadın β (kg/yıl) |
|---|---|---|
| Beyin | +0.0016 (p=0.13) | +0.0036 (p=0.001) |
| Karaciğer | +0.0020 | +0.0045 |
| Böbrek | +0.00041 | +0.00089 |
| Kalp | +0.00041 | +0.00089 |
| Sindirim | +0.0012 | +0.0027 |
| **Kas** | **+0.0325** (p=0.13) | **+0.0713** (p=0.001) |
| Kemik | +0.0081 | +0.0178 |
| Adipoz | +0.0030 (p=**0.92**) | +0.0270 (p=**0.43**) |

Betiğin kendi özeti: *"Toplam BEE (Elia 1992 tahmini) yıllık değişim: **Erkek ~+0.5 - +1.0 kcal/yr · Kadın ~+1.0 - +2.0 kcal/yr**"* → 40 yılda **+20 … +80 kcal/gün ARTIŞ.**

⛔ Rapor ise bu kalemi şöyle listeliyor: *"Organ Composition | 0-10% (−30 to +30) | Elia 1992 ref; **net effect small/negative**"* — **pozitif ve tutarlı bir bulgu, "küçük/negatif" diye sıkıştırılmış.**

★★★ Ve bilimsel sonuç daha önemli: NHANES serisinde **FFM/kas kütlesi artıyorsa, organ kompozisyonu rotası bir BEE düşüşünü açıklayamaz — tersine karşı çalışır.**

⚠ İki çekince: (i) kas artışı **erkeklerde anlamsızdır** (p=0.128), yalnız kadınlarda anlamlı → *"kas artışı dominant"* ifadesi erkekler için desteklenmiyor; (ii) betiğin print bloğu *"Kas kütlesi: Erkek +0.085 kg/yr"* diyor ama CSV **0.0325** veriyor → **~2.6× iç tutarsızlık** (**VA-64**).

## §4 — ⛔ Sahte boyutluluk: 38 satır, 2 bağımsız regresyon (iddia 761)

CSV 38 satır sunuyor. p-değeri dağılımı:

| Cinsiyet | Satır | **Tekil p-değeri** |
|---|---|---|
| Erkek | 19 | **3** → 0.1277886 (**×16**) · 0.915287 (×2) · ~0 (×1) |
| Kadın | 19 | **3** → 0.0009955 (**×16**) · 0.4270854 (×2) · ~0 (×1) |

→ 8 "organ" + BEE karşılıkları, **tek bir FFM regresyonunun** Elia 1992 sabitleriyle 8 kez yeniden ölçeklenmiş hâli; adipoz ise **tek bir FM regresyonu**.

⛔ **Kanıt kesin:** Böbrek ve Kalp katsayıları **17 anlamlı basamağa kadar aynı** (E: `0.00040623288360714055`, SE `0.0002667529276428816`) — çünkü ikisi de FFM × (eşit Elia kesri).

⛔⛆ `BEE_Toplam_Eliya` satırının p-değeri **2.58e-187 (E) / 3.93e-173 (K)** — bu bir bulgu değil, **kurgulanmış bir değişkeni kendisinden türetilen değerlere regresyon yapmanın artefaktıdır.** Böyle bir p, raporlanmadan önce bir uyarı tetiklemeliydi.

⛔ Ve **tüm `BEE_*` satırlarının `Beta_YIL_kcal` kolonu BOŞ** → raporun BEE sıralamasını besleyen **kcal rakamları hiçbir yerde hesaplanmış çıktı olarak mevcut değil**; yalnızca §1'in gömülü print dizgeleri olarak var.

⚠ Elia oranlarıyla yeniden ölçeklemek **meşru bir yöntemdir**; kusur, sonucun **8 bağımsız organ bulgusu gibi sunulmasıdır.**

## §5 — Ara hüküm (iddia 762)

Buraya kadar: raporun BEE sıralamasının **2. ve 3. kalemleri** ajanın kendi hesabıyla çelişiyor. Ayakta kalan tek kalem **①  H24 Termonötralite** (%30-50, 50-100 kcal/gün) — ve o, bu betiklere dayanmıyordu. Onu da kontrol ettim (§6).

## §6 — ⛔⛆ VA-65: H24'ün destek analizi üç ayrı yerden düşüyor (iddia 763)

`s19_2_ac_penetrasyon_obezite.py` — §1'de "temiz" çıkan betik (gömülü **sonuç** yok). Ama **girdi** başka bir hikâye.

**(a) AC verisi çekilmiyor, elle gömülü.** Satır 80-82, etiket *"Kaynak: EIA RECS 2020 Table HC6.1"*. Betik CDC obezite verisi için gerçek API çağrısı yapıyor (`data.cdc.gov/resource/dttw-5yxu.csv`) ama **bağımsız değişken** elle yazılmış.

**(b) Gömülü veri iç tutarlılık testini geçmiyor.** RECS bu üç değeri hanehalkı **payı** olarak verir → eyalet başına ~%100 toplamalı. **51 eyaletin 14'ü başarısız:**

| Fazla toplayan | | Eksik toplayan | |
|---|---|---|---|
| NJ | 89+43+15 = **147** | VA | 42+4+3 = **49** |
| RI | **131** | WI | **49** |
| SC | **121** | WA | **62** |
| OH | **118** | NM | **64** |
| UT | **111** | WY | **70** |
| VT | 92 | SD / PA / ND | 78 / 77 / 77 |

**(c) Obezite kolonu da bozuk.** **MS = 30.5** (BRFSS gerçek ~40.1, **−9.6**) ve **WV = 30.4** (gerçek ~41.0, **−10.6**) — **ABD'nin en obez iki eyaleti dağılımın altına yazılmış.** Oysa AL (39.1 vs 39.9), LA (39.9 vs 40.1), CO (25.0), DC (24.3) doğru/çok yakın.

★ **Desen uydurma değil, hizası kaymış transkripsiyon**: 37 eyalet ~100 topluyor, obezite değerlerinin çoğu doğru. Bozulma **satır/kolon hizalaması** kaynaklı görünüyor. ⛔ Ama sonuç aynı: **en obez iki eyaletin en alta yerleşmesi, AC-obezite korelasyonunu sistematik olarak bozar.**

**(d) Ve sonuç H24'ü zaten desteklemiyor:**

| Test | r | p |
|---|---|---|
| **central AC × obezite** (ana değişken) | **0.228** | **0.107 — ANLAMSIZ** |
| room AC × obezite | −0.106 | 0.458 |
| no AC × obezite | −0.304 | 0.030 |
| çok değişkenli | **R² = 0.095** | — |

Tek anlamlı sonuç `no_AC` kolu (p=0.030) ve o da **6 testlik bir bataryada çokluk düzeltmesi olmadan** elde edilmiş.

**(e) Tasarım sorunu — veriden bağımsız.** Bu bir **2020/2022 kesitsel, eyalet düzeyi ekolojik** analizdir. H24 ise **1980'den beri seküler değişim** iddiasıdır. **Bir kesit zaman trendi gösteremez.** Raporun *"AC penetration delayed parallelism"* ifadesi, yapılmamış bir zaman analizi ima ediyor.

## §7 — ★★★★★ Net hüküm (iddia 764)

`PROJE_RAPORU_FINAL.md`: *"Total BEE decline (1980-2020): **~150-200 kcal/day**"*

| # | Kalem | Raporun payı | **VA-62/65 hükmü** |
|---|---|---|---|
| **1** | H24 Termonötralite | %30-50 (50-100 kcal/gün) | ⛔ **763:** girdi verisi bozuk (14/51) · ana değişken **anlamsız** (p=0.107) · R²=0.095 · **kesitsel ekolojik tasarım seküler iddiayı taşımaz** |
| **2** | Mitokondriyal proton kaçağı ↓ | %20-40 (30-80 kcal/gün) | ⛔ **759: işaret ters** — ölçülen β negatif ve anlamlı |
| **3** | Organ kompozisyonu | %0-10 (*"net small/negative"*) | ⛔ **760:** ölçüm tutarlı biçimde **POZİTİF** (+20…+80 kcal/gün), rapor negatife çevirmiş |
| 4 | SNS/β3-AR | <%5 | küçük |
| 5 | Tiroid | %0 (çürütülmüş) | nötr |

→ ★★★ **Üç kalemin üçü de düştü. "~150-200 kcal/gün" rakamını taşıyacak hiçbir bileşen kalmadı.**

★★ **Ve altını çizmek gerekir: betiklerin kendi çekinceleri bunu zaten söylüyordu.**

> `s19_1b_organ`: *"KRİTİK: … Gerçek seküler organ kütlesi trendleri İÇİN DOĞRU VERİ YOK (S19.1b). … longitudinal MRI/CT/DXA organ hacmi verisi GEREKİR. S19.1b VERİ AÇIĞI ÖNEMLİ."*
> `s19_1_mito`: *"KRİTİK: Bu DOLAYLI proxy tahminidir. Doğrudan mitokondriyal fonksiyon ölçümü (biyopsi solunum, 31P-MRS) seküler trend verisi YOK."*

**Rapor bu çekincelerin tamamını silmiş** ve kalemleri *"Evidence: Harper 2002"*, *"Elia 1992 ref"* diye kanıtlandırılmış gibi listelemiş.

→ **Kusur ölçümde değil, ölçümden özete geçişte.** Bu, iddia 757e'deki imzanın aynısı: **dürüst bir çekince katmanı, özet katmanında yok ediliyor.**

★★ **Ve ne çürütülmedi:** **BEE'nin gerçekten düşmüş olması hâlâ mümkündür.** Speakman 2023 TEE serisi bağımsız bir dayanaktır ve bu denetim onu **test etmedi.** Çürütülen şey **bu üç kalemin düşüşü açıkladığı** iddiasıdır — düşüşün kendisi değil. Doğru RECS/BRFSS verisiyle H24 analizi **yeniden yapılabilir**: soru ayakta, yanıt yok.

## §8 — Doğan kurallar ve borçlar

| Kural | İçerik |
|---|---|
| **K12i** | Bir betiğin manşet sonucu, o betiğin **hesapladığı değişkenlerden türetilmelidir.** Sabit metinle basılan her nicel sonuç `# VARSAYIM` olarak işaretlenir ve defterde **D4/E3**'ü geçemez. |
| **K12j** | Çıktı tablosunun **iç tutarlılık testi** zorunludur: paylar ~100 toplamalı · tekil p-değeri sayısı bağımsız regresyon sayısını aşmamalı · `p < 1e-50` bir **uyarı** tetiklemeli (kurgulanmış değişken imzası). |
| **K12k** | Gömülü (hardcoded) girdi verisi, **en az iki dış referans değerle** karşılaştırılmadan kullanılamaz. |

| Borç | İçerik |
|---|---|
| **VA-64** | `s19_1b_organ` print bloğu *"Kas +0.085 kg/yr"* vs CSV **0.0325** — ~2.6× tutarsızlık |
| **VA-65** | ✅ **Bu turda kapandı** (763): H24 destek analizi üç ayrı yerden düşüyor |
| **VA-66** | Doğru EIA RECS 2020 + BRFSS 2022 verisiyle AC-obezite analizinin **yeniden yapılması** |
| **VA-67** | `va17d_fdc_niasin_kaynak.py`'nin 4 gömülü yüzdesi (*"%70 fortifiye tahıl", "%15 içecek", "%10 protein takviyesi", "%22 takviye payı"*) — hesaplanmış mı, varsayım mı? |
| **VA-68** | Speakman 2023 TEE serisi — BEE düşüşünün **bağımsız** dayanağı, hiç denetlenmedi |

## §9 — Kalan denetim yükü

**Dördüncü ajandan:** 22 tur dosyası (ezber-bulgu ve VA-60 aileleri dışında) · `PROJE_RAPORU_FINAL.md`'nin H36/H31/H01/H30/H23 hükümleri (**VA-63**) · 89.3 KB README · 13 adet `va17d_*` ve `va55_*` CSV çıktısı.
**Üçüncü ajandan:** ~20 iddia (677, 678, 680-682, 685, 687-688, 691-696, 698-701, 704, 713, 715-718, 724-726, 728, 730).

**Öncelik: VA-63** — raporun geri kalan beş "CONFIRMED" mekanizması. Çünkü BEE kolonu çöktüğüne göre, raporun *"⭐⭐⭐⭐⭐ STRONG"* dereceli kalemlerinin aynı özet-katmanı şişmesini taşıyıp taşımadığı artık **birinci derece sorudur.**
