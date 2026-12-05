# TUR 395: VA-194 — PLATO-PRODROM AJAR-ÇÖZÜM-5 TURU (FLINT-AKUT-VALİDE + DRAPEAU-KISMİ + HALL-K + TRAIT-NULL + EŞİK-ÖNERİSİ; T386-KESİTİ-DIŞI)

`#VA-194` `#plato` `#AJAR-cozum5` `#VAS` `#trait`

**Tarih:** 2026-11-06
**Hedef:** VA-194 AJAR-çözüm-5 (T386/1519-1522-bağlam + T377-omurga): Flint-akut-validasyon + Niemeier/Drapeau-tam-metin-durumu + Hall-k-mekaniği + Dakin-trait-null + G01-§8-eşik-önerisi + 5-tavan. Beşinci-AJAR-çözüm-turu (T386-kalıbı; T386 Sawamoto/Papini-kesitleri yeniden okunmaz).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tanimlar.md wanting/intake/dağılım + tur-içi plato-eşik-tanımı).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: plato-penceresi-RKÇ + bireysel-k + skor-alarm-eşleşmesi → AJAR-GÜÇLENİR; trait×state-null → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + T386-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Öneri-tavanı:** Eşik-önerisi (E1-E4) valide-ölçüm DEĞİL, deney-tasarımı-girdisidir (GUIDELINE §8). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1554+ (disk-doğrulamalı: 1553 tekil, max 1553).
**Sıra-güvenliği:** max-id + VA-194-yeni-dosya-yokluğu (va194-cozum5-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** INDEX 35.9 KB sınırda; T395-satırı K0-T396-birleştirme-kuralıyla (T392-T394 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Plato-öncülü-eşik-5
- **Operasyonel tanım:** 7-gün-ortalamada skor-düşüşü + açlık-VAS-artışı + SQ-dolgunluk-düşüşü üçlüsünün 7-14-gün-öncüllükle plato-girişini haber vermesi (G01-§8 n-of-1 protokolüne gömülü; valide DEĞİL, öneri).
- **Ölçüm:** E1-alarm + E2-tabaka + E3-HA′/HB′ + E4-bireysel-k-ön-fiti; ROC-borcu-açık.

### State-vs-trait-tavanı-5
- **Operasyonel tanım:** Akut-VAS (state, saat-penceresi) ile trait-skor (aylar-yıllar) arasındaki öngörü-mesafesi; state→akut-alım-valide, trait→kısa-alım-zayıf, plato-öncüllüğü-ölçülmedi.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Niemeier-tam-metni AÇILAMAZ (abstract-tavanı-sürer) · güven: yüksek (%75) · doğrulama ölçütü: erişim-taraması
### Ö2 — Bireysel-k+eşik-eşleşmesi BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: kohort-taraması
### Ö3 — Flint-akut-validasyonu TEYİT-EDİLİR (r≈±0.5) AMA plato-İÇİN-DEĞİL · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: Dakin-trait-null + Papini-tam-null · güven: yüksek (%70) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Eşik-önerisi TASARIM-GİRDİSİ-olur (valide-olmaz) · güven: yüksek (%75) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — Drapeau-kısmi-açılabilir (QUT-manuskripti).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yirmi-ikinci); Ö4-kalibrasyonu %70 (T394'te AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Plato-RKÇ + bireysel-k + skor-eşleşmesi → AJAR-GÜÇLENİR; trait×state-null → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Flint-akut + Hall-k + Drapeau-kısmi) + K5b trait-null (Dakin + Papini + Brunner) + K5c 5-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + tanimlar.md wanting/intake/dağılım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-194; çapraz-chunk iddia-no takibi (1554+; T386-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya (va194-cozum5-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (plato-penceresi) + Z2/Z4 (VAS-validasyon + trait×state + k) + Z5 (ölçüm-doğal-deney + eşik-RKÇ) ayrı ayaklarda; ortalama-null bireysel-null sayılmayacak.
- **Yanlış varsayımlar:** (a) akut-validasyon=plato-validasyonu (pencere-tavanı); (b) trait-yüksek=alım-yüksek (kesitsel-tavanı); (c) grup-ortalama-k=bireysel-k (heterojenite-tavanı); (d) öneri-eşik=valide-eşik (öneri-tavanı). Ucuz alternatif: Flint-Tab1-3 + Dakin-Fig3 + Hall-k önce okunur.
- **Revizyon:** K5c'ye ödeme-duvarı + serbest-yaşam-validasyonu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Flint-2000-VAS Fig/Tab (PMID-10702749; n55; r±0.5) | akut-validasyon |
| L2 | Niemeier-2007 + Drapeau-2007 tam-metin-erişim + QUT-manuskripti | tam-metin-durumu |
| L3 | Hall-2024-k (PMID-38644683) + Dakin-2023 (PMID-36305739) | mekanik + trait-null |
| K5a | En-güçlü-pro (Flint + Hall + Drapeau-kısmi) | aleyhte-çekirdek |
| K5b | Trait-null (Dakin-restraint-−0.07 + Papini-tam-null + Brunner) | ayrım/tavan |
| K5c | 5-tavan (state-trait + pencere + serbest-yaşam + paywall + heterojenite) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va194-cozum5-*.md` (6 dosya). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: Flint-akut-VALİDE (n55; r±0.50-0.53; pencere-4.5saat; CR-20-61mm) AMA plato-için-değil; kayıt: va194-cozum5-flint-vas.md → 1554.
- L2: Niemeier-AÇILAMADI (abstract-tavanı-D4/E3-sürer) + Drapeau-KISMİ (QUT-manuskripti; SQ→kayıp-null; SQ-dolgunluk-kadında-r−0.22) → 1555.
- L3: Hall-k-mekaniği (k-%40-70-zayıflama; P-RYGB-3600; τ-85-91-vs-147-162gün) + Dakin-trait-null (restraint-−0.07; disinhibisyon-0.19; açlık-0.27; kesitsel) → 1556/1557.
- Eşik-önerisi: E1-alarm + E2-tabaka + E3-HA′/HB′ + E4-bireysel-k (öneri, valide-değil); kayıt: va194-cozum5-olcum-seti.md → 1558.
- K5c: 5-tavan → tavan kayıtta (va194-cozum5-k5c-tavan.md).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro akut-kutup (Flint-valide + Hall-k-grup + Drapeau-kadın-dolgunluk) plato-penceresine-taşınamıyor (bireysel-k + skor-eşleşmesi-YOK).
- En-güçlü-tavan trait-null (restraint-−0.07-r²-%0.5 + Papini-tam-null + Cambridge-%51.3 + Stubbs) → trait-kısa-alımı-öngörmez.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Killer-yok (plato-RKÇ-YOK + bireysel-k-YOK). → **VA-194 AJAR-SÜRER (ölçüm-ayrışmalı; ÇÖZÜLMEDİ)** (1559). Revival: plato-penceresi-prospektif + bireysel-k + skor-alarm-RKÇ.

## 6. K13 SONCU

| Ö1 (Niemeier-kapalı) | ✅ **TUTTU** | Europe-PMC-kapalı + Cloudflare-sürer |
| Ö2 (bireysel-k-yok) | ✅ **TUTTU** | Hall-grup-model + eşleşme-YOK |
| Ö3 (Flint-akut-ama-plato-değil) | ✅ **TUTTU** | r±0.5-Fig-düzeyinde + pencere-4.5saat |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Dakin-−0.07 + Papini-null |
| Ö5 (eşik-öneri-tasarım-girdisi) | ✅ **TUTTU** | E1-E4-ROC-borçlu |
| En çok yanlış çıkmasını beklediğim | Ö1-Drapeau-kısmı | Korku-gerçekleşti — QUT-manuskripti-açıldı |
| Kendi hatam | Ö1-tek-yön-bekledim | Niemeier-kapalı-kaldı-ama-Drapeau-kısmi-geldi |

## 7. YENİ İDDİALAR (1554+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1554 | Flint-akut-VALİDE-plato-DEĞİL (n55; r±0.50-0.53; 4.5saat; CR-20-61mm) | D2/E1 | katkılı (akut) | kanıtlı |
| 1555 | Niemeier-KAPALI + Drapeau-KISMİ (SQ→kayıp-null; kadın-dolgunluk-r−0.22) | D4/E3 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1556 | Hall-k-mekaniği-grup (k-%40-70; P-3600; τ-85-91-vs-147-162gün) | D9 | korele (grup) | kanıtlı |
| 1557 | Dakin-trait-null (restraint-−0.07-r²-%0.5; kesitsel-tamamı) | D1/E1 | korele (null) | kanıtlı |
| 1558 | Eşik-önerisi-E1-E4 (öneri; ROC-borçlu; G01-§8-girdisi) | D9 | korele (öneri) | belirsiz (öneri) |
| 1559 | T395 ara-hüküm: VA-194 AJAR-SÜRER (ölçüm-ayrışmalı; çözülmedi) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-194'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T386 yeniden-okunmadı; T386-kesitleri-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-395-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va194-cozum5-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1554+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · omurga + T386 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** pencere-tavanı (akut≠plato); kesitsel-tavanı; grup-k=bireysel-k; öneri≠valide; paywall.
