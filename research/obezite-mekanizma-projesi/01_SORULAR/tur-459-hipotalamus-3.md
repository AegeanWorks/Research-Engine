# TUR 459: HİPOTALAMUS-3 — GHRELİN-mTOR-AgRP KÖPRÜSÜ KURULDU + RYGB GHRELİNSİZ-FAYDA (GHRELİN-GEREKMEZ); AÇIK

`#VA-H` `#ghrelin` `#AgRP` `#RYGB` `#K5`

**Tarih:** 2026-11-06
**Hedef:** AgRP-köprü borcunu kapat (ghrelin→mTOR→AgRP/NPY) + ghrelin-gereklilik tavanı; köprü-kuruldu-ama-ghrelin-gerekmez → açık-sürer.
**Tanımlar:** §0 (köprü-kriteri + gereklilik-tavan-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: köprü-Fig + RYGB-ghrelinsiz-fayda → SÜRER (ghrelin-kolu-amplifikatör-değil-modülatör). H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1820-1822 (disk-doğrulamalı: 1817 tekil → 1820 tekil, max 1822; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T459-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Köprü-kriteri-1
- **Operasyonel tanım:** Ghrelin-ICV-oreksi + mTOR-yolağı-2sa + AgRP/NPY-ISH-up + rapamisin-öntedavi-normalizasyonu aynı Fig-setinde → köprü-kuruldu.
- **Ölçüm:** p-yön + ISH-yön + blokaj-yönü (gram-tablosuz-yön-hükmü).

### Gereklilik-tavan-kuralı-2
- **Operasyonel tanım:** Hipoghrelinemide RYGB-faydasının korunması + RYGB-ghrelin-artışı → ghrelin-düşüşü-gerekmez.
- **Ölçüm:** alım/ağırlık/OGTT/karaciğer-yönü + ghrelin-yönü.

## 1. K13 ÖN-KAYIT

### Ö1 — AgRP-köprüsü kurulur (Martins-HTML) · güven: orta-yüksek (%65) · doğrulama: Fig-kaydı
### Ö2 — Ghrelin-gereksiz çıkar (RYGB-korunur) · güven: orta (%55) · doğrulama: Fig-kaydı
### Ö3 — Falsifikatör ateşlenmez · güven: yüksek (%75) · doğrulama: killer-YOK
### En çok yanlış: Ö2-yönü — ghrelin-gerekli-çıkar (RYGB-bozulur).
### Taban-oran: köprü-sınıfı; Ö3 %75.
### FALSİFİKATÖR: Köprü + ghrelin-gerekir + AgRP-ton-set-point → KAPANIR; köprülü-ama-gereksiz → SÜRER.

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Liang-2022, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1820+ takibi.
- **Bağımsız mı:** evet — 2 kayıt (ayrı yollar).
- **Yanlış varsayımlar:** (a) rapamisin-tek-başına-anorektik (NS-çıktı-1819-öncesi-1820de-doğrulandı); (b) RYGB-ghrelin-düşürür (yükseltiyor); (c) köprü-set-pointi-kapatır (ghrelin-modülatör-tavanı). Ucuz alternatif: HTML-kolu önce yoklandı.
- **Revizyon:** Plan aynen koşuldu; revizyon gerekmedi.

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Martins-2012 ghrelin-mTOR-AgRP | köprü-Fig |
| K5 | Liang-2022 hipoghrelinemik-RYGB | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L1: oreksi + 2sa-mTOR + AgRP/NPY-up + rapamisin-normalizasyonu → 1820 (T458-AgRP-borcu-kapandı; T457-revival-üstü-ikinci-köprü).
- K5: RYGB-fayda-korunur + ghrelin-yükselir → 1821 (ghrelin-gerekmez).

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **VA-H AÇIK** (1822).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | köprü-kuruldu |
| Ö2 | ✅ **TUTTU** | gereksiz-doğru-tahmin |
| Ö3 | ✅ **TUTTU** | killer-YOK |
| En çok yanlış | Ö2 | Korku-gerçekleşmedi — RYGB-korundu |
| Hatam | Yok | Üç-öngörü-tuttu |

## 7. YENİ İDDİALAR (1820-1822)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1820 | Ghrelin-mTOR-AgRP-köprüsü | D2/E3 | katkılı | kanıtlı (tavanlı) |
| 1821 | K5-ghrelin-gereksiz | D6/E4 | korele (aleyhte) | kanıtlı |
| 1822 | T459 ara-hüküm | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-H'ye betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1820+, ÖNCE-YAZILDI) · `01_SORULAR/tur-459-*.md` · `02_LITERATUR/kayitlar/vaH-agrp-kopru-L1.md` + `vaH-k5-ghrelin.md` (2 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** Gram/dansite-tablosuz-yön-hükmü; santral-bolus-tavanı; erkek-tek-tavanı; registry-YOK.
