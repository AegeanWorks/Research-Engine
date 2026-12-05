# TUR 450: VA-140 — REPLİKASYON-AVI 2 (SİTASYON-0 + HCN-ORTOGONAL + FİKSASYON-TAVANI; AÇIK-SÜRER)

`#VA-140` `#Raman` `#siyanür` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-140 (Severi-2021 Raman siyanür bandı bağımsız replikasyon avı; ortogonal HCN + fiksasyon-tavanı; VA-140 açık-sürer).
**Kullanılan operasyonel tanımlar:** §0 (replikasyon-seri-kriteri + fiksasyon-tavan-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: bağımsız-Raman-0 + ortogonal-doku-YOK → SÜRER. H-kartı/envanter YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia yazılmaz. Peer kayıtlarına dokunulmadı.
**İlgili iddialar:** 1780-1784 (disk-doğrulamalı: 1777 tekil → 1782 tekil, max 1784; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-140-yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T450-satırı K0-birleştirme-kuralıyla.

---

## 0. TUR-KAPSAMLI TANIMLAR (okuma öncesi)

### Replikasyon-seri-kriteri-1
- **Operasyonel tanım:** Severi-2021'i ileri-atıfla izleyen bağımsız Raman + hipotalamik-eş-seri (≥2 zaman-noktası Fig/Tab; K10-bağlantısı).
- **Ölçüm:** forward-sitasyon taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Fiksasyon-tavan-kuralı-2
- **Operasyonel tanım:** 2130/2080 cm-1 siyanür ataması fikse-dokuda tek-başına geçerli sayılmaz; canlı-karşılaştırma + fiksatif-spektrumu gerekir.
- **Ölçüm:** SRS/Raman şiddet + spektral-şekil + morfoloji (n>300/koşul).

---

## 1. K13 ÖN-KAYIT (SWARM ÖNCESİ)

### Ö1 — Forward-sitasyonda bağımsız-Raman bulunur · güven: düşük (%30) · doğrulama: Fig-kaydı
### Ö2 — Severi yeniden-okumada Fig-borcu sürer · güven: yüksek (%75) · doğrulama: Fig-kaydı
### Ö3 — Ortogonal-HCN probu hipotalamus-dokusuna taşınamaz · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: fiksasyon-tavanı · güven: yüksek (%70) · doğrulama: K5 ayrı geçişte ≥1 Fig-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1-yönü — replikasyon-bulunur (0-çıkar).
### Taban-oran: replikasyon-avı; Ö4-kalibrasyonu %65.
### FALSİFİKATÖR: Bağımsız-Raman + canlı-HCN-doku → VA-140-KAPANIR-yönü; 0 + tavan → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA

- **K5 ayrı geçiş mi:** evet — K5 fiksasyon-tavanı (Ceconello) lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki kriter.
- **Chunk planı:** indeks-önce; hedef VA-140; çapraz-chunk 1780+ takibi.
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (ayrı yollar).
- **Trigger-vs-background:** Z1 (replikasyon-serisi) + Z6 (ortogonal-yol) ayrı ayaklarda.
- **Yanlış varsayımlar:** (a) atıf=replikasyon (bağlam-tavanı); (b) HCN-prob=doku-kanıtı (model-tavanı); (c) Raman=SRS (yöntem-tavanı). Ucuz alternatif: sitasyon-bağlamı önce okundu.
- **Revizyon:** L2 dosya-D0/E-kodu aynen alındı; L3 dosya-D1-hatası D8-olarak-düzeltildi (1782). Plan revize edildi, swarm koşuldu.

---

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Ubaldo-2024 BBB (Evans-3.5x; Raman-YOK) | sitasyon-bağlam |
| L2 | Severi-2021 yeniden-okuma (Fig-borcu) | tohum-Fig |
| L3 | Long-2018 MRP1-HCN (hücre; doku-YOK) | ortogonal-aday |
| K5 | Ceconello-2026 SRS-fiksasyon (n2325) | aleyhte-tavan |

## 5. SONUCU

### 5.1 Kayıt
- L1: barier-bağlam (BBB-geçirgen) ama replikasyon-0 → 1780.
- L2: tohum Fig-borcu + 6/7hf-tutarsızlık → 1781.
- L3: HCN-probu hücrede-çalışır, hipotalamus-dokusu-YOK → 1782 (D8-düzeltmeli).
- K5: fikse-tek-başına-atama-geçersiz → 1783.

### 5.2 K5 + falsifikatör
- En-güçlü-pro: HFD-BBB-geçirgenliği (bağlam).
- En-güçlü-tavan: replikasyon-0 + fiksasyon-tavanı.
- Falsifikatör: ATEŞLENMEDİ. Killer-yok. → **VA-140 AÇIK-SÜRER** (1784). Revival: bağımsız-Raman + canlı-HCN-doku.

## 6. K13 SONCU

| Ö1 (replikasyon-bulunur) | ❌ **YANLIŞ** | 0-sonuç |
| Ö2 (Fig-borcu-sürer) | ✅ **TUTTU** | tohum-tavanı |
| Ö3 (HCN-dokuya-taşınamaz) | ✅ **TUTTU** | hücrede-kalır |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | fiksasyon-tavanı |
| En çok yanlış | Ö1 | Doğru-tahmin — 0-çıktı |
| Kendi hatam | Ö1-iyimserdim | Atıfı-replikasyon-sandım; bağlam-ayrımı-korundu |

## 7. YENİ İDDİALAR (1780-1784; D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1780 | Ubaldo-BBB (Evans-3.5x; Raman-YOK) | D6/E4 | katkılı (tavanlı) | kanıtlı (tavanlı) |
| 1781 | Severi-yeniden-okuma (Fig-borcu) | D0/E4 | korele (tavan) | kanıtlı (tavanlı) |
| 1782 | MRP1-HCN (hücre; doku-YOK; D8-düzeltmeli) | D8/E3 | katkılı | kanıtlı (tavanlı) |
| 1783 | K5-fiksasyon-tavanı (n2325) | D0/E4 | korele (aleyhte) | kanıtlı |
| 1784 | T450 ara-hüküm: VA-140 AÇIK-SÜRER | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-140'a betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (canonical, 1780+, ÖNCE-YAZILDI) · `01_SORULAR/tur-450-*.md` · `02_LITERATUR/kayitlar/va140-*.md` (4 yeni) · `INDEX.md` DURUM · `AI-START-HERE.md` §2.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** L2-D0-kodu (yöntem-dışı); L3-dosya-D1-hatası (D8-düzeltildi); atıf-bağlam-çifte-sayım-riski (1780/1781-ayrıştı).
