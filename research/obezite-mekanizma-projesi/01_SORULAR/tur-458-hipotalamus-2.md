# TUR 458: HİPOTALAMUS-2 — TANİSİT-ERK-REVİVAL (BALLAND) + RAPAMİSİN-TEK-DOZ PLATOSU (AgRP-KÖPRÜSÜZ); AÇIK

`#VA-H` `#tanisit` `#rapamisin` `#set-point`

**Tarih:** 2026-11-06
**Hedef:** T457-L1 borcunu kapat (tanisit-ERK revival) + rapamisin set-point korsanı; AgRP-köprüsü eksik → açık-sürer.
**Tanımlar:** §0 (revival-kriteri + plato-kriteri + köprü-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: ERK-kapısı-Fig + 74gün-plato + AgRP-ölçülmedi → SÜRER. H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1817-1819 (disk-doğrulamalı: 1814 tekil → 1817 tekil, max 1819; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T458-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Revival-kriteri-1
- **Operasyonel tanım:** Borçlu L1, HTML-tam-metin + Fig-sayısı + PMID-doğrulamasıyla kapanır; primer-kapalıysa fallback-açık-kaynakla kapanır (köprü-şeffaf).
- **Ölçüm:** ERK-bağımlı-salım + DIO-blokajı + PMID-hitCount.

### Plato-kriteri-2
- **Operasyonel tanım:** Tek-doz sonrası kazanç-hızı bazala-dönüp düzey-farkı ≥15gün sürerse set-point-kayması; AgRP-tonu ölçülmedikçe köprüsüz.
- **Ölçüm:** Gün-3–74 eğri-farkı + yoke-rebound + santral-tekrar.

## 1. K13 ÖN-KAYIT

### Ö1 — L1-revival kapanır (HTML-fallbackla) · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö2 — Rapamisin-plato kaydı açılır (AgRP-köprüsüz) · güven: orta-yüksek (%65) · doğrulama: Fig-kaydı
### Ö3 — Falsifikatör ateşlenmez · güven: yüksek (%75) · doğrulama: killer-YOK
### En çok yanlış: Ö1-yönü — HTML-de-kapalı (taslak-çıkar).
### Taban-oran: revival-sınıfı; Ö3 %75.
### FALSİFİKATÖR: ERK-kapısı + 74gün-plato + AgRP-ton-ölçümü → KAPANIR; köprüsüz/borç → SÜRER.

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** bu tur revival-turudur; aleyhte-ayak = T457-K5 (Wu-null) aynen-korunur, yeni-K5-tarama ayrıca-değil (kapsam-kilidi).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1817+ takibi.
- **Bağımsız mı:** evet — 2 kayıt (ayrı yollar).
- **Yanlış varsayımlar:** (a) primer-açılır (kapalı-çıktı-fallback-kurtardı); (b) plato=AgRP-kanıtı (köprü-atıf-tavanı); (c) PDF-çalışır (4-tur-bozuk). Ucuz alternatif: Bolborea-kapısı önce yoklandı.
- **Revizyon:** Primer-kapalı → Balland-fallback ile revival-kapatıldı; AgRP-köprüsü borç-olarak-kaydedildi. Plan revize edildi.

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Balland-2014 ERK-kapısı (Bolborea-primer-kapalı) | revival-Fig |
| L4 | Hebert-2014 rapamisin-platosu | plato-Fig |

## 5. SONUCU

### 5.1 Kayıt
- L1: DIO-blokaj + U0126-tutma + BOS-geçiş-gerekliliği → 1817 (L1-borcu-kapandı; Bolborea-primeri hâlâ-kapalı).
- L4: Gün-3–74 plato + yoke-rebound-YOK + santral-15gün ama AgRP-ÖLÇÜLMEDİ → 1818 (köprüsüz).

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **VA-H AÇIK** (1819).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | fallback-kapattı |
| Ö2 | ✅ **TUTTU** | plato-köprüsüz |
| Ö3 | ✅ **TUTTU** | killer-YOK |
| En çok yanlış | Ö1 | Korku-gerçekleşmedi — HTML-kurtardı |
| Hatam | Yok | Üç-öngörü-tuttu |

## 7. YENİ İDDİALAR (1817-1819)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1817 | Tanisit-ERK-kapısı | D2/E4 | katkılı | kanıtlı (tavanlı) |
| 1818 | Rapamisin-platosu | D2/E3 | katkılı (tavanlı) | kanıtlı (tavanlı) |
| 1819 | T458 ara-hüküm | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-H'ye betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1817+, ÖNCE-YAZILDI) · `01_SORULAR/tur-458-*.md` · `02_LITERATUR/kayitlar/vaH-tanisit-L1.md` + `vaH-rapamisin-L4.md` (2 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** Bolborea-primeri-hâlâ-kapalı; AgRP-köprü-borcu; ~300x-doz-tavanı; supplement-PDF-borcu.
