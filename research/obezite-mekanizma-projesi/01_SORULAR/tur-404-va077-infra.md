# TUR 404: VA-77 — VAGAL-ARŞİV İNFRA-TURU (DERLEME-15 + KAYNAK-2 + K5-ARŞİV + 4-TAVAN; T361-363-BAĞLAMI)

`#VA-77` `#vagal-arşiv` `#infra` `#derleme` `#NTS`

**Tarih:** 2026-11-06
**Hedef:** VA-77 infra-açık (T361-363: va77-kayit-taramasi + va77-k5b-emsal): 15-pointer-derlemesi + Jiang/Yacawych-2026-kaynak-2 + arşiv-derleme-YAPILAMAZ + 4-tavan. Birinci VA-77 turu (infra-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi derleme + arşiv-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. İnfra-kuralı: insan-vagal-kayıt + NTS-eşleşmesi → AÇILIR; derleme + null → SÜRER (infra-borçlu); yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T361-363 + T402-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **00_ARSIV-kuralı:** YAZMA-YOK (derleme 00_ARSIV-dışı indekstir). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1600+ (disk-doğrulamalı: 1599 tekil, max 1599).
**Sıra-güvenliği:** max-id + VA-077-yeni-dosya-yokluğu (va077-infra-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T404-satırı K0-T405-birleştirme-kuralıyla (T392-T403 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Derleme-pointer-1
- **Operasyonel tanım:** 15-pointer (10 kayit + 5 gozlem) işaretçi-derlemesi; yeniden-okuma-YOK; sayı-taşınmaz (hüküm taşınır).
- **Ölçüm:** pointer-satırı (D-çıpa + akomodasyon-YOK-notu); 00_ARSIV-dışı.

### Arşiv-kapanış-kuralı-1
- **Operasyonel tanım:** 00_ARSIV-40-dosya-eşleşme-0 + dağınık-VAR + derleme-kayıtlar-dışı → derleme-YAPILAMADI (infra-sürer); insan-kayıt + NTS → AÇILIR.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Derleme-indeksi kurulur (15-pointer; sayı-TAŞINMAZ) · güven: yüksek (%80) · doğrulama ölçütü: dosya-kaydı
### Ö2 — Yeni-kaynak-avı kısmi-bulunur (1-2 Fig-kayıt) · güven: orta (%55) · doğrulama ölçütü: hitCount-2211-taraması
### Ö3 — Arşiv-derleme-YAPILAMAZ hükmü sürer · güven: yüksek (%85) · doğrulama ölçütü: disk-taraması
### Ö4 — Aleyhte BULUNACAK: dağınık≠akomodasyon + sinyal-karışması · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 4-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — yeni-kaynak-TASLAK-kalır (abstract-tavanı).
### Taban-oran tahmini: infra-sınıf (üçüncü); Ö4-kalibrasyonu %60 (T403'te infra-sürdü).
### FALSİFİKATÖR (çift-yönlü): İnsan-kayıt + NTS → AÇILIR; derleme + null → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Jiang-PPG + Yacawych-DVC) + K5b arşiv-karşıtı (00_ARSIV-0 + dağınık) + K5c 4-tavan; lehte-derlemeden bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-77; çapraz-chunk iddia-no takibi (1600+; T361-363/T402-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va077-infra-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (kaynak-serisi) + Z2/Z4 (derleme + doz) + Z5 (00_ARSIV-doğal-kısıt + sham) ayrı ayaklarda; pointer-hüküm primer-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) pointer=yeniden-okuma (değil); (b) derleme=arşiv (değil — 00_ARSIV-dışı); (c) 2026-devre=akomodasyon-kanıtı (değil — D5/E4); (d) hitCount-tarama=tam-tarama (kapsam-tavanı). Ucuz alternatif: va77-iki-dosya + Jiang-Fig + Yacawych-Fig önce okunur.
- **Revizyon:** K5c'ye pointer-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | 15-pointer-derlemesi (yeniden-okuma-YOK) | derleme (D0) |
| L2 | Vagal/NTS/satiation (hitCount-2211; Jiang + Yacawych) | kaynak (2-Fig) |
| L3 | 00_ARSIV-40-dosya + kök-ham-55-satır disk-taraması | arşiv-karşıtı |
| K5a | En-güçlü-pro (PPG-satiation + DVC-ayrışması) | aleyhte-çekirdek |
| K5b | Arşiv-karşıtı (eşleşme-0 + dağınık-VAR) | ayrım/tavan |
| K5c | 4-tavan (tek-arşiv + dağınık + yasak + TASLAK) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va077-infra-*.md` (4 dosya; 1 D0-derleme). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: derleme-15 (10-kayit + 5-gozlem; sayı-TAŞINMADI; akomodasyon-YOK-notu); kayıt: va077-infra-derleme.md → 1600.
- L2: kaynak-2 (Jiang-2026-PPG-NTS/IRT + Yacawych-2026-DVC-Glp1r; Fig-düzeyi; D5/E4); kayıt: va077-infra-kaynak.md → 1601.
- L3: arşiv-karşıtı (00_ARSIV-0 + kök-55 + kayitlar-17/gozlemler-8-dağınık + betik-0/0 + T361-düzeltmesi-doğrulandı); kayıt: va077-infra-k5-arsiv.md → 1602.
- K5c: 4-tavan → aleyhte-sütunlarda (kayıt: va077-infra-k5c-tavan.md).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro 2026-devre-kutbu (PPG + DVC-ayrışması) AMA hayvan-tavanlı (E4) + akomodasyon-hükmü-YOK.
- Arşiv-derleme-YAPILAMADI (yazma-yasak + tek-arşiv-YOK); dağınık≠akomodasyon (VA-86-D3/E3-sürer).
- Falsifikatör: ATEŞLENMEDİ (infra-kol). Killer-yok (insan-kayıt-0). → **VA-77 İNFRA-AÇIK-SÜRER (derleme-VAR + arşiv-YOK; KAPANMADI)** (1603). Revival: insan-vagal-kayıt + NTS-eşleşmesi.

## 6. K13 SONCU

| Ö1 (derleme-kuruldu) | ✅ **TUTTU** | 15-pointer + sayı-taşınmadı |
| Ö2 (kaynak-kısmi) | ✅ **TUTTU** | 2-Fig-kayıt (TASLAK-değil) |
| Ö3 (arşiv-YAPILAMAZ) | ✅ **TUTTU** | 00_ARSIV-0 + dağınık-VAR |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | dağınık≠akomodasyon + karışma |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 4-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku-gerçekleşmedi — Fig-düzeyi-çıktı |
| Kendi hatam | Ö2-kötümserdim | Yeni-2026-devreleri-Fig-verdi; derleme-güçlendi |

## 7. YENİ İDDİALAR (1600+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1600 | Derleme-15 (10-kayit + 5-gozlem; sayı-TAŞINMADI; akomodasyon-YOK) | D0 | korele (derleme) | kanıtlı (derleme) |
| 1601 | Kaynak-2 (Jiang-PPG + Yacawych-DVC; Fig-düzeyi; D5/E4) | D5/E4 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1602 | K5-arşiv-karşıtı (00_ARSIV-0 + dağınık-VAR; derleme-YAPILAMADI) | D9 | korele (yokluk) | kanıtlı |
| 1603 | T404 ara-hüküm: VA-77 İNFRA-AÇIK-SÜRER (derleme + arşiv-YOK) | D9 | korele (infra) | belirsiz (tavanlı) |

Stale-check: VA-77'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T361-363 + T402 yeniden-okunmadı; kesit-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-404-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va077-infra-*.md` (4 yeni; 1 D0-derleme) · `02_LITERATUR/iddia-defteri.md` (1600+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (YAZMA-YOK) · tuzak dosyalar · peer kayıtları · T361-363/T402 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** pointer=primer-karışması; 2026-devre-tavanı; hitCount-kapsamı; 00_ARSIV-yasak-sınırı.
