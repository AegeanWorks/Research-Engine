# TUR 398: VA-197 — DÖNGÜ-BİTİŞİ AJAR-ÇÖZÜM-5 TURU (ALIM-SABİT-0/10 + KESİNTİ-EE-0 + YAPIŞMA-DOZ-EE-SİZ + G11-YAPISAL; T389-KESİTİ-DIŞI)

`#VA-197` `#döngü` `#AJAR-cozum5` `#yapışma` `#G11`

**Tarih:** 2026-11-06
**Hedef:** VA-197 AJAR-çözüm-5 (T389/1530-1532-bağlam + T377-omurga): alım-sabit-plato-avı + kesinti-sırası-alım+EE + yapışma-doz-yanıtı + Horn/S-LiTE/ikiz-güncelleme + G11-yapısal-eşleşme + 5-tavan. Beşinci-AJAR-çözüm-turu (T389-kalıbı; T389 Horn/S-LiTE/ikiz-kesitleri yeniden okunmaz).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tanimlar.md döngü/bitiş-nedeni + tur-içi plato-kriteri).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: tartılı-alım + DLW + EMA-eş-ölçümlü-plato → R1-ELENİR; yapışma-ayrışması → R1-daralır; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + T389-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** alım-sabit-plato + G11-mekanik-kayıtları TASLAK-ağırlıklı (D4/E3; iddia-tavanlı). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1571+ (disk-doğrulamalı: 1570 tekil, max 1570).
**Sıra-güvenliği:** max-id + VA-197-yeni-dosya-yokluğu (va197-cozum5-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 35.9 KB sınırda; T398-satırı K0-T399-birleştirme-kuralıyla (T392-T397 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONAL TANIMLAR (okuma öncesi)

### Alım-sabit-plato-kriteri-5
- **Operasyonel tanım:** Tartılı-alım-sabit tutulurken ≥2-hafta-tartı-durağanlığı (bant-koşullu; DLW/EMA-eş-ölçümlü; 0/10-taraması).
- **Ölçüm:** belge-sayımı (x/10) + alım-kaydı + EE-eş-ölçümü; biri-eksikse plato-hükmü-YOK.

### Bitiş-nedeni-fenotipi-5
- **Operasyonel tanım:** Plato (alım-sabit + tartı-durağan) vs bırakma (kesinti/yapışma-bozulma + alım-yükselme) ayrımı; G11-kronoloji-eşleşmeli.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Alım-sabit-plato-belgesi BULUNMAZ (0/10-sürer) · güven: yüksek (%85) · doğrulama ölçütü: L1-tarama
### Ö2 — Kesinti-sırası-alım+EE-serisi BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: kohort-taraması
### Ö3 — Yapışma-doz-yanıtı R1-yönünde-ama-EE-siz BULUNUR · güven: orta (%60) · doğrulama ölçütü: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: ilaç-kesinti-mekanizmasız-regain + Dulloo-tavanlı-PRO · güven: yüksek (%70) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Bant-penceresi + Dulloo-tavanı karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö3 — EE-eş-ölçümlü-ayak-çıkar (POWERS-benzeri-döngü).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yirmi-beşinci); Ö4-kalibrasyonu %70 (T397'de AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Eş-ölçümlü-plato → R1-ELENİR; yapışma-ayrışması → R1-daralır; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (yapışma-doz + kesinti-regain) + K5b R1-karşıtı (mekanizmasız-regain + Dulloo-tavanlı) + K5c 5-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + tanimlar.md döngü/bitiş-nedeni; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-197; çapraz-chunk iddia-no takibi (1571+; T389-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya (va197-cozum5-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (döngü-trendi) + Z2/Z4 (plato + yapışma + doz) + Z5 (kesinti-doğal-deney + Dulloo) ayrı ayaklarda; yapışma-korelasyonu nedensellik sayılmayacak.
- **Yanlış varsayımlar:** (a) regain-eğrisi=bitiş-nedeni (neden-tavanı); (b) yapışma-farkı=alım-farkı (ölçüm-tavanı); (c) kesinti-regain=R1-kanıtı (mekanizma-tavanı); (d) yapısal-eşleşme=mekanik-kanıt (eşleşme-tavanı). Ucuz alternatif: SURMOUNT-4-Fig1 + Arroyo-Tab2 + Dulloo-özet önce okunur.
- **Revizyon:** K5c'ye G11-yapısal-vs-mekanik ayrımı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | L1-21677-hit + alım-sabit-plato (0/10) | plato-belgesi |
| L2 | SURMOUNT-4 + STEP-4 + STEP-1-ext + Look-AHEAD kesinti-kolu | kesinti-EE |
| L3 | Arroyo-7-eşik + NWCR-Goldstein + Look-AHEAD-yapışma + Dulloo | yapışma-doz |
| K5a | En-güçlü-pro (yapışma-R1-yönü + kesinti-regain) | aleyhte-çekirdek |
| K5b | R1-karşıtı (mekanizmasız-regain + Dulloo-tavanlı-PRO) | ayrım/tavan |
| K5c | 5-tavan (alım-kaydı + EE + bant + kesinti + Dulloo) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va197-cozum5-*.md` (6 dosya; 2 TASLAK-ağırlıklı). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: alım-sabit-plato-0/10 (Fig-doğrulanmış-belge-YOK; TASLAK-ağırlıklı); kayıt: va197-cozum5-alim-sabit-plato.md → 1571.
- L2: kesinti-EE (4-Fig-kohort; alım+EE-eş-ölçüm-0; SURMOUNT-+%14.0 + STEP-4 + STEP-1-ext-2/3 + Look-AHEAD); kayıt: va197-cozum5-kesinti-ee.md → 1572.
- L3: yapışma-doz (n6025; Arroyo-7-eşik; EE-eş-ölçüm-0; R1-yönünde-EE-siz); kayıt: va197-cozum5-yapisma-doz.md → 1573.
- Horn/S-LiTE/ikiz-güncelleme + G11-yapısal (mekanik-atıf-YOK; bant-yapısal-VAR); kayıtlar: va197-cozum5-horn-slite-ikiz.md + va197-cozum5-g11-eslesme.md → 1574.
- K5c: 5-tavan → aleyhte-sütunlarda (kayıt: va197-cozum5-k5c-tavan.md).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro yapışma-doz-yanıtı R1-yönünde-sıralanıyor AMA EE/adaptasyon-hiçbir-ayakta-eş-ölçülmedi → doğrudan-falsifikasyon-YOK.
- Kesinti-regain-mekanizmasız (R1/R3-aynı-eğri); alım-sabit-plato-belgesi-YOK; Dulloo-tavanlı-PRO (n12-abstract).
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Killer-yok (eş-ölçüm-YOK). → **VA-197 AJAR-SÜRER (yapışma-R1-yönlü + EE-açık; ÇÖZÜLMEDİ)** (1575). Revival: tartılı-alım + DLW + EMA-eş-ölçümlü-döngü-kohortu.

## 6. K13 SONCU

| Ö1 (plato-belge-yok) | ✅ **TUTTU** | 0/10-Fig-düzeyinde |
| Ö2 (kesinti-EE-yok) | ✅ **TUTTU** | 4-kohort-0-eş-ölçüm |
| Ö3 (yapışma-R1-yönlü-EE-siz) | ✅ **TUTTU** | n6025 + EE-0 |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | mekanizmasız-regain + Dulloo-tavanlı |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 5-tavan |
| En çok yanlış çıkmasını beklediğim | Ö3 | Korku-gerçekleşmedi — EE-ayak-çıkmadı |
| Kendi hatam | Yok-yönde | Eş-ölçüm-taraması-temiz; R1-daralması-korundu |

## 7. YENİ İDDİALAR (1571+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1571 | Alım-sabit-plato-0/10 (Fig-belge-YOK; TASLAK-ağırlıklı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1572 | Kesinti-EE (4-Fig-kohort; alım+EE-0; mekanizmasız-regain) | D1/D2 | korele (regain) | kanıtlı |
| 1573 | Yapışma-doz-R1-yönlü-EE-siz (n6025; Arroyo-7-eşik; EE-0) | D3 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1574 | Horn/S-LiTE/ikiz-güncelleme + G11-yapısal (mekanik-atıf-YOK) | D9 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1575 | T398 ara-hüküm: VA-197 AJAR-SÜRER (yapışma-R1 + EE-açık) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-197'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T389 yeniden-okunmadı; T389-kesitleri-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-398-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va197-cozum5-*.md` (6 yeni; 2 TASLAK-ağırlıklı) · `02_LITERATUR/iddia-defteri.md` (1571+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · omurga + T389 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** alım-kaydı-YOK; EE-eş-ölçümsüzlük; bant-penceresi; kesinti-mekanizmasızlığı; Dulloo-tavanı.
