# ÇALIŞMA KAYDI

> VA195 — bireysel-düzey dinamik kilo modeli uyumları (sorgu damgası: 2026-11-04).
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Simulating long-term human weight-loss dynamics in response to calorie restriction
- **Yazarlar / yıl / dergi:** Guo J, Brager DC, Hall KD / 2018 / Am J Clin Nutr 107(4):558–565
- **DOI / PMID:** 10.1093/ajcn/nqx080 / PMID 29635495 (Europe PMC ile doğrulandı; PMCID PMC6248630)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–4 okundu)
- **Supplement okundu mu:** hayır (117 KB ek dosyada lineerleştirilmiş model türetimi; ana metin parametreleri veriyor)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA195 alt-oturum (toplayıcı; hüküm ana oturumun)

## SINIFLANDIRMA
- **D kodu:** D2 (öneri — gerekçe: CALERIE Faz II randomize insan verisinin ikincil kullanımı + objektif DLW/DXA alım-dengesi girdisi; serbest-yaşam uyum değişkenliği; prospektif-benzeri model testi) · nihai hüküm ana oturumun
- **E kodu:** E4 (öneri — gerekçe: maruziyet ajanı/doz yok; model parametreleri 2011'de sabitlendi, bu veriye ayarlanmadı) · nihai hüküm ana oturumun
- **İlgili katman(lar):** L1 (organizma düzeyi enerji akışı; EE adaptasyonu + enerji-dağılımı varsayımları iki modelde farklı)
- **İlgili hipotez kartı/kartları:** ana oturum belirleyecek (VA195)
- **Rakip model bağlantısı:** M-EBM içi kafa-kafaya: NIH BWP (Hall 2011) vs PBRC WLP (Thomas 2011 modeli; web-aracı sürümü) — aynı ΔEI girdisiyle

## TASARIM
- **Model sistemi:** insan; CALERIE 2-yıllık kalori kısıtlaması, tam verili (EI+BW+FM+EE) kadın (n=78) + erkek (n=35); reçete %25 kısıtlama (gerçekleşen üstel-azalan, uyum değişken)
- **n:** toplam 113 (78 kadın + 35 erkek; yalnızca tam verili bireyler) · **biyolojik replikat** = birey / teknik replikat yok
- **Süre:** 2 yıl; bireysel simülasyon 6-aylık adım ΔEI; grup simülasyonu üstel ΔEI eğrisi + %95 GA bandı
- **Maruziyet / müdahale:** alım-dengesi yöntemiyle ölçülmüş zaman-değişken ΔEI (model girdisi; reçete değil ölçülen)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (her bireyin bazal ölçümü referans; model-kestirim vs ölçüm)
- **Randomizasyon:** CALERIE randomize (ikincil kullanım) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** ΔBW, ΔFM, ΔEE zaman seyirleri (grup + bireysel düzeyde model vs veri)
- **Ölçüm yöntemi:** tartı + DXA + DLW (alım-dengesi ΔEI) + Berkeley Madonna/MATLAB simülasyonları
- **Kayıt (registry) no ve protokol uyumu:** NCT00427193; yalnızca tam verili bireyler analizde (kayıp-veri ele alınışı belirtilmemiş)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| ΔBW bias (overall): NIH BWP | — | −0.47 kg (ort bias) | — | — | %95 CI (−0.92, −0.015); p=0.043 | §Results, Fig 3–4 |
| ΔBW bias: NIH BWP kadın / erkek | — | −0.5 (−1.0, −0.011) / −0.40 (−1.5, 0.48) kg | — | — | p=0.046 / p=0.43 | §Results |
| ΔBW bias (overall): PBRC WLP | — | +3.5 kadın / +4.7 erkek; overall 3.8 (3.5, 4.2) kg (kayıpları eksik tahmin) | NIH'a karşı +4.3 kg fark | — | p<0.0001 | §Results, Abstract |
| ΔFM bias overall: NIH / PBRC | — | 0.78 (0.48, 1.1) / 3.0 (2.7, 3.3) kg | — | — | p<0.0001 ikisi de | §Results |
| ΔEE bias overall: NIH / PBRC | — | −14 (−28, 0.03) / −45 (−60, −31) kcal/gün | — | — | p=0.051 / p<0.0001 | §Results |
| Grup kapsama (coverage): NIH bant vs veri %95 GA | — | tüm zaman noktalarında kadın+erkekte örtüşme VAR (Fig 1B–D) | — | — | — | Fig 1 |
| Grup kapsama: PBRC bant vs veri %95 GA | — | 2. yıl ΔEE hariç örtüşme YOK | — | — | — | Fig 1, §Results |
| Bireysel eşli-t anlamlılığı: NIH | — | yalnızca kadınlarda 6-ay ΔBW/ΔFM/ΔEE + 12/18-ay ΔFM anlamlı farklı | — | — | — | Fig 2 |
| Bireysel eşli-t anlamlılığı: PBRC | — | tüm değişken×zamanlarda anlamlı farklı (erkek 12/18/24-ay + kadın 18/24-ay ΔEE hariç) | — | — | — | Fig 2 |
| Bireysel rezidü SD (Monte Carlo, ΔEI belirsizliğinden beklenen): kadın | — | ΔBW 2.6 kg / ΔFM 1.5 kg / ΔEE 81 kcal/gün (girdi ΔEI belirsizliği 137 kcal/gün) | gözlenen bireysel varyansın ~%58 / ~%48 / ~%58'ini açıklar | — | — | §Results |
| Bireysel rezidü SD (Monte Carlo): erkek | — | ΔBW 3.2 kg / ΔFM 1.8 kg / ΔEE 106 kcal/gün (girdi ΔEI belirsizliği 173 kcal/gün) | gözlenenin ~%55 / ~%48 / ~%61'ini açıklar | — | — | §Results |
| Lineer model grup-parametreleri (kadın/erkek): PBRC | ρ=8860/8230 kcal/kg; f=106/134 kcal/gün; ε=38/43; τ=230/190 gün | — | — | — | — | §Results (ek materyal) |
| Lineer model grup-parametreleri (kadın/erkek): NIH | ρ=9916/9383 kcal/kg; f=0/0; ε=24/28 kcal·kg⁻¹·gün⁻¹; τ=414/340 gün | ε farkı: PBRC ~1.6 kat büyük (hızlı plato, küçük steady-state) | — | — | — | §Results |
| SPA parametre duyarlılığı | PBRC SPA payı 2/3 → 1/2 (%25 azaltım) | ε kadın/erkek 23/26'ya iner (NIH'a yaklaşır) | — | — | — | §Results |

- **Dağılım ölçüsü:** %95 CI (bias), ±1.96 SD uyum limitleri (Fig 3–4 rezidü grafikleri; sayısal limitler metinde yok, grafikte kesikli çizgi)
- **Baz değer (baseline) ve mutlak ölçek:** modeller CALERIE bazal yaş/cinsiyet/boy/kilo + bazal EE ile başlatıldı; PBRC başlatma hatası düzeltildi (SPA %32.6'dan aşağı çekilerek model-bazal EE = ölçülen EE)
- **Doz–yanıt (K4):** uygulanamaz (tek reçete + ölçülen uyum seyri)
- **Zaman seyri:** NIH erken kilo kaybı + plato + hafif geri alımı yakaladı; PBRC erken EE düşüşünü abarttı (Fig 1D)
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** yalnızca tam verili 113 birey analizde; dışlananların sayısı/ele alınışı belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (grup ΔEI/ΔBW/ΔFM/ΔEE + model bantları + %95 GA), Fig 2 (bireysel çubuk karşılaştırmaları + anlamlılık harfleri), Fig 3–4 (kadın/erkek bireysel rezidü + bias + uyum-limit çizgileri + regresyon eğrisi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (1) VA195'in "grup-k + bireysel-rezidü" muhafazakâr alternatifi için en güçlü kanıt: grup ortalamasında NIH doğrulanırken (bias −0.47 kg) bireysel rezidüler büyük ve bunun ~yarısı girdi (ΔEI ölçüm) belirsizliğinden geliyor; kalanı fizyolojik bireysel fark (metabolik adaptasyon, aktivite). (2) Bireysel k dağılımı YOK: ε/ρ/τ yalnızca cinsiyet-ortalamasında lineerleştirilmiş grup parametresi; bireye özgü hız sabiti kestirilmedi. (3) Dış-doğrulama altın standardına en yakın tasarım: modeller 2011'de kilitli, test verisi (CALERIE Faz II) yıllar sonra; hiçbir parametre ayarlanmadı. (4) RMSE raporlanmadı; bireysel kapsama nominal %95 olarak test edilmedi (yalnızca grup bant-örtüşmesi + rezidü limitleri).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "NIH modeli bireyi doğru tahmin eder" göstermiyor — yazarlar açıkça bireysel yorumda ihtiyat istiyor; bireysel rezidü SD'si (2.6–3.2 kg) klinik uyum-test eşiğiyle yarışır. PBRC'nin grup-bias'ı (3.8 kg), o modelin bireysel-ididasını (Thomas 2018 itirazı, PMID 30052709) çürütür ama NIH'ın bireysel kesinliğini kanıtlamaz.
- **Nedensellik etiketi (K6):** KORELE (model-doğrulama uyumu; nedensel müdahale testi değil) · **Gerekçe:** kestirim-vs-ölçüm karşılaştırması, maruziyet randomize edilmedi
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil
- **İnsana çeviri mesafesi:** doğrudan insan; kısıt: genç/orta-yaş, obez-olmayan ağırlıklı CALERIE; ΔEI girdisi DLW/DXA gerektirir

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "NIH BWP uzun-dönem ortalama kilo/yağ/EE dinamiklerini doğru simüle etti; PBRC WLP belirgin eksik tahmin etti (SPA varsayımı hatası); bireysel simülasyonlar ölçüm belirsizliğiyle sınırlı, ihtiyatlı yorumlanmalı."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** grup-kapsama iddiası Fig 1 ile tam destekli; bireysel-ihtiyat iddiası Monte Carlo ile destekli; "gerçek uzun-dönem geçerlilik testi" ifadesi doğru (parametre-kilitli + sonraki veri), ancak test tek kohortta (CALERIE) — dış-kohort tekrarı yok

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Tek kohort (CALERIE Faz II); dış-kohort/holdout yok — zaman-ötesi doğrulama var, popülasyon-ötesi yok. (2) PBRC uygulaması yayınlanan denklemlerdeki baskı hatalarını düzeltmeyi gerektirdi (Forbes FFM denklemleri + başlatma prosedürü; Thomas'tan kişisel iletişimle düzeltme) → PBRC-bias'ın bir kısmı implementasyona ait olabilir (yazarlar düzelttiklerini belirtiyor; Thomas 2018 itirazı R² 0.87/0.83 bildiriyor — PMID 30052709, bu kayda dahil değil). (3) ΔEI girdisi 6-ay pencerede 2-haftalık DLW'den enterpole; erken hızlı EE düşüşü kaçmış olabilir (yazarlar kabul ediyor; NIH FM eksik-tahminini buna bağlıyor).
- **İstatistik sorunlar:** çok sayıda eşli t-testi (Fig 2), çoklu karşılaştırma düzeltmesi yok; Fig 3–4 uyum-limit genişlikleri sayısal raporlanmadı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH kurum-içi program; KDH: kişiselleştirilmiş dinamik geri-bildirim kontrolü patenti US 9,569,483 (bildirildi)
- **Tekrarlanabilirlik (K10):** bağımsız dış-kohort tekrarı yok; Thomas 2018 itiraz-yanıt zinciri (nqy153/nqy154) model-karşılaştırma tartışmasını sürdürüyor

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia-defteri satır no — ana oturum işleyecek
- **Bu çalışmanın zayıflattığı iddia(lar):** PBRC WLP'nin uzun-dönem grup tahminleri — zayıflatır (ΔBW bias +3.8 kg); "bireysel model bireyi kesin tahmin eder" — zayıflatır (rezidü SD 2.6–3.2 kg, yarısı ölçüm belirsizliği)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Thomas 2018 itiraz (PMID 30052709, R² 0.87/0.83 karşı-iddiası) + Guo yanıtı (PMID 30052705); Thomas 2015 POUNDS Lost (PMID 25733629); Polidori 2016 iştah-geri-bildirimi (PMID 27465480)
- **Açtığı veri açığı:** bireysel ε/k hız-sabiti dağılımı + RMSE/kapsama raporlayan bireysel fit çalışması hâlâ yok; dış-kohort doğrulaması yok (`veri-aciklari.md` satırı ana oturumda)
