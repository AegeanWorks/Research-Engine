# TUR 473: VA-152-İDAME — SURMOUNT-4 BIRAKMA-KATKILI + 12-AY KOMPOZİSYON/REE + K5 DOĞAL-SEYİR; İDAME-EKSENİ AÇIK

`#VA-152` `#idame` `#withdrawal` `#regain` `#K5`

**Tarih:** 2026-11-07
**Hedef:** VA-152 idame-eksenini aç (bırakma-RKÇ + uzun-kompozisyon/REE + doğal-seyir-K5'i).
**Tanımlar:** VA-152 (veri-aciklari + T448/T449/T471): idame-kriteri (RKÇ-bırakma + regain-eğrisi + kompozisyon/REE Fig/Tab).
**Kapsam kilidi:** Yeni VA açılmadı. Kural: D2-KATKILI + gözlemsel + K5-Fig → SÜRER (idame-ekseni). T448/T449/T471 hükümleri korunur. Omurga yeniden okunmadı. Peer kayıtlarına dokunulmadı.
**İddialar:** 1852-1855 (disk-doğrulamalı: 1851 tekil → 1855 tekil, max 1855; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T473-satırı K0-birleştirme-kuralıyla (mik-kısaltması T472-öncesi).

---

## 0. TANIMLAR (okuma öncesi)

### İdame-kriteri-1
- **Operasyonel tanım:** RKÇ'de ilaç-kesintisi + regain-eğrisi (kilo/kompozisyon) aynı Fig/Tab-setinde; yol-ölçümü (alım/EE) varsa mekanizma-katkılı.
- **Ölçüm:** kesinti-tasarımı + regain-yönü + yol-ölçüm-varlığı + Fig/Tab-no.

## 1. K13 ÖN-KAYIT

### Ö1 — Withdrawal-RKÇ Fig-kaydı açılır · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö2 — Uzun-kompozisyon/REE kaydı açılır · güven: orta (%50) · doğrulama: Fig-kaydı
### Ö3 — Falsifikatör ateşlenmez · güven: yüksek (%75) · doğrulama: killer-YOK
### En çok yanlış: Ö2 — tanım-farkı (regain-% vs kilo-%).
### Taban-oran: revival-sınıfı; Ö3 %75.
### FALSİFİKATÖR: Hızlı-regain + adaptasyon-persist → idame-hükmü; regain-yok → VA-152-kısmi-kapanış.

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (NoHoW + Polidori + Palmeira, adversarial).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1852+ takibi.
- **Bağımsız mı:** evet — 3 dalga.
- **Yanlış varsayımlar:** (a) STEP-1-uzatma randomizedir (yanlış — non-randomize-uzantı, kayda-alınmadı); (b) REST-protokolü veri-taşır (yanlış — protokol-verisiz, elendi).
- **Revizyon:** Revizyon gerekmedi.

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | SURMOUNT-4 (PMID 38078870, OA) | YENİ-Fig (D2-KATKILI, yolsuz) |
| L2 | Filippi-2026 (PMID 42640861, OA) | YENİ-Fig (D3-gözlemsel) |
| K5 | NoHoW + Polidori + Palmeira | YENİ-Fig (doğal-seyir) |

## 5. SONUCU

### 5.1 Kayıt
- L1: 36→88hf fark -19.4-puan (p<.001) + HR-0.02; alım/EE/iştah ÖLÇÜLMEDİ (negatif-bulgu) → 1852 (D2/E1, KATKILI-yolsuz).
- L2: REE -398 vs -329 (p=0.050) + AT-fark-YOK + SMI-SDS-artışı → 1853 (D3/E1, KORELE).
- K5: Kontrol-kolu-regain + kP-95-100 + SEM-aracılık → 1854 (D1/E1, aleyhte-ilaca).

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **VA-152 SÜRER** (idame-ekseni-açık; yol-borcu).

## 6. K13 SONCU

| Ö1 | ✅ TUTTU | D2-KATKILI |
| Ö2 | ✅ TUTTU | D3-gözlemsel |
| Ö3 | ✅ TUTTU | K5-Fig |
| En çok yanlış | Ö2 | Korku-gerçekleşmedi |
| Hatam | Yok | STEP-1-uzantı-ayrımı doğru-karardı |

## 7. YENİ İDDİALAR (1852-1855)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1852 | Bırakma-katkılı | D2/E1 | katkılı | kanıtlı |
| 1853 | Kompozisyon/REE | D3/E1 | korele | kanıtlı |
| 1854 | K5-doğal-seyir | D1/E1 | korele (aleyhte) | kanıtlı |
| 1855 | T473 ara-hüküm | D9 | korele (açık) | belirsiz |

Stale-check: VA-152'ye betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1852-1855, ÖNCE-YAZILDI) · `01_SORULAR/tur-473-*.md` · `02_LITERATUR/kayitlar/va152-*.md` (3 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** Yol-ölçülmedi-tavanı; retrospektif-tavanı; modelleme-tavanı; özbildirim-tavanı.
