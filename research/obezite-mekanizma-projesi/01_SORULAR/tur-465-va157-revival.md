# TUR 465: VA-157-REVİVAL — SERİ-YENİ-YOK (ALEMAN-ZATEN-KAYITLI) + SM-BMI-TANIMLAYICI + K5 TANI-HETEROJENLİĞİ; VA-157 SÜRER

`#VA-157` `#MCAS` `#seri` `#DXA` `#K5`

**Tarih:** 2026-11-07
**Hedef:** VA-157 seri-borcunu 2. dalgada kapat (kohort-serisi + DXA-kohortu + tanı-artefaktı K5'i).
**Tanımlar:** VA-157 (veri-aciklari): popülasyon prevalans/insidans ZAMAN SERİSİ + MCAS-kohortunda DXA/BMI; seri-kriteri (≥2-zaman-noktası Fig/Tab).
**Kapsam kilidi:** Yeni VA açılmadı. Kural: seri-YENİ-YOK + tanımlayıcı + K5 → SÜRER. S20.1 sürücü-ölü hükmü korunur. Omurga yeniden okunmadı. Peer kayıtlarına dokunulmadı.
**İddialar:** 1833-1835 (disk-doğrulamalı: 1830 tekil → 1833 tekil, max 1835; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T465-satırı K0-birleştirme-kuralıyla (kimlik-kap/abx kısaltması T464-öncesi).

---

## 0. TANIMLAR (okuma öncesi)

### Seri-kriteri-1
- **Operasyonel tanım:** Aynı tanı-kriteriyle ≥2 zaman-noktasında prevalans/insidans veren Fig/Tab; tek-kesit/derleme elenir.
- **Ölçüm:** zaman-noktası-sayısı + Fig/Tab-no.

## 1. K13 ÖN-KAYIT

### Ö1 — MCAS-kohort seri-kaydı açılır · güven: düşük-orta (%40) · doğrulama: Fig-kaydı
### Ö2 — DXA/BMI-kohort kaydı açılır · güven: orta (%50) · doğrulama: Fig-kaydı
### Ö3 — Falsifikatör ateşlenmez, VA-157 sürer · güven: yüksek (%70) · doğrulama: killer-YOK
### En çok yanlış: Ö1 — seri-kıt/derleme-denizi.
### Taban-oran: revival-sınıfı; Ö3 %70.
### FALSİFİKATÖR: DXA-adipozite + zaman-serisi → VA-157-KAPANIR; yokluk → SÜRER.

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Gutsche-2026 tanı-heterojenliği, adversarial).
- **Tanım var mı:** evet §0 (VA-157 mirası).
- **Chunk:** indeks-önce; 1833+ takibi.
- **Bağımsız mı:** evet — 3 dosya (seri-yoklama / SM-tanımlayıcı / K5-kesit).
- **Yanlış varsayımlar:** (a) ICD-serisi bulunur (yanlış — MCAS'ın ayrı-ICD-kodu yok; POTS/EDS-overlap ekseni de seri-vermedi); (b) konsensus-2-sonrası kohortlar BMI raporlar (çoğu tanı-odaklı; Akten-SM n=9 istisnası tanımlayıcı-kaldı).
- **Revizyon:** Revizyon gerekmedi; L1 YENİ-YOK dürüstlüğü (T460-T464 standardı).

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | MCAS-seri araması (254+129+54+71+1 hit) | YENİ-YOK (Aleman-2025 zaten-T452-kayıtlı; 6 aday elendi) |
| L2 | Akten-2026 SM n=9 BMI+PSG | Tanımlayıcı (DXA-YOK, test-YOK) |
| K5 | Gutsche-2026 n=592 şüpheli-MCAS | Heterojenlik-Fig (Vienna-1-karşılamayan %52.9, küme-YOK) |

## 5. SONUCU

### 5.1 Kayıt
- L1: 6 sorgu-dalgası (254/129/54/71/1) + 4 core-kayıt doğrulaması → ölçütü-karşılayan YENİ-birincil-seri YOK. En-yakın Aleman-2025 T452'de kayıtlı (aynı-Fig-ikinci-sayı yasağı). Dosya-YAZILMADI.
- L2: SM n=9'da BMI≥25 8/9 + OSA 8/9 kesişimi (Tablo-1/3, Fig-3); DXA-YOK, kontrol/test-YOK; SM≠MCAS → 1833 (D4/E3, KORELE-tanımlayıcı).
- K5: 592-kişilik kesitte 400-semptom/58-kategori + Vienna-1-karşılamayan-%52.9 + tutarlı-küme-YOK → MCAS-tanı-artefaktı Fig-destekli → 1834 (D4/E4, aleyhte).

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **VA-157 SÜRER** (ulusal-seri-borcu).

## 6. K13 SONCU

| Ö1 | ❌ YENİ-YOK | seri-kıt (duplikat-koruması) |
| Ö2 | ⚠ TANIMLAYICI | DXA-YOK, SM≠MCAS |
| Ö3 | ✅ TUTTU | killer-YOK, VA-157-sürer |
| En çok yanlış | Ö1 | Doğru-korku |
| Hatam | Yok | 6-sorgu kaydı tur-dosyasına değil swarm-raporuna dayandı (kabul: YENİ-YOK-raporu Fig-içermez) |

## 7. YENİ İDDİALAR (1833-1835)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1833 | SM-BMI-tanımlayıcı | D4/E3 | korele | kanıtlı (tavanlı) |
| 1834 | K5-tanı-heterojenliği | D4/E4 | korele (aleyhte) | kanıtlı |
| 1835 | T465 ara-hüküm | D9 | korele (açık) | belirsiz |

Stale-check: VA-157'ye betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1833-1835, ÖNCE-YAZILDI) · `01_SORULAR/tur-465-*.md` · `02_LITERATUR/kayitlar/va157-*.md` (2 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** SM≠MCAS-genelleme-tavanı; n=9-kırılganlığı; anket-özbildirim-tavanı; seri-borcu-3.-dalgada-da-açık.
