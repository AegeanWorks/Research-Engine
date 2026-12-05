> ## ⛔ PILLAR GERİ ÇEKİLDİ (2026-10-03) — bkz. [VA-25c](VA25C-RAPOR.md) ve [DÜZELTME-2026-10-03](DUZELTME-2026-10-03.md)
> Üç ayrı sorun bulundu, aşağıdaki metnin tamamı bunların ışığında okunmalı:
> 1. **Değişken ölçülmüş değil, hesaplanmış.** LBXSOSSI laboratuvar tarafından Na/glukoz/BUN'dan hesaplanıyor (8 BIOPRO dosyasında r=0.985-0.998, artık SD <0.9 mOsm). Aşağıdaki "serum osmolalitesi" ifadeleri "**hesaplanmış** osmolalite" olarak okunmalı.
> 2. **Çift sayım hatası.** Yükleyici BIOPRO_J + P_BIOPRO'yu `KANONIK_SERI` filtresi olmadan birleştiriyordu; 4.242 katılımcı iki kez sayıldı. Çift sayımsız: eGFR+HbA1c modelinde β=0.0392, **p=0.0007** (aşağıdaki "p<0.0001" iddiası çift sayımlı örneklemde bile yanlıştı — gerçek değer p=0.0003). §2b'nin Bolhuis modelinde **p=0.019 → p=0.078** (artık anlamlı değil).
> 3. **Sağlamlık testlerine dayanmıyor.** Harici bir ajanın bağımsız analizi (NHANES 2013-18, DXA yağ) null bulmuştu; bizim hattımız onu ~~birebir~~ **yakından** replike etti (4 terimin 4'ü null ve aynı işaretli, farklar ≤0.2 SE; bkz. VA-25c §0 notu). İlişki DXA ölçülmüş alt örneklemde (n=10.914) ne BMI ne yağ% ile var, tek döngülerde yok, en güçlü bileşeni glukoz. **"Osmolalite BMI'ı bağımsız yordar" pillar'ı geri çekildi** — minik, özgül olmayan, kırılgan bir ilişki olarak kaldı; ozmotik/vazopressin mekanizmasının kanıtı olarak kullanılamaz.
>
> ## ⚠⚠ CONFOUNDER KONTROLSÜZ — bkz. [DÜZELTME-2026-09-25 §A.1, §B](DUZELTME-2026-09-25.md)
> eGFR kontrol edilmeden osmolalite→BMI ilişkisi kuruluyor. "%100 doğrulanmıştır" ifadesi bir kesitsel WLS regresyonu için fazla kesin.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-26).** `va25_vazopressin_osmolalite.py`'ye eGFR (CKD-EPI 2021) eklendi ve yeniden çalıştırıldı. **Sonuç: ilişki KLOTHO'DAN FARKLI OLARAK HAYATTA KALIYOR** — osmolalite katsayısı eGFR eklenince 0.1014'ten 0.0979'a (neredeyse değişmedi, p<0.0001); en katı model (osmolalite+eGFR+HbA1c+yaş+cinsiyet) 0.0419'a küçülüyor (ham değerin ~%41'i) ama **p<0.0001 olarak kalıyor**. eGFR'nin kendisi de anlamlı (β=−0.0145, p<0.0001) — yani gerçek bir kısmi karıştırıcı, ama ilişkiyi SİLMİYOR. **"%100 doğrulanmıştır" dili hâlâ yanlış** (etki büyüklüğü küçüldü, kesin dil kullanılmamalı) ama **temel iddia (osmolalite BMI'ı bağımsız yordar) artık eGFR-kontrollü ve sağlam.**

# VA-25: Vazopressin Kilidi (Kan Osmolalitesi ve BMI)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=37,785)

## 1. Analizin Amacı
Obezitenin Birleşik Termodinamik Modelinin 1. ve 3. Fazları "Osmotik Kilit" üzerinedir. 
Vücuda aşırı tuz, tatlandırıcı veya şeker girdiğinde, kan yoğunluğu (Osmolalite) artar. Beyin bu susuzluk (kuraklık) sinyalini algıladığında **Vazopressin (V1a)** hormonunu salgılar. Vazopressin yağ hücrelerindeki reseptörlere yapışır ve lipolizi (yağ yakımını) tamamen KİLİTLER. 
Eğer bu hipotez doğruysa, obezitenin kan yoğunluğuyla (Osmolalite) doğrudan ve insülinden/şekerden bağımsız bir istatistiksel bağı olması gerekir.

## 2. İstatistiksel Bulgular
1. **Saf Sodyum Testi:** Sadece kandaki sodyum (LBXSNASI) obeziteyi yordayamamaktadır (p=0.123). Çünkü vücut sodyumu seyrelterek (su tutarak) hayatta kalır.
2. **Genel Osmolalite Testi:** Sodyum + Glikoz + BUN'dan oluşan *Kan Yoğunluğu (Osmolalitesi)*, BMI ile anlamlı ve pozitif bir ilişki göstermektedir (Katsayı: +0.1014, p=0.0000).
3. **Kontrollü Test (Şekerden Bağımsız Mı?):** Modele HbA1c'yi (Uzun dönemli kan şekerini) ekleyip glikoz etkisini büyük ölçüde kontrol ettiğimizde de, Osmolalite BMI ile anlamlı ilişkili kalmaktadır (Katsayı: +0.0494, p=0.0000; eGFR de eklenince en katı modelde +0.0419, p<0.0001 — ham etkinin ~%41'i).

## 2b. Tat/Palatabilite Karıştırıcısı Testi (2026-09-27, Tur 22 §4e'den)

Bolhuis ve ark. (J Nutr 2016), insan RKÇ'de tuzun **tat/palatabilite** üzerinden (ozmotik/vazopressin yolu değil) yiyecek alımını %11 artırdığını bulmuştu — bu, "saf serum sodyumu obeziteyi yordamıyor" testinin (§2, madde 1) **yanlışlıkla çözülmüş sayabileceği bir karıştırıcı**: o test SERUM sodyumu (böbrekçe dar aralıkta tutulan bir konsantrasyon) kullanıyordu, Bolhuis'in mekanizması ise DİYETSEL sodyum ALIMI üzerinden işliyor — farklı değişkenler.

**Test:** Diyetsel sodyum alımı (DR1TSODI) ve toplam kalori (DR1TKCAL) modele eklendi (n=29.054).

| Model | Osmolalite katsayısı | p |
|---|---|---|
| Ham (yaş+cinsiyet) | 0.1014 | <0.0001 |
| + Diyet sodyumu + kalori | 0.0932 | <0.0001 |
| + eGFR + HbA1c (diyet olmadan) | 0.0419 | <0.0001 |
| **+ eGFR + HbA1c + diyet sodyumu + kalori (en katı)** | **0.0312** | **0.019** |

**Bulgu:** Diyetsel sodyum alımının kendisi de BMI ile bağımsız, anlamlı ilişkili (β=0.0004, p<0.0001) — Bolhuis'in tat-mekanizmasının bu popülasyonda da işlediğine dair **bağımsız bir doğrulama**. Ama **serum osmolalitesinin BMI ilişkisi, diyet sodyumu/kalori kontrol edildikten sonra da anlamlı kalıyor** (en katı modelde p=0.019, sınırda ama anlamlı) — yalnızca %25 kadar daha küçülüyor (0.0419→0.0312), tamamen kaybolmuyor.

**Karar (K13 öngörümle uyumlu):** Tat/palatabilite karıştırıcısı **tek başına açıklama değil** — iki mekanizma (tat-kaynaklı aşırı yeme + osmotik/hipotalamik yol) muhtemelen **paralel** çalışıyor, biri diğerini geçersiz kılmıyor. Osmolalite-BMI ilişkisi artık dört ayrı karıştırıcıya (HbA1c, eGFR, diyet sodyumu, toplam kalori) karşı test edilmiş ve küçülerek de olsa hayatta kalmış durumda — ama sınırda anlamlılık (p=0.019, en katı modelde) dilin daha da temkinli olmasını gerektiriyor.

## 3. Karar ve Büyük Senteze Etkisi (2026-09-26'da hedge edildi, 2026-09-27'de §2b eklendi)
**Ölçülen ve sağlam olan:** Kan osmolalitesi ile BMI arasında, HbA1c ve eGFR kontrol edildikten sonra da hayatta kalan, küçülmüş ama anlamlı bir pozitif ilişki var (bkz. yukarıdaki eGFR düzeltme notu).
**Ölçülmeyen ve spekülatif kalan:** Bu ilişkinin "Vazopressin (V1a) lipolizi tamamen kilitliyor" mekanizmasıyla açıklandığı iddiası — vazopressin düzeyi bu analizde hiç ölçülmedi, bu bir **çıkarımdır** (K9), doğrudan kanıt değil. "%100 doğrulanmıştır" ve "kesin biyokimyasal mekanizma" ifadeleri geri çekildi: sağlam olan, osmolalite-BMI korelasyonunun HbA1c/eGFR'den bağımsız olduğu; iddia edilen vazopressin aracılı nedensel yol test edilmedi. Bu bulgu [two-axis-synthesis.tex](../06_MAKALELER/two-axis-synthesis.tex)'te de yalnızca bu düzeyde (bağımsız korelasyon, mekanizma iddiası olmadan) kullanılıyor.
