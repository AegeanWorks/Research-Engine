# ÇALIŞMA KAYDI — Hall 2024, kilo-kaybı platosunun fizyolojisi (kantitatif model)

## KÜNYE
- **Başlık:** Physiology of the weight-loss plateau in response to diet restriction, GLP-1 receptor agonism, and bariatric surgery
- **Yazarlar / yıl / dergi:** Hall KD / 2024 / Obesity (Silver Spring) 32(6):1163–1168
- **DOI / PMID:** 10.1002/oby.24027 / PMID 38644683 (PMCID PMC11132924; 39 atıf)
- **Tam metne erişildi mi:** evet (PMC; model denklemleri + Tablo sayıları alındı; 2026-11-03 doğrulandı)
- **Supplement okundu mu:** yok (supplement yok)
- **Kayıt tarihi / kaydeden:** 2026-11-03 / T278

## SINIFLANDIRMA
- **D kodu:** D9 (deney-verisine fit edilmiş kantitatif enerji-denge modeli; grup-ortalama)
- **E kodu:** E1 · **Gerekçe:** CALERIE/DIETFITS + GLP-1RA RKÇ + RYGB kohort verilerine fit; model parametreleri deneysel
- **İlgili katman(lar):** L1 (enerji dengesi), L10 (model)
- **İlgili hipotez kartı/kartları:** S01.6 (platonun mekanik öncülü nedir?); S01.11/S01.23 (durağan-faz bağlamı); G13/G01 (G01'e mekanik zemin)
- **Rakip model bağlantısı:** — (mekanizma kaydı)

## TASARIM
- **Model sistemi:** ΔI(t) = −P(t) − k·ΔW(t); bazal k=95 kcal/gün/kg; plato ΔW = −P(∞)/(k+ε); τ = ρ/(k+ε)
- **Veri:** CALERIE yoğun (P=830, k=82, τ=91g, uzun-vade −7.8kg, plato ~12ay); DIETFITS (P0=1200→0.78×, k=101, τ=85g, −7.7kg, 12ay-içi plato); tirzepatid 10mg (P0=830→Pmax=1560, k=48, τ=162g, −23.2kg, ~24ay); semaglutid 2.4mg (P0=610→1300, k=49, τ=160g, −19.1kg, ~24ay); RYGB (P=3600, k=58, τ=147g, −47.2kg, 24ay)
- **n:** deneme-grup ortalamaları (bireysel değişkenlik modellenmedi — yazarın kendi uyarısı)
- **Süre:** 12–24 ay model penceresi
- **Birincil sonlanım:** plato zamanlaması + büyüklüğü + iştah-geri-bildirimi kazancı (k)

## VERİ
| Rejim | Uzun-vade kayıp | Plato | k (iştah kazancı) | Kaynak |
|---|---|---|---|---|
| Diyet kısıtlaması (CALERIE/DIETFITS) | −7.7/−7.8 kg | ~6–12 ay | 82–101 (≈bazal 95) | Tab + metin |
| Tirzepatid 10 mg | −23.2 kg | ~24 ay | 48 | Tab + metin |
| Semaglutid 2.4 mg | −19.1 kg | ~24 ay | 49 (ayarlı 31) | Tab + metin |
| RYGB | −47.2 kg | 24 ay | 58 | Tab + metin |
| Kazanç karşılaştırması | RYGB >3× diyet, ~2× GLP-1 | — | k≈30–60 vs 95 = **%40–70 iştah-geri-bildirimi zayıflaması** | Metin |
- **Kilit alıntı (≤25 kelime):** *"energy intake subsequently increased to eventually match energy expenditure resulting in a weight plateau"*
- **Dinamik:** başlangıçta EI'de büyük düşüş → ~üstel EI yükselişi + hızlı TEE düşüşü sonra yatay; direnç + düşük TEE çabayla eşleşince plato
- **Baz değer (K8):** grup-ortalamalar; bireysel τ dağılımı yok

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Platonun mekanik öncülü YÜKSELEN İŞTAH (geri-bildirim kazancı k): diyet platosu ~6–12 ay, farmakolojik/cerrahi plato ~24 ay; ilaç/cerrahi k'yı %40–70 zayıflatıp τ'yu uzatıyor. G01 hafiflik-sinyalinin KAYBOLMASI bu modelde EI-yükselişinin öznel karşılığı olabilir (çıkarım, K9 — iddia değil).
- **Ne göstermiyor:** Bireysel plato zamanlaması (grup-ortalama); öznel skor ↔ k eşleşmesi (ölçülmedi); GLP-1RA için EI/EE doğrulaması (veri yok — yazarın uyarısı).
- **Nedensellik etiketi (K6):** KATKILI (mekanik model; fit edilmiş) · **Gerekçe:** model deneyi öngörüyor ama bireysel nedensellik kurulmadı
- **Ters nedensellik (K7):** model-içi değil
- **İnsana çeviri mesafesi:** doğrudan insan deneme verisi

## YAZAR İDDİASI
- Plato = alımın harcamaya yetişmesi; k-zayıflaması plato süresini uzatır.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** GLP-1RA EI/EE verisi eksik (yazar açık)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** grup-ortalama fitleri; bireysel değişkenlik yok; lineer k + sabit ε varsayımı
- **İstatistik sorunları:** model-karşılaştırması, hipotez testi değil
- **Finansman / çıkar çatışması (K11):** NIH intramural; sorun değil
- **Tekrarlanabilirlik (K10):** Thomas 2014 uyum-modeli tamamlayıcı (bu turda okunmadı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** 1121 (plato = iştah-yükselişi + EE-düşüşü kapanması; zamanlamalar)
- **Bu çalışmanın zayıflattığı iddia(lar):** "plato yalnızca metabolik adaptasyondur" öncülü (iştah kolu eşit ağırlıkta)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Thomas et al. 2014 AJCN (uyum modeli)
- **Açtığı veri açığı:** VA-194 (bireysel k + öznel skor eşleşmesi; G01 §8'e girdi)
