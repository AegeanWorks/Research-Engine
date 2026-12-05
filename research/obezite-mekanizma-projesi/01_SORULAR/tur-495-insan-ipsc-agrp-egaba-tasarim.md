# Tur 495 — İnsan iPSC-AgRP E_GABA ölçüm tasarımı: iddia 740'ın doğrudan testi (araştırma düzeyi) (İddia 1940–1942)

`#E_GABA` `#iPSC` `#AgRP` `#perforated-patch` `#Xenopus` `#arastirma-tasarimi`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t495.md`](../scratch/k13-t495.md) — ek arama ÖNCESİ kaydedildi.

> ⚠ **§A.4 SINIRI:** Aşağıdaki bir **araştırma ölçüm planıdır**. Özneye özel ajan seçimi **yoktur**, doz **önerilmez**, klinik protokol **kurulmaz**. "Müdahale koşulu" ifadesi, deneyi yürüten laboratuvarın kendi protokolünde tanımlayacağı bir in-vitro karşılaştırmayı işaret eder; bu proje ajan veya doz adlandırmaz. Sonuçlar mekanizma kanıtıdır, klinik karar değildir.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1940–1942 (3) | 1935/1939 (borç daraltıldı) | 0 — tasarım kaydedildi, **veri hâlâ yok** | 1 (Ö1 yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan iPSC perforated-patch E_GABA literatürde var | **YANLIŞ:** sorgu 7 hit; hiçbiri insan iPSC'de perforated-patch E_GABA değil (Grob 2005 **sıçan** MnPO, Banke 2006 **fare** CA3, Kerr 2007 **sıçan**, Karten 2006 **sıçan/fare**) | ❌ **Yanlış** |
| **Ö2** | Xenopus oosit yöntemi native nöron E_GABA'sının yerine geçmez | **Doğru ve güçlü:** Parker 1986 (*J Neurosci*): osize Aktarılan sıçan beyni GABA akımları **oositin klor denge potansiyelinde (ca. −25 mV)** tersinir; Miledi 1987: ters potansiyel **oosit E_Cl**'si (−22 mV), düşük klor çözeltisinde kayıyor | ✅ **Tuttu** |
| **Ö3** | Wang 2015 kültürü karışık, AgRP-spesifik tanıma gerekir | **Doğru:** >%90 POMC/NPY/AgRP **karışık** hipotalamik-benzeri nöronlar; AgRP-spesifik izolasyon bildirilmiyor | ✅ **Tuttu** |

## §2 — Ölçüm tasarımı (araştırma düzeyi)

| Eleman | Kayıt |
|---|---|
| **Hedef hüküm** | İddia **740** / Korgan 2021 ön-baskı (PPR350265): HFD, AgRP nöronlarında GABA_evoked Cl⁻ ters potansiyelini **depolarizan yöne** kaydırıyor (E_GABA ≈ −29.4 mV). İnsan hücresinde test edilmedi (T494: 1936) |
| **Hücre kaynağı** | İnsan ESC/iPSC → SHH aktivasyonu + zamanlı NOTCH inhibisyonu → NKX2.1+ → arkuate-benzeri nöronlar (Wang 2015, **PMID 25555215**; >%90 POMC/NPY/AgRP) |
| **Hücre tanımlama (zorunlu)** | Kültür karışık → AgRP-spesifik raportör veya RNAscope/immünositokimya ile **tek hücre düzeyinde AgRP pozitifliği** doğrulanmadan E_GABA verisi yorumlanamaz (Ö3) |
| **BİRİNCİL ölçüm** | **Gramicidin perforated-patch** ile GABA_A ters potansiyeli (E_GABA) — hücre içi kloru korur. Yöntem emsali: Grob & Mouginot 2005 (*J Physiol*, **PMID 16239278**, **sıçan MnPO/hipotalamus**): E_IPSC = **−89.2 ± 4.3 mV**, KCC2 blokajı (furosemid) polarity tersine çevirdi → yöntem hipotalamik dokuda çalışıyor |
| **Eş ölçümler** | Klor görüntüleme; KCC2 Thr906/Thr1007 ve NKCC1 fosforilasyon durumu (Bakouh 2025, **PMID 39106285** insan doku kanıtı); olgunluk belirteçleri (iPSC nöronları fetal-benzeri olabilir — Scalise 2022, PMID 35625812) |
| **İKİNCİL kol (vekalet değil)** | İnsan iPSC-AgRP membranlarının **Xenopus oositine** enjeksiyonu + iki elektrot voltage clamp (Bakouh 2025; Scalise 2022; Jansen 2008 **PMID 18650066**) → **taşıyıcı/receptor fonksiyonunu** standartlaştırılmış klor ortamında verir; **oositin kendi E_Cl'si** nedeniyle native nöron E_GABA'sının yerine geçmez (Parker 1986, Miledi 1987) |
| **Karşılaştırma** | Önceden tanımlanmış in-vitro koşul vs kontrol; **ajan/doz bu proje tarafından adlandırılmaz** (§A.4) |
| **Ön-kayıtlı yorum kuralı** | (a) Karşılaştırma koşulunda E_GABA **depolarizan kayıyor** + KCC2 Thr906-P artışı eşlik ediyorsa → iddia 740 insan hücresinde **desteklenir**; (b) E_GABA değişmiyor veya hiperpolarizan kayıyorsa → **falsifiye edilir** (insan iPSC kolu için); (c) yalnızca oosit kolu değişiyorsa → **taşıyıcı fonksiyonu kanıtıdır, E_GABA hükmü verilemez** |
| **K5 / sınırlar** | Banke & McBain 2006 (**PMID 17093093**): CA3 **internöronlarında** GABA throughout development **shunting** kalıyor, depolarizan switch yok → AgRP'nin de bu şekilde davranması olası; bu yüzden test gerekli. iPSC fetal-benzeri olgunluk; karışık kültür; oosit kolu vekil değil; **insan denek veya klinik çıkarım YOK** |
| **Durum** | ⛔ **Yalnızca tasarım** — veri üretilmedi, iddia 740 D3/E3 kalır |

## §3 — Ne değişti

- **İddia 1939** şerhi: "köprü gösterilmemiş" → "köprü için perforated-patch birincil kol, oosit ikincil kol olarak kaydedildi" (Kural 7).
- **İddia 1940–1942** eklendi; türetilmiş dosyalar yenilendi.

## §4 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ açık (bu tur etkilemedi) |
| NCT03974139 sonuçları | ⛔ yok |
| **İnsan iPSC-AgRP E_GABA ölçümü** | 🔍 tasarım kaydedildi, **uygulama/veri yok**; iddia 740 D3/E3 kalır |
| AgRP hücre tanımlama yöntemi seçimi | 🔍 araştırma laboratuvarının kararı; bu proje ajan/doz önermez |

**Kendi hatalarım:** Ö1'i "insan iPSC perforated-patch E_GABA var" diye %60 güvenle tahmin etmişim; yanlıştı — 7 hitin hiçbiri insan iPSC değil. Ö2 ve Ö3 tuttu. Yöntem emsallerinin **türünü** (sıçan/fare) ön-kayıtta ayırmadığım için yanlış genelleme yaptım; kaydedildi.
