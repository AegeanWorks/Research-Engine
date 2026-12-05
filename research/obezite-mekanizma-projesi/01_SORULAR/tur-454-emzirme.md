# TUR 454: VA-164 — EMZİRME-SERİSİ + PROBIT-NULL + KARDEŞ-NULL (L3-BORÇLU); AÇIK

`#VA-164` `#emzirme` `#PROBIT` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-164 (emzirme süresi/eksklüzivite + formül-protein; PROBIT-RCT + sibling-FE; L3 PDF-araç-borcu → revival).
**Tanımlar:** §0 (seri-köprü-kriteri + RCT-null-kuralı + taslak-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: RCT-null + kardeş-sönme → SÜRER (sürücü-değil-yönü güçlenir ama formül-kolu-eksik → kapanış-YOK). H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1799-1802 (disk-doğrulamalı: 1796 tekil → 1800 tekil, max 1802; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T454-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Seri-köprü-kriteri-1
- **Operasyonel tanım:** 1999–2020 NHANES-serisi 1971–98 Fomon/Ross-köprüsü olmadan Z1-kapatmaz.
- **Ölçüm:** başlatma-% + süre-gün + köprü-nokta-sayımı.

### RCT-null-kuralı-2
- **Operasyonel tanım:** Küme-RCT ITT-adipozite-nullu nedensel-negatiftir (D1); gözlemsel-koruma bununla çürür.
- **Ölçüm:** ITT-BMI + FMI/FFMI + overweight-OR.

---

## 1. K13 ÖN-KAYIT

### Ö1 — Emzirme-serisi bulunur ama köprü-eksik · güven: yüksek (%70) · doğrulama: Fig-kaydı
### Ö2 — PROBIT-null çıkar · güven: orta-yüksek (%65) · doğrulama: Fig-kaydı
### Ö3 — Formül-protein-RCT kaydı açılır · güven: orta (%55) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: kardeş-null · güven: yüksek (%70) · doğrulama: K5 ≥1 Fig-kaydı
### En çok yanlış: Ö3-yönü — PDF-duvarı/araç-borcu (kısmi-çıktı).
### Taban-oran: seri-sınıfı; Ö4 %70.
### FALSİFİKATÖR: Köprülü-seri + PROBIT-koruma + formül-doz-yanıt + kardeş-persist → KAPANIR; null/sönme/borç → SÜRER.

---

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Colen-Ramey, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1799+ takibi.
- **Bağımsız mı:** evet — 3 dosya (L3-eksik-ayrı-revival).
- **Yanlış varsayımlar:** (a) seri=köprü (tavan); (b) gözlemsel-koruma=RCT (hiyerarşi-tavanı); (c) PDF-her-zaman-açılır (araç-tavanı). Ucuz alternatif: NHANES-kolu önce okundu.
- **Revizyon:** L3 üç-denemede PDF-aracı-bozuk → BORÇLANDIRILDI (1799-1801 ile tur-kapatıldı, L3-revival-sonraki-tura). Plan revize edildi.

---

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Amezcua-2025 NHANES-serisi | seri-Fig |
| L2 | Martin-2013 PROBIT-11.5y | RCT-Fig |
| L3 | Formül-protein-RCT | BORÇLU (3×PDF-aracı-hatası) |
| K5 | Colen-Ramey-2014 sibling-null | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L1: seri VAR, köprü YOK → 1799.
- L2: ITT-null (BMI +0.19, OR 1.18) → 1800 (nedensel-negatif).
- L3: BORÇLU → iddia-üretilmedi (revival).
- K5: −0.41→−0.14ns sönme → 1801.

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok (sürücü-değil-yönü güçlendi ama kapanış-kriteri L3-eksik). → **VA-164 AÇIK** (1802).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | köprü-YOK |
| Ö2 | ✅ **TUTTU** | ITT-null |
| Ö3 | ❌ **BORÇLU** | araç-hatası (3×) |
| Ö4 | ✅ **TUTTU** | sönme |
| En çok yanlış | Ö3 | Doğru-tahmin — borç-çıktı |
| Hatam | Ö3-iyimserdim | PDF-güvendim; HTML-fallback-da-araç-hatasına-takıldı |

## 7. YENİ İDDİALAR (1799-1802)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1799 | Emzirme-serisi | D3z/E4 | korele (kısmi) | kanıtlı (tavanlı) |
| 1800 | PROBIT-null | D1/E1 | katkılı (null) | kanıtlı |
| 1801 | K5-kardeş-null | D3/E1 | korele (aleyhte) | kanıtlı |
| 1802 | T454 ara-hüküm (L3-borçlu) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-164'e betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1799+, ÖNCE) · `01_SORULAR/tur-454-*.md` · `02_LITERATUR/kayitlar/va164-*.md` (3 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** L3-eksik-kapanış-riski (1802-borçlu); D3z-özbildirim-tavanı; Belarus-genelleme-tavanı.
