# TUR 394: VA-193 — GÖÇMEN AJAR-ÇÖZÜM-5 TURU (ÜÇ-EKSEN-YOK + MUMU-SIBLING + HIZ-DIVERJANSI + SEÇİM-NULL; T385-KESİTİ-DIŞI)

`#VA-193` `#göçmen` `#AJAR-cozum5` `#sibling` `#seçim`

**Tarih:** 2026-11-06
**Hedef:** VA-193 AJAR-çözüm-5 (T385/1515-1518-bağlam + T377-omurga): üç-eksen-ayrıştıran-ölçümlü-kohort-avı + Mumu-sibling-yeniden-hasatı + hız-diverjansı + genç-tersliği + seçim/salmon-null + 5-tavan. Beşinci-AJAR-çözüm-turu (T385-kalıbı; T385 Mumu/Bostean-kesitleri yeniden okunmaz).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tanimlar.md göçmen/geçiş-hızı + tur-içi üç-eksen-tanımı).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: ölçümlü-üç-eksen-prospektif + Heckman-seçim-düzeltmeli-tekrar → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + T385-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Sibling-tavanı:** kesitsel-sibling-hız-kurmaz (düzey + doz-eğilimi kurar). **D3z-tavanı:** öz-bildirim-BMI + varış-yaşı-YOK + süre-YOK = üç-eksen-ayrışmazlığı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1548+ (disk-doğrulamalı: 1547 tekil, max 1547).
**Sıra-güvenliği:** max-id + VA-193-yeni-dosya-yokluğu (va193-cozum5-*) yazım-ÖNCESİ diskten doğrulandı (T340–T393 dersi).
**K0-güvenliği:** INDEX ~36 KB sınırda; T394-satırı eklenecek, tavan-aşılırsa T361-kısaltma-kuralı (arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Üç-eksen-ayrışması-5
- **Operasyonel tanım:** Tek-kohortta kuşak × varış-yaşı × kalış-süresi joint-tablosu (ölçümlü antropometri + Fig-düzeyi; üçü-bir-arada-şart).
- **Ölçüm:** joint-Fig-varlığı; iki-eksenli (varış×süre veya grup×süre) kısmi-etiketli, çözüm-kanıtı DEĞİL.

### Seçim-düzeltmesi-5
- **Operasyonel tanım:** Göç-seçilimi/salmon-payının Heckman/kardeş-tasarıyla ölçüldüğü ayrıştırma (Bostean-sınır-anı + Mumu-aile-içi + return/salmon).
- **Ölçüm:** seçim-katsayısı + obezite-özgüllüğü (metabolik-seçim-sıfır/ters-uyarısı).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Üç-eksen-ayrıştıran-ölçümlü-kohort BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: hitCount-179-taraması
### Ö2 — Seçim-pay/Heckman-ölçümü BULUNMAZ · güven: yüksek (%75) · doğrulama ölçütü: kohort-taraması
### Ö3 — Genç-tersliği-mekanizması BULUNMAZ (Horlyck-null-sürer) · güven: orta (%55) · doğrulama ölçütü: mekanizma-taraması
### Ö4 — Aleyhte BULUNACAK: hız-diverjansı + Mumu-sibling-pro · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — D3z/varış-yaşı/süre-tavanı karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4-yönü — hız-diverjansı-boyuna-sanıyordum (kesitsel-çıkabilir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yirmi-birinci); Ö4-kalibrasyonu %65 (T393'te AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Ölçümlü-üç-eksen + seçim-düzeltmeli-tekrar → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Mumu-sibling + hız-diverjansı) + K5b seçim/salmon-null (Bostean + Diaz + Horlyck) + K5c 5-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + tanimlar.md göçmen/geçiş-hızı; tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-193; çapraz-chunk iddia-no takibi (1548+; T385-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va193-cozum5-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (kuşak-gradyanı + hız) + Z2/Z4 (sibling + varış×süre + doz) + Z5 (seçim-doğal-deney + salmon) ayrı ayaklarda; kesitsel-hız nedensel-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) kesitsel-hız=boyuna-hız (hız-tavanı); (b) etnik=kuşak (tanım-tavanı); (c) öz-bildirim=ölçüm (D3z-tavanı); (d) paternal-null=maternal-null (asimetri-tavanı); (e) tek-kohort-pozitif=çözüm (tekrar-tavanı). Ucuz alternatif: Miwa/Zhou-ayrımı + Wang-etkileşimi önce okunur (tek Fig).
- **Revizyon:** K5b'ye deport/salmon-kırılması (Diaz) + SRH-ters-seçim eklendi. Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(migrant OR immigrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(generation OR duration OR "age at arrival")` | üç-eksen (hitCount 179) |
| L2 | seçim/salmon/Heckman/sibling + deport/return/SRH | seçim-doğal-deneyi |
| L3 | 2024–2026: Yi-varış×süre + PERU-MIGRANT-prospektif + HILDA/HCHS | yeni-pencere |
| K5a | En-güçlü-pro (Mumu-sibling + hız-diverjansı) | aleyhte-çekirdek |
| K5b | Seçim-null (Bostean + Diaz + Horlyck) + genç-terslik | ayrım/tavan |
| K5c | 5-tavan (D3z + varış-yaşı + süre + tanım + gönderici-ülke) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va193-cozum5-*.md` (6 dosya; bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T385 yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: üç-eksen-joint-YOK (hitCount-179; tek-kohortta kuşak×varış×süre Fig-YOK); en-güçlü-2 iki-eksenli (Yi-varış×süre + PERU-grup×süre); kayıt: va193-cozum5-uc-eksen.md → 1548.
- L2: Mumu-sibling-pro-tavanlı (n164-çift; BMI-+1.2-[0.37-2.13]; kentsel-yıl-tersili); kayıt: va193-cozum5-mumu-sibling.md → 1549.
- L3: hız-diverjansı-kesitsel (Ullmann-+0.30kg/yıl + Gong-OR-2.33 + Wang-OR-1.85-p0.027); kayıt: va193-cozum5-hiz-diverjans.md → 1550.
- Genç-terslik: Buttenheim-ergen-kız-AOR-18.07 + yabancı-yeme-aOR-0.49 + SES×lnGDP-(-0.003) + Horlyck-mekanizma-null; kayıt: va193-cozum5-genc-terslik.md → 1551.
- K5b: seçim-null (Bostean-1.072ns + return-0.825ns + SRH-ters + Diaz-deport-0.549 + Horlyck-sönme); metabolik-seçim-sıfır/ters; kayıt: va193-cozum5-k5b-secim.md → 1552.
- K5c: 5-tavan (D3z + varış-yaşı + süre + tanım + gönderici-ülke); kayıt: va193-cozum5-k5c-tavan.md → 1552-bağlamı.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Mumu-sibling düzey-kuruyor (+1.2, GA-sıfır-dışı) AMA kesitsel-hız-kurmuyor + G1-tek + varış-yaşı-YOK → çözüm-kanıtı-değil (sibling-tavanı).
- Hız-diverjansı kesitsel-kalıyor (boyuna-yakınsama-YOK); genç-tersliği mekanizmasız; seçim-null metabolik-seçimi-sıfırlıyor (salmon-obezitede-çalışmaz).
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Killer-yok (üç-eksen-YOK + seçim-düzeltmeli-tekrar-YOK). → **VA-193 AJAR-SÜRER (seçim-dirençli-sibling + kesitsel-hız; ÇÖZÜLMEDİ)** (1553). Revival: ölçümlü-üç-eksen-prospektif + Heckman-seçim-düzeltmeli.

## 6. K13 SONCU

| Ö1 (üç-eksen-yok) | ✅ **TUTTU** | hitCount-179-Fig-düzeyinde |
| Ö2 (seçim-ölçümü-yok) | ✅ **TUTTU** | Bostean-sınır-anı + Mumu-aile-içi-kısmi |
| Ö3 (mekanizma-yok) | ✅ **TUTTU** | Horlyck-null-sürer |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Mumu-pro + hız-diverjansı |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 5-tavan |
| En çok yanlış çıkmasını beklediğim | Ö4-yönü | Korku-gerçekleşmedi — hız-kesitsel-kaldı, beklenen-yönde |
| Kendi hatam | Yok-yönde | Üç-eksen-taraması-temiz-çıktı; sibling-tavanı-korundu |

## 7. YENİ İDDİALAR (1548+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1548 | Üç-eksen-joint-YOK (hitCount-179; Yi + PERU-iki-eksenli) | D4/E3 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1549 | Mumu-sibling-pro-tavanlı (n164; BMI-+1.2-[0.37-2.13]; kentsel-yıl) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1550 | Hız-diverjansı-kesitsel (Ullmann-+0.30; Gong-2.33; Wang-1.85-p0.027) | D3z | korele (kesitsel) | kanıtlı |
| 1551 | Genç-tersliği + mekanizma-null (AOR-18.07; aOR-0.49; Horlyck-null) | D3z | korele (heterojen) | kanıtlı |
| 1552 | Seçim-null + 5-tavan (Bostean-1.072ns; Diaz-0.549; salmon-kırık) | D2/E1 | korele (null/tavan) | kanıtlı |
| 1553 | T394 ara-hüküm: VA-193 AJAR-SÜRER (sibling + hız-kesitsel; çözülmedi) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-193'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T385 yeniden-okunmadı; T385-kesitleri-TEKRAR-YOK-denetlendi. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-394-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va193-cozum5-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1548+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va193 + T385-kayıtları (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen).
- **Riskler:** kesitsel-hız-tavanı; D3z-öz-bildirim; tanım-karışması (etnik≠kuşak); gönderici-ülke-ayar-yokluğu; tek-coğrafya-bantı (Pirganj→Dhaka).
