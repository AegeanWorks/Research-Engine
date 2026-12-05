# TUR 452: VA-157 + VA-160 — MCAS-SERİ (KOD-ARTEFAKTLI) + YETİŞKİN-H2RA (DAR-BAĞLAM-NS); İKİSİ-DE-AÇIK

`#VA-157` `#VA-160` `#MCAS` `#H2RA` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-157 (MCAS pop-serisi + BMI kohortu) + VA-160 (yetişkin H2RA-kilo); ikisi-de-açık-sürer.
**Tanımlar:** §0 (kod-seri-kriteri + BMI-kompozisyon-kuralı + dar-bağlam-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: hasta-serisi-YOK + kompozisyon-YOK + birincil-NS → SÜRER. H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1789-1793 (disk-doğrulamalı: 1786 tekil → 1791 tekil, max 1793; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T452-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Kod-seri-kriteri-1
- **Operasyonel tanım:** ICD/kod-prevalans serisi ≠ konsensus-validasyonlu hasta-serisi; D89.40-NOS tek-başına MCAS-hastası sayılmaz.
- **Ölçüm:** yıllık kod/100b + validasyon-oranı (%2/%4/%10 senaryosu).

### BMI-kompozisyon-kuralı-2
- **Operasyonel tanım:** BMI baz-karakteristiği adipozite-sonlanımı değildir; DXA/BIA/yağ-kütlesi yoksa kompozisyon-hükmü YOK.
- **Ölçüm:** BMI + DXA/BIA + küme-farkı.

---

## 1. K13 ÖN-KAYIT

### Ö1 — MCAS-hasta-serisi bulunamaz (kod-serisi-bulunur) · güven: yüksek (%70) · doğrulama: Fig-kaydı
### Ö2 — MCAS-BMI kohortu kompozisyonsuz-null çıkar · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö3 — Yetişkin-H2RA izole-etki-verisi bulunamaz (dar-bağlam-RKÇ) · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: MC-tersi/null · güven: orta-yüksek (%65) · doğrulama: K5 ayrı geçişte ≥1 Fig-kaydı
### En çok yanlış çıkmasını beklediğim: Ö3-yönü — izole-H2RKÇ-bulunur (dar-bağlam-çıkar).
### Taban-oran: seri-sınıfı; Ö4-kalibrasyonu %65.
### FALSİFİKATÖR: Konsensus-hasta-serisi + DXA-kompozisyon + izole-H2-RKÇ → KAPANIR-yönü; artefakt/null/dar-bağlam → SÜRER.

---

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Goldstein-tersi, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1789+ takibi.
- **Bağımsız mı:** evet — 4 kayıt (ayrı yollar).
- **Yanlış varsayımlar:** (a) kod=hasta (validasyon-tavanı); (b) baz-BMI=sonlanım (kompozisyon-tavanı); (c) ranitidin=famotidin (ajan-tavanı). Ucuz alternatif: kod-tanımı + baz-tablo önce okundu.
- **Revizyon:** L2 dosya-E3-hatası E4-düzeltildi (1790). Plan revize edildi, swarm koşuldu.

---

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Aleman-2025 kod-serisi | seri-Fig |
| L2 | Häder-2023 BMI-kohortu | kohort-Fig |
| L3 | Ranjbar-2013 ranitidin-RKÇ | dar-bağlam-Fig |
| K5 | Goldstein-2020 MC-tersi | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L1: kod-serisi VAR (7.6x) ama hasta-serisi YOK → 1789.
- L2: BMI-null + kompozisyon-YOK → 1790 (E4-düzeltmeli).
- L3: birincil-NS + ikincil-nominal → 1791.
- K5: BMI-null + metabolik-ters → 1792.

### 5.2 K5 + falsifikatör
- En-güçlü-pro: kod-artışı + koğuş-RKÇ-tasarımı.
- En-güçlü-tavan: validasyon-YOK + kompozisyon-YOK + birincil-NS + ters-yön.
- Falsifikatör: ATEŞLENMEDİ. Killer-yok. → **VA-157 AÇIK + VA-160 AÇIK** (1793).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | kod-var-hasta-YOK |
| Ö2 | ✅ **TUTTU** | baz-only-null |
| Ö3 | ✅ **TUTTU-kısmi** | RKÇ-var-ama-dar-bağlam |
| Ö4 | ✅ **TUTTU** | MC-tersi |
| En çok yanlış | Ö3 | Doğru-tahmin — izole-YOK |
| Hatam | Ö3-iyimserdim | İzole-RKÇ-var-sandım; zemin-ayrımı-korundu |

## 7. YENİ İDDİALAR (1789-1793)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1789 | MCAS-kod-serisi (7.6x; validasyon-YOK) | D9/E4 | korele (yokluk) | kanıtlı (tavanlı) |
| 1790 | MCAS-BMI-null (E4-düzeltmeli) | D4/E4 | korele (null) | kanıtlı (tavanlı) |
| 1791 | Ranitidin-birincil-NS | D2/E2 | korele (zayıf) | kanıtlı (tavanlı) |
| 1792 | K5-MC-tersi | D4/E3 | korele (aleyhte) | kanıtlı |
| 1793 | T452 ara-hüküm: ikisi-de-AÇIK | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-157/160'a betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1789+, ÖNCE) · `01_SORULAR/tur-452-*.md` · `02_LITERATUR/kayitlar/va157-*.md` + `va160-*.md` (4 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** kod-hasta-karışma; E3/E4-sınırı (1790-düzeltildi); ajan-ikamesi (ranitidin≠famotidin).
