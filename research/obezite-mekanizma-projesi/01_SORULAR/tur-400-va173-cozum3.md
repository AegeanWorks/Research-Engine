# TUR 400: VA-173 — POP AJAR-ÇÖZÜM-3 TURU (LEGACY-MAKAS + GÜNCEL-YOKLUK + HU/WARNER/CASAS + K5-PRO + MESLEKİ-AYRIM; T391-KESİTİ-DIŞI)

`#VA-173` `#POP` `#AJAR-cozum3` `#DDT` `#güncel-pestisit`

**Tarih:** 2026-11-06
**Hedef:** VA-173 AJAR-çözüm-3 (T391/1536-1538-bağlam + T364-omurga): legacy-trend-makası + güncel-pestisit-kohort-avı + Hu/Warner/Casas-güncellemesi + K5-pro-karşıtı + mesleki/genel-ayrımı + 4-tavan. Üçüncü-AJAR-çözüm-turu (T391-kalıbı; T391 Hu/Warner/Casas-kesitleri yeniden okunmaz).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi legacy/güncel-ayrımı + mesleki-eşik-tanımı).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: güncel-pestisit-prospektif + eklemli → AJAR-GÜÇLENİR; legacy-makas-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + T391-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **MetS-tavanı:** Lee-Q4-MetS-kompoziti prospektif-adiposite-hanesine-taşınamaz. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1581+ (disk-doğrulamalı: 1580 tekil, max 1580).
**Sıra-güvenliği:** max-id + VA-173-yeni-dosya-yokluğu (va173-cozum3-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 35.9 KB sınırda; T400-satırı K0-T401-birleştirme-kuralıyla (T392-T399 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Legacy/güncel-ayrımı-3
- **Operasyonel tanım:** Legacy-OCP/PCB (persistan, yasaklı, düşen-seri) vs güncel-pestisit (glyphosate/neonicotinoid, idrar-serisi, joint-YOK) ayrımı; ortak-seri-YOKSA yokluk-hükmü.
- **Ölçüm:** hitCount + joint-sayımı + TASLAK-durumu (Chen-kapalı-TASLAK).

### Mesleki-eşik-3
- **Operasyonel tanım:** Tarım-toplumu-yüksek-maruziyet (Salinas-DDE-medyan-1129) vs genel-pop-arama-planı (NHANES ~2.5-5.7-kat-altı) ayrımı; doz-oranı-E-gerekçeli.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Eklemli-POP-seri + güncel-panel BULUNMAZ (joint-0-sürer) · güven: yüksek (%80) · doğrulama ölçütü: hitCount-1513-taraması
### Ö2 — Legacy-düşüş/obezite-artış-makası TEYİT-EDİLİR · güven: yüksek (%85) · doğrulama ölçütü: He/Li/Zhang-Fig
### Ö3 — Güncel-pestisit-prospektif-kohort BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: kohort-taraması
### Ö4 — Aleyhte BULUNACAK: DDE/HCB-pozitif + o,p'-DDT-pozitif + mesleki-erkek-zinciri · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Yaş/kohort/depo + DDE/HCB-vs-PCB + metS-tavanı karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4-yönü — PCB-null-ayrışması (karışım-tek-yön-sanı-yordum).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yirmi-yedinci); Ö4-kalibrasyonu %65 (T399'da AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Güncel-prospektif + eklemli → GÜÇLENİR; legacy-makas-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Hu/Warner/Casas + Salinas-erkek) + K5b null-karşıtı (PCB-null + INUENDO-null + Valvi-T3-null + CARDIA-ters-U) + K5c 4-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-173; çapraz-chunk iddia-no takibi (1581+; T391-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya (va173-cozum3-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (legacy-trend + makas) + Z2/Z4 (DDE/HCB + karışım + doz) + Z5 (yasak-doğal-deney + güncel-seri) ayrı ayaklarda; kesitsel-MetS prospektif-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) ayrı-düşüş=eklemli-kanıt (joint-tavanı); (b) kapalı-projeksiyon=veri (K12f-tavanı); (c) MetS-OR=adiposite-OR (kompozit-tavanı); (d) karışım-tek-yön (ayrışma-tavanı). Ucuz alternatif: He-Fig1 + Li-Tab2 + La-Merrill-Tab2 önce okunur.
- **Revizyon:** K5c'ye lipofilik-depo/BMI-ayar-sönümü eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | DDT/DDE/PCB-trend-NHANES (hitCount-1513; He/Li/Chen/Zhang) | legacy-makas |
| L2 | Güncel-pestisit-serum/kohort (glyphosate/neonicotinoid) | güncel (0) |
| L3 | Hu-mixture + Warner-MCS + Casas + Warner-2017 güncelleme | karışım |
| K5a | En-güçlü-pro (DDE/HCB + o,p'-DDT + Salinas-erkek) | aleyhte-çekirdek |
| K5b | Null-karşıtı (PCB-null + INUENDO + Valvi + CARDIA) | ayrım/tavan |
| K5c | 4-tavan (yaş/kohort/depo + DDE/HCB-vs-PCB + legacy/güncel + metS) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va173-cozum3-*.md` (6 dosya; 1 TASLAK-bileşenli). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: legacy-makas-TEYİT (He-DDT->%99 + Li-DDE-−%55 + Zhang-obezite-%15→%42.4; joint-0; Chen-TASLAK); kayıt: va173-cozum3-legacy-trend.md → 1581.
- L2: güncel-YOK (prospektif-BMI-kohortu-0; joint-seri-0; Zhang-Sheyang/Deng-Guangzhou-seri-VAR-sonlanım-YOK); kayıt: va173-cozum3-guncel-pestisit.md → 1582.
- L3: Hu-1.76 + Warner-MCS-1.56/β-HCH + Casas-0.15 (karışım-ayrışmaz; Salinas-özgüllü); kayıt: va173-cozum3-hu-warner-casas.md → 1583.
- K5a: DDE/HCB-pozitif (HCB-+0.31; o,p'-DDT-+0.59; DDE-+0.12) + PCB-null-aynı-Fig; kayıt: va173-cozum3-k5-pro-karsiti.md → 1584.
- Mesleki/genel: Salinas-erkek-zinciri (7y-null→9y/12y-pozitif) vs INUENDO-null (4-estimat-NS) + doz-2.5-5.7-kat + metS-tautoloji-dışı; kayıt: va173-cozum3-mesleki-genel.md → 1584-bağlamı.
- K5c: 4-tavan → aleyhte-sütunlarda (kayıt: va173-cozum3-k5c-tavan.md).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro DDE/HCB/o,p'-DDT-kutbu + Salinas-erkek-zinciri puberte-dirençli AMA genel-pop-INUENDO-null + PCB-null-aynı-meta + Valvi-T3-null + CARDIA-ters-U → yön-karışık, doz-bağımlı.
- Legacy-makas-sürer (düşüş × artış) + güncel-joint-YOK → Z1-tavanlı.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Killer-yok (güncel-prospektif-0 + eklemli-0). → **VA-173 AJAR-SÜRER (legacy-makas + karışık-yön; ÇÖZÜLMEDİ)** (1585). Revival: güncel-pestisit-prospektif + eklemli-seri + doz-ayrışması.

## 6. K13 SONCU

| Ö1 (eklemli-yok) | ✅ **TUTTU** | hitCount-1513 + joint-0 |
| Ö2 (makas-teyidi) | ✅ **TUTTU** | He->%99 + Li-−%55-Fig-düzeyinde |
| Ö3 (güncel-yok) | ✅ **TUTTU** | kohort-0 + joint-0 |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | DDE/HCB + o,p'-DDT + Salinas-erkek |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 4-tavan |
| En çok yanlış çıkmasını beklediğim | Ö4-yönü | Korku-gerçekleşmedi — PCB-null-ayrıştı-beklenen-yönde |
| Kendi hatam | Yok-yönde | Karışım-taraması-temiz; joint-kuralı-korundu |

## 7. YENİ İDDİALAR (1581+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1581 | Legacy-makas-teyidi (He-DDT->%99; Li-DDE-−%55; Zhang-%15→%42.4; joint-0) | D9/E4 | korele (makas) | kanıtlı |
| 1582 | Güncel-pestisit-YOK (prospektif-kohort-0; joint-seri-0; seri-VAR-sonlanım-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1583 | Hu/Warner/Casas-karışım (1.76; MCS-1.56; Casas-0.15; Salinas-özgüllü) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1584 | K5-pro-karşıtı + mesleki-ayrım (HCB-+0.31; o,p'-DDT-+0.59; Salinas-erkek vs INUENDO-null) | D3/E1 | korele (karışık) | kanıtlı |
| 1585 | T400 ara-hüküm: VA-173 AJAR-SÜRER (makas + karışık-yön) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-173'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T391 yeniden-okunmadı; T391-kesitleri-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-400-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va173-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1581+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · omurga + T391 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** joint-0; K12f-kapalı-projeksiyon; MetS-kompoziti; karışım-ayrışmazlığı; doz-özgüllüğü.
