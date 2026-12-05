# ÇALIŞMA KAYDI — Breit 2025, DLW alım-dengesi hata bandı (DRIFT sekonder)

## KÜNYE
- **Başlık:** Using Time-Weighted Averages of Total Daily Energy Expenditure to Estimate Energy Intake During a Weight Loss Intervention
- **Yazarlar / yıl / dergi:** Breit MJ, Pan Z, Ostendorf DM ve ark. / 2025 / Obesity 33(11):2093–2102
- **DOI / PMID:** 10.1002/oby.70008 / PMID 40878019 (PMCID PMC12867485, açık erişim)
- **Tam metne erişildi mi:** evet (PMC açık erişim; model sayıları çıkarıldı; 2026-11-04 doğrulandı)
- **Supplement okundu mu:** evet (önyargı/duyarlılık analizleri mevcut)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T280

## SINIFLANDIRMA
- **D kodu:** D1 (RKÇ-sekonder analiz; DLW + DXA ölçümlü)
- **E kodu:** E1 · **Gerekçe:** 7-günlük DLW + DXA + tartı, 4 zaman noktası
- **İlgili katman(lar):** L1 (ölçüm-hatası)
- **İlgili hipotez kartı/kartları:** S01.11 (Ö2: gürültü bandı); G05 (durağan-faz yorumu)
- **Rakip model bağlantısı:** — (gürültü kaydı)

## TASARIM
- **Model sistemi:** DRIFT ebeveyn RKÇ (n=165 randomize); analiz n=50 (M0/M1/M6, 6-ay modeli) + n=47 (M0/M1/M6/M12, 12-ay); 18–60 yaş, BMI 27–46, ~%72 kadın
- **n:** 50 / 47
- **Süre:** 12 ay (M0/M1/M6/M12 DLW noktaları)
- **Müdahale:** günlük kısıtlama vs 4:3 aralıklı oruç (%34.3 haftalık hedef açık) + 300 dk/hafta orta PA
- **Birincil sonlanım:** zaman-ağırlıklı TDEE tahmini (2–3 nokta regresyonu) + uyum bandı

## VERİ
| Model (noktalar) | R² (iyimserlik-düzeltmeli) | Uyum sınırı (kcal/gün) | Yanlılık | Kaynak |
|---|---|---|---|---|
| M1 (M0+M6) → 6-ay ref | 0.923 | 253.7 | grup-ortalamada ns (≤5); bireysel %CR'de orantılı yanlılık (p=0.06) | Metin + Tab |
| M2 (M0+M12) → 12-ay ref | 0.911 | 274.5 | bireysel %CR'de sistematik yanlılık (p=0.02) | Metin + Tab |
| M3 (M0+M1+M12) → 12-ay ref | 0.975 | 141.8 | — | Metin + Tab |
| M4 (M0+M6+M12) → 12-ay ref | 0.982 | 121.1 | — | Metin + Tab |
- **Dağılım ölçüsü:** LoA (uyum sınırı), R²
- **Baz değer (K8):** grup-ortalama TDEE/EI/%CR farkı ≤5 kcal/gün (grup-doğru, birey-hatalı)
- **Doz–yanıt (K4):** nokta sayısı arttıkça LoA daralıyor (274→121)
- **Zaman seyri:** 12 ay; erken-TDEE gerekmiyor (M2/M4 M1'siz de çalışıyor)
- **Etki büyüklüğü:** bireysel hata bandı DLW tekrar-ölçüm gürültüsü (±150 kcal/gün) içinde/üzerinde
- **Raporlanan ama tabloda olmayan:** bu örneklemde öz-bildirim-vs-DLW farkı RAPORLANMADI (yalnızca gerekçede atıf)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** En İYİ objektif yöntemle bile bireysel enerji-açığı ±120–270 kcal/gün bandında biliniyor; "sabit açıkta durağanlık" iddiasının ölçüm-tabanı bu banttan dar DEĞİL. G05 tartı-durağanlığının bir kısmı bu bandın altında kalır.
- **Ne göstermiyor:** Öz-bildirim hatasının büyüklüğünü (bu örneklemde ölçülmedi); su-bölmesi katkısını.
- **Nedensellik etiketi (K6):** — (yöntem-hata bandı; nedensellik yok)
- **Ters nedensellik (K7):** uygulanmaz
- **İnsana çeviri mesafesi:** doğrudan insan kilo-kaybı popülasyonu

## YAZAR İDDİASI
- 2–3 nokta zaman-ağırlıklı TDEE öz-bildirimsiz alım-tahmini verir; grup-yanlısız, bireysel-hata DLW gürültüsünde.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok; dış-geçerlik yok (yalnızca 2000 bootstrap — yazarın notu)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** gerçek dış-geçerlik yok; %90 beyaz, %72 kadın; bireysel %CR'de sistematik yanlılık (2-nokta modeller)
- **İstatistik sorunları:** n=47–50 (dar ama derin fenotipli)
- **Finansman / çıkar çatışması (K11):** kayıtta sorun değil
- **Tekrarlanabilirlik (K10):** POWERS protokolü (PMID 41249847, açık) seri DLW+DXA tasarımını prospektif kuruyor — VA-195 girdisi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** 1128 (objektif bant ±120–270 kcal/gün)
- **Bu çalışmanın zayıflattığı iddia(lar):** "sabit açık biliniyor" öncülü (bireysel bant, grup-doğruluğu kurtarmaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** POWERS protokolü (VA-195 tasarımı)
- **Açtığı veri açığı:** VA-195 (bireysel su-bölmesi + REE/k ayrıştırması)
