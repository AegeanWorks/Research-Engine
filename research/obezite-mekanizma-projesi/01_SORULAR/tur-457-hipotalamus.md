# TUR 457: HİPOTALAMUS — MC4R-SİL-TRAFİĞİ + PVH→AgRP AMPLİFİKATÖRÜ + POMC-DIO3-NULL (TANİSİT-ERK BORÇLU); AÇIK

`#VA-H` `#MC4R` `#AgRP` `#DIO3` `#K5`

**Tarih:** 2026-11-06
**Hedef:** Hipotalamus üçgeni (sil-trafik + regain-amplifikatörü + T3-tavanı); tanisit-ERK-kolu borçlu → açık-sürer.
**Tanımlar:** §0 (sil-trafik-kriteri + devre-amplifikatör-kuralı + T3-naif-tavan-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: trafik+amplifikatör-var + T3-naif-tutmaz + L1-eksik → SÜRER. H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1813-1816 (disk-doğrulamalı: 1810 tekil → 1814 tekil, max 1816; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T457-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Sil-trafik-kriteri-1
- **Operasyonel tanım:** MC4R sil-giriş/çıkış dengesi (MRAP2-giriş + tonik-Ub/BBSome-çıkış); invers-agonist çıkışı kapatır.
- **Ölçüm:** sil-birikim-katı + BBSome-bağımlılığı.

### T3-naif-tavan-kuralı-2
- **Operasyonel tanım:** Gelişimsel-T3-fazlalığı + hiperfaji + düşük-Pomc/Leptin-sinyali ama 18hf-kilo/EE-normal + BAT-telafisi → naif "T3↑→yağ↑" tutmaz.
- **Ölçüm:** 18hf-ağırlık/kompozisyon/EE + BAT-aktivasyonu.

## 1. K13 ÖN-KAYIT

### Ö1 — Tanisit-ERK kaydı açılır · güven: orta (%55) · doğrulama: Fig-kaydı
### Ö2 — MC4R-sil-trafik kaydı açılır · güven: orta-yüksek (%65) · doğrulama: Fig-kaydı
### Ö3 — AgRP-amplifikatör kaydı açılır (PNN/HFD-eksik) · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: DIO3/T3-null · güven: orta (%60) · doğrulama: K5 ≥1 Fig-kaydı
### En çok yanlış: Ö1-yönü — PDF-aracı-çalışır (bozuk-çıkar).
### Taban-oran: devre-sınıfı; Ö4 %60.
### FALSİFİKATÖR: ERK-taşıma + sil-kilit + amplifikatör-PNN-köprüsü + T3-persist → KAPANIR; trafik/amplifikatör/tavan/borç → SÜRER.

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Wu-POMC-Dio3-KO, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1813+ takibi.
- **Bağımsız mı:** evet — 3 dosya (L1-borç-ayrı-revival).
- **Yanlış varsayımlar:** (a) PDF-her-zaman-açılır (araç-tavanı ×3-tur); (b) T3-fazlalığı=adiposite (BAT-telafi-tavanı); (c) amplifikatör=PNN-kanıtı (köprü-eksik). Ucuz alternatif: HTML-kolu önce denendi.
- **Revizyon:** L1 iki-denemede PDF-aracına-takıldı → BORÇLANDIRILDI (1813-1815 ile tur-kapatıldı, L1-revival-sonraki-tura). Plan revize edildi.

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Tanisit-ERK | BORÇLU (2×PDF-aracı-hatası) |
| L2 | Ojeda-2025 MC4R-sil | trafik-Fig |
| L3 | Grzelka-2023 amplifikatör | devre-Fig |
| K5 | Wu POMC-Dio3-KO | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L1: BORÇLU → iddia-üretilmedi (revival).
- L2: tonik-Ub/BBSome-çıkış + AgRP-kapatma/8-25× → 1813.
- L3: PVH-TRH→AgRP güçlenme (PNN/HFD-eksik) → 1814.
- K5: 18hf-null + BAT-telafisi → 1815.

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **HİPOTALAMUS AÇIK** (1816).

## 6. K13 SONCU

| Ö1 | ❌ **BORÇLU** | araç-hatası (2×) |
| Ö2 | ✅ **TUTTU** | sil-trafik |
| Ö3 | ✅ **TUTTU** | amplifikatör (köprüsüz) |
| Ö4 | ✅ **TUTTU** | Dio3-null |
| En çok yanlış | Ö1 | Doğru-tahmin — borç-çıktı |
| Hatam | Ö1-iyimserdim | PDF-güvendim; HTML-fallback-da-araca-takıldı |

## 7. YENİ İDDİALAR (1813-1816)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1813 | MC4R-sil-trafiği | D1/E4 | katkılı | kanıtlı (tavanlı) |
| 1814 | AgRP-amplifikatörü | D2/E3 | katkılı (tavanlı) | kanıtlı (tavanlı) |
| 1815 | K5-Dio3-null | D6/E4 | korele (aleyhte) | kanıtlı |
| 1816 | T457 ara-hüküm | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-H'ye betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1813+, ÖNCE-YAZILDI) · `01_SORULAR/tur-457-*.md` · `02_LITERATUR/kayitlar/vaH-*.md` (3 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** L1-eksik-kapanış-riski; IMCD3-hat-tavanı; PNN-köprü-eksikliği; gelişimsel-KO-tavanı.
