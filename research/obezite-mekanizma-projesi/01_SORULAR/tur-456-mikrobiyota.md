# TUR 456: VA-166 — MİKROBİYOTA (SERİ-VAR + FMT-NULL + LİF-AYRIŞMA + GF-NULL); AÇIK

`#VA-166` `#mikrobiyota` `#FMT` `#lif` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-166 (ülke-diversite serisi + lean-FMT + lif/SCFA + GF-gecikme); açık-sürer.
**Tanımlar:** §0 (es-seri-kriteri + nedensel-negatif-kuralı + ayrışma-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: es-seri-YOK + FMT-null + GF-null + kilo-NS → SÜRER. H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1808-1812 (disk-doğrulamalı: 1805 tekil → 1810 tekil, max 1812; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T456-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Es-seri-kriteri-1
- **Operasyonel tanım:** Ülke-mikrobiyota-serisi × obezite-serisi eş-zamanlı (≥2 ortak-nokta); göç-serisi tek-başına Z1-kapatmaz.
- **Ölçüm:** diversite/B-P + ortak-nokta-sayımı (0=yokluk).

### Nedensel-negatif-kuralı-2
- **Operasyonel tanım:** Randomize-FMT kilo-nullu nedensel-negatiftir (D2); GF-gecikme-adipozite-nullu aleyhtedir.
- **Ölçüm:** %TWL/%EBMIL + eWAT + kolonizasyon-tamamı.

## 1. K13 ÖN-KAYIT

### Ö1 — Ülke-sekuler-seri bulunamaz (göç-serisi-bulunur) · güven: yüksek (%70) · doğrulama: Fig-kaydı
### Ö2 — Lean-FMT-null çıkar · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö3 — Lif/SCFA ayrışması çıkar (insülin-up/kilo-NS) · güven: orta (%55) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: GF-null · güven: orta-yüksek (%65) · doğrulama: K5 ≥1 Fig-kaydı
### En çok yanlış: Ö3-yönü — lif-kilo-verir (ayrışma-çıkar).
### Taban-oran: seri-sınıfı; Ö4 %65.
### FALSİFİKATÖR: Es-seri + FMT-koruma + lif-kilo + kolonizasyon-persist → KAPANIR; yokluk/null/ayrışma → SÜRER.

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Ebert-2024, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1808+ takibi.
- **Bağımsız mı:** evet — 4 kayıt (ayrı yollar).
- **Yanlış varsayımlar:** (a) göç-serisi=ülke-serisi (kapsam-tavanı); (b) SCFA-up=kilo-down (kompartman-tavanı: fekal-up/plazma-NS); (c) cerrahi-zemin=FMT-zemini (tavan-karışımı). Ucuz alternatif: göç-kolu önce okundu.
- **Revizyon:** Plan aynen koşuldu; revizyon gerekmedi.

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Vangay-2018 göç-serisi | seri-Fig |
| L2 | Lahtinen-2022 lean-FMT-null | RCT-Fig |
| L3 | Omary-2025 lif-ayrışması | RCT-Fig |
| K5 | Ebert-2024 GF-null | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L1: göç-serisi VAR, ülke-es-seri YOK → 1808.
- L2: 18ay +0.1pp p=.99 → 1809 (nedensel-negatif).
- L3: M-değeri p=.032 ama DEXA/EE/kilo NS → 1810 (ayrışma).
- K5: adipozite-NS + glukoz-bozuk (pozitif-kontrol) → 1811.

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **VA-166 AÇIK** (1812).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | es-seri-YOK |
| Ö2 | ✅ **TUTTU** | FMT-null |
| Ö3 | ✅ **TUTTU** | ayrışma-tahmini-doğru |
| Ö4 | ✅ **TUTTU** | GF-null |
| En çok yanlış | Ö3 | Korku-gerçekleşmedi — ayrışma-çıktı |
| Hatam | Yok | Dört-öngörü-tuttu |

## 7. YENİ İDDİALAR (1808-1812)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1808 | Göç-serisi | D9/E4 | korele (kısmi) | kanıtlı (tavanlı) |
| 1809 | FMT-null | D2/E4 | korele (null) | kanıtlı |
| 1810 | Lif-ayrışması | D2/E1 | katkılı (tavanlı) | kanıtlı (tavanlı) |
| 1811 | K5-GF-null | D6/E4 | korele (aleyhte) | kanıtlı |
| 1812 | T456 ara-hüküm | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-166'ya betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1808+, ÖNCE-YAZILDI) · `01_SORULAR/tur-456-*.md` · `02_LITERATUR/kayitlar/va166-*.md` (4 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** göç≠ülke-kapsamı; fekal≠plazma-SCFA; tek-infüzyon-tavanı; erkek-fare-tavanı.
