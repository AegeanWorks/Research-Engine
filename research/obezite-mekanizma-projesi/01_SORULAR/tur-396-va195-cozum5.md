# TUR 396: VA-195 — DURAĞAN-FAZ AJAR-ÇÖZÜM-5 TURU (BREIT-BANT + HALL-K + POWERS-TASARIM + TAVANLAR; T387-KESİTİ-DIŞI)

`#VA-195` `#durağan-faz` `#AJAR-cozum5` `#DLW` `#bant`

**Tarih:** 2026-11-06
**Hedef:** VA-195 AJAR-çözüm-5 (T387/1523-1526-bağlam + T377-omurga): Breit-objektif-bant + Hall-k/Fothergill-kalıcılık + POWERS-seri-tasarım + Lichtman/Siroux-tavan-denetimi + whoosh-yokluğu + 5-tavan. Beşinci-AJAR-çözüm-turu (T387-kalıbı; T387 K5a/Basolo-kesitleri yeniden okunmaz).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tanimlar.md döngü/bitiş-nedeni + tur-içi bant-tanımı).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: seri-DLW+DXA-bireysel-ayrışma → AJAR-GÜÇLENİR; su-bölmesi-eşleşmesi → SÜRER-ama-daralır; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + T387-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** Lichtman/Heymsfield/Siroux-A/whoosh-kayıtları TASLAK-ağırlıklı (D4/E3); iddia-üretmez, tavan-girdisidir. **Protokol-kuralı:** POWERS-B sonuç-değil-tasarım-girdisidir (etki-iddiası-üretmez). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1560+ (disk-doğrulamalı: 1559 tekil, max 1559).
**Sıra-güvenliği:** max-id + VA-195-yeni-dosya-yokluğu (va195-cozum5-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 35.9 KB sınırda; T396-satırı K0-T397-birleştirme-kuralıyla (T392-T395 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONAL TANIMLAR (okuma öncesi)

### Objektif-bant-5
- **Operasyonel tanım:** DLW+DXA-tabanlı alım-kestiriminin Bland-Altman-LoA bandı (±120-270 kcal/gün); bant-altı "sabit-açık" iddiası ölçülemez.
- **Ölçüm:** LoA + %CR + R² + grup-ns; model-kovaryatı-iyileştirmemesiyle-birlikte.

### Üç-bileşen-5
- **Operasyonel tanım:** Durağan-fazın su (gün) / gürültü (bant) / gerçek-plato (ay) ayrışması; bireysel-su/REE/k-eşleşmesi-YOKSA kapanmaz.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Bireysel-su/REE/k-eşleşmesi BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: kohort-taraması
### Ö2 — Lichtman/Heymsfield/Siroux-tam-metni KISMEN-AÇILIR (biri-açılır) · güven: orta (%50) · doğrulama ölçütü: erişim-taraması
### Ö3 — Whoosh-kanıtı BULUNMAZ · güven: yüksek (%85) · doğrulama ölçütü: Fig-taraması
### Ö4 — Aleyhte BULUNACAK: AT-ns-heterojenite + %47-bildirim-hatası + kalıcılık-karşıtı · güven: yüksek (%70) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Objektif-bant ±120-270 TEYİT-EDİLİR · güven: yüksek (%75) · doğrulama ölçütü: Fig-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — tam-metin-biri-açılır (erişim-kısmi).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yirmi-üçüncü); Ö4-kalibrasyonu %70 (T395'te AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Seri-DLW+DXA-ayrışma → AJAR-GÜÇLENİR; su-eşleşmesi → SÜRER-ama-daralır; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Breit-bant + Hall-k + POWERS-tasarım) + K5b whoosh-yokluğu + AT-ns (Siroux-tavanlı) + K5c 5-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + tanimlar.md döngü/bitiş-nedeni; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-195; çapraz-chunk iddia-no takibi (1560+; T387-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya (va195-cozum5-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (bant-güncellemesi) + Z2/Z4 (su/REE/k + AT + doz) + Z5 (POWERS-doğal-tasarım + validasyon) ayrı ayaklarda; bant-altı-açık-iddiası kurulmayacak.
- **Yanlış varsayımlar:** (a) grup-k=bireysel-k (heterojenite-tavanı); (b) abstract=Fig (paywall-tavanı); (c) preprint=kanıt (preprint-tavanı); (d) tek-kol-paket=bileşen-kanıtı (doz-tavanı). Ucuz alternatif: Breit-Tab4 + Hall-Fig + POWERS-Tab1 önce okunur.
- **Revizyon:** K5c'ye zaman-ölçeği + ödeme-duvarı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Breit-2025-PMID-40878019 Fig/Tab (n50/47; LoA-121-274) | objektif-bant |
| L2 | Lichtman-1992 + Heymsfield-erişim (TASLAK-kaldı) | bildirim-hatası-tavanı |
| L3 | Siroux-2026 + POWERS-41249847-tasarım | AT-heterojenite + seri-tasarım |
| K5a | En-güçlü-pro (Breit + Hall-k + Fothergill + POWERS) | aleyhte-çekirdek |
| K5b | Whoosh-yokluğu + Manninen-preprint + AT-ns | ayrım/tavan |
| K5c | 5-tavan (bant + bildirim + heterojenite + zaman + paywall) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va195-cozum5-*.md` (6 dosya; 2 TASLAK-ağırlıklı iddia-üretmez). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: Breit-bant-TEYİT (LoA-121.1-274.5; %CR-4.5-10.3; R²-0.911-0.982; grup-ns; model-iyileştirmemesi); kayıt: va195-cozum5-breit-bant.md → 1560.
- L2: Lichtman/Heymsfield-AÇILAMADI (TASLAK-sürer; %47/%51-snippet; RO-TEE-%1.3); kayıt TASLAK, iddia-YOK.
- L3: Siroux-A-TASLAK (paywall; AT-ns-abstract) + POWERS-B-tasarım-doğrulamalı (n205-hedef; 14-gün-DLW; T0-eşiği-%7; T4/T12-izlem); kayıt: va195-cozum5-siroux-powers.md → 1562 (tasarım-girdisi).
- Hall-k + Fothergill: k-%38.9-67.4 + kalıcılık-−499±207 + öngörü-null-r−0.10; kayıt: va195-cozum5-hall-fothergill.md → 1561.
- K5b: whoosh-YOK (joint-0/3; Manninen-preprint-tavanı); kayıt TASLAK-ağırlıklı, iddia-YOK.
- K5c: 5-tavan (bant/bildirim/heterojenite/zaman/paywall); kayıt: va195-cozum5-k5c-tavan.md → 1563.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro bant-kutbu (Breit-LoA + grup-ns) bireysel-ayrışmaya-taşınamıyor (su/REE/k-eşleşmesi-YOK; POWERS-henüz-sonuçsuz).
- AT-kutbu heterojen (Fothergill-kalıcı vs Siroux-ns-tavanlı) → evrensel-adaptasyon-YOK, bireysel-heterojenite-VAR.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Killer-yok (seri-ayrışma-YOK). → **VA-195 AJAR-SÜRER (bant-koşullu + heterojen-adaptasyon; ÇÖZÜLMEDİ)** (1564). Revival: POWERS-sonuçları + seri-DLW+DXA + su-bölmesi.

## 6. K13 SONCU

| Ö1 (bireysel-eşleşme-yok) | ✅ **TUTTU** | POWERS-sonuçsuz + su-bölmesi-YOK |
| Ö2 (tam-metin-kısmi) | ❌ **YANLIŞ-kısmi** | Hiçbiri-açılamadı (Siroux-da-kapalı; POWERS-protokol-açık-sonuç-değil) |
| Ö3 (whoosh-yok) | ✅ **TUTTU** | joint-0/3 |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | AT-ns + %47 + kalıcılık-karşıtı |
| Ö5 (bant-teyidi) | ✅ **TUTTU** | LoA-121-274-Fig-düzeyinde |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku-gerçekleşmedi-daha-kötü — hiçbiri-açılmadı |
| Kendi hatam | Ö2-iyimserdim | Paywall-derinliğini-hafife-aldım; TASLAK-oranı-%33 |

## 7. YENİ İDDİALAR (1560+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1560 | Breit-bant-teyidi (LoA-121-274; %CR-4.5-10.3; R²-0.911-0.982; grup-ns) | D1/E1 | katkılı (bant) | kanıtlı |
| 1561 | Hall-k + Fothergill-kalıcılık (k-%38.9-67.4; −499±207; öngörü-null-r−0.10) | D9 | korele (grup + heterojen) | kanıtlı |
| 1562 | POWERS-seri-tasarım-girdisi (n205; 14-gün-DLW; T0-%7; T4/T12; sonuç-YOK) | D0 | korele (tasarım) | belirsiz (tasarım) |
| 1563 | 5-tavan (bant/bildirim/heterojenite/zaman/paywall; TASLAK-oranı-%33) | D9 | korele (tavan) | kanıtlı (tavan) |
| 1564 | T396 ara-hüküm: VA-195 AJAR-SÜRER (bant-koşullu; çözülmedi) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-195'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T387 yeniden-okunmadı; T387-kesitleri-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-396-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va195-cozum5-*.md` (6 yeni; 2 TASLAK) · `02_LITERATUR/iddia-defteri.md` (1560+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · omurga + T387 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** paywall-derinliği (%33-TASLAK); grup-k=bireysel-k; bant-altı-iddia-yasağı; tek-kol-paket; preprint-tavanı.
