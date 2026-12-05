# TUR 449: VA-152 — İLETİM-FİZİBİLİTE + BAKIM-TAVAN (5-KAYIT; AÇIK-SÜRER)

`#VA-152` `#intranazal` `#bakim` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-152 (Retatrutide + intranazal Galsulfase kombinasyonu: burun-beyin iletim fizibilitesi + kesinti-sonrası bakım tavanı; VA-152 açık-sürer, test-edilmedi).
**Kullanılan operasyonel tanımlar:** §0 (okuma ÖNCESİ; intranazal-fizibilite + bakım-tavanı + ARSB-boşluk kriteri).
**Kapsam kilidi:** Yeni VA açılmayacak. Tasarım-kuralı: IN-ARSB-birincil-YOK + bakım-idamesiz-tutulmadı → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. Peer kayıtlarına dokunulmadı.
**İlgili iddialar:** 1774-1779 (disk-doğrulamalı: 1771 tekil → 1777 tekil, max 1779; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-152-yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı. LEDGER-ÖNCE kuralı uygulandı.
**K0-güvenliği:** 36.0 KB sınırda; T449-satırı K0-T449-birleştirme-kuralıyla (T392-T448 satırı genişletilir).

---

## 0. TUR-KAPSAMLI TANIMLAR (okuma öncesi)

### İletim-fizibilite-kriteri-1
- **Operasyonel tanım:** İntranazal enzim/protein burun-beyin biyodağılımı: tek-doz %Inj/g + bölgesel (hipotalamus dahil) + kronik NRE/histopatoloji; doz-yol E-kodu ile.
- **Ölçüm:** Fig/Tab/Supplement sayıları (mutlak + baz + dağılım); E-gerekçesi doz-oranı zorunlu.

### Bakım-tavan-kriteri-2
- **Operasyonel tanım:** Randomized-withdrawal kesinti kolu 36→88 (veya 68→120) % kilo değişimi + ≥%5-koruma oranı + kardiyometabolik rezidü; alım/EE ölçümü varsa mekanizma, yoksa tavan.
- **Ölçüm:** LS-mean % + mutlak kg + koruma OR/HR + dropout/duyarlılık.

---

## 1. K13 ÖN-KAYIT (SWARM ÖNCESİ)

### Ö1 — İntranazal lizozomal enzim beyne ulaşır (en az bir Fig-kanıtı) · güven: orta (%55) · doğrulama ölçütü: Fig-kaydı beyin-aktivite/NRE
### Ö2 — ARSB-spesifik intranazal PK bulunur · güven: düşük (%30) · doğrulama ölçütü: ARSB/galsulfase IN birincil kaynak
### Ö3 — Kesinti-sonrası geri-alım büyük olur (≥10pp) · güven: yüksek (%80) · doğrulama ölçütü: SURMOUNT-4/STEP-1 Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: mukozal-tavan + idamesiz-bakım-tutunamaz · güven: yüksek (%75) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — VA-152 AÇIK kalır (killer-yok) · güven: yüksek (%70) · doğrulama ölçütü: falsifikatör-yokluk
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — ARSB-spesifik kaynak bulunamaz (boşluk-çıkar).
### Taban-oran tahmini: iletim-sınıfı; Ö4-kalibrasyonu %70.
### FALSİFİKATÖR (çift-yönlü): IN-ARSB-birincil + bakım-idamesiz-korunur → VA-152-KAPANIR-yönü; boşluk/tavan → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a mukozal-tavan (Abdulhameed) + K5b bakım-tavan (Wilding) lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki kriter; tanımsız terim yok.
- **Chunk planı:** indeks-önce; hedef VA-152; çapraz-chunk iddia-no takibi (1774+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 5 kayıt-dosya (ayrı yollar, paylaşılan dosya yok); L1/L2 aynı makaleye yakınsadı (bağımsız-arama, bağımlı-sonuç → teke-indirgendi, çifte-sayılmadı).
- **Trigger-vs-background:** Z1 (iletim-serisi) + Z2/Z5 (bakım-kesinti) ayrı ayaklarda; taslak-onay sayılmayacak.
- **Yanlış varsayımlar:** (a) IN-peptid=IN-enzim (molekül-tavanı); (b) fare-IN=insan-sprey (depozisyon-tavanı); (c) kesinti-regain=alım-rebound (ölçüm-tavanı). Ucuz alternatif: doz-tablosu + teslimat-Fig önce okundu.
- **Revizyon:** L1/L2 çakışması kayıt-borcu olarak işlendi (1774+1775 ayrıştı). Plan revize edildi, swarm koşuldu.

---

## 3. DALGA (rehberli okuma; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Tong-2017 IN IDUA/GNeo-IDUA (IDUA/SGSH; ARSB-değil) | iletim-Fig |
| L2 | ARSB-spesifik IN-PK araması (0-sonuç) | boşluk/yokluk |
| L3 | SURMOUNT-4 withdrawal (Aronne-2024) | bakım-Fig |
| K5a | Abdulhameed-2024 IN-IRA tavan (sema-fails) | aleyhte-çekirdek |
| K5b | STEP-1-uzantı Wilding-2022 (2/3-regain) | ayrım/tavan |

Fig-düzeyinde okuma → `02_LITERATUR/kayitlar/va152-*.md` (5 yeni). Chat özeti kayıt değildir.

## 5. LİTERATÜR-DIŞI SONUCU (swarm dönüşü — Stage 3)

### 5.1 Kayıt
- L1+L2: Tong-2017 birincil (IV-beyin-0 / IN-1sa-het / NRE-düşüş) → 1774; ARSB-spesifik-0 → 1775.
- L3: SURMOUNT-4 (+%14.0/-5.5, fark-19.4pp) → 1776.
- K5a: Abdulhameed-2024 (sema-1/3, tavan-0.107, IN<IV) → 1777.
- K5b: STEP-1-uzantı (+11.6pp-regain, net-%5.6, koruma-%48.2) → 1778.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro: IN-enzim beyne-ulaşır (IDUA/SGSH Fig-kanıtlı).
- En-güçlü-tavan: ARSB-spesifik-YOK + semaglutid-IN-minimal + idamesiz-bakım-tutulmadı.
- Falsifikatör: ATEŞLENMEDİ. Killer-yok. → **VA-152 AÇIK-SÜRER** (1779). Revival: IN-Galsulfase-enzim-PK + eşzamanlı-kombinasyon-in-vivo.

## 6. K13 SONCU

| Ö1 (IN-ulaşır) | ✅ **TUTTU** | Tong-Fig |
| Ö2 (ARSB-bulunur) | ❌ **YANLIŞ** | 0-sonuç (beklenen-yönde-yanılma) |
| Ö3 (regain-büyük) | ✅ **TUTTU** | SURMOUNT-4/STEP-1 |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | iki-tavan |
| Ö5 (açık-kalır) | ✅ **TUTTU** | killer-yok |
| En çok yanlış çıkmasını beklediğim | Ö2 | Doğru-tahmin — boşluk-çıktı |
| Kendi hatam | Ö2-iyimserdim | ARSB-var-sandım; enzim-farkı-korundu |

## 7. YENİ İDDİALAR (1774-1779; ≤400 krk hedef, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1774 | IN-IDUA beyne-geçer (IV-0/IN-het; Tong-2017) | D6/E3 | katkılı (tavanlı) | kanıtlı (tavanlı) |
| 1775 | ARSB-spesifik IN-PK yokluk (0-sonuç) | D9/E4 | korele (yokluk) | kanıtlı (yokluk) |
| 1776 | SURMOUNT-4 kesinti (+14.0/-5.5) | D2/E1 | katkılı | kanıtlı |
| 1777 | IN-IRA tavanı (sema-1/3; IN<IV) | D6/E4 | katkılı (aleyhte) | kanıtlı |
| 1778 | STEP-1-uzantı 2/3-regain (idamesiz-tavan) | D2/E1 | katkılı | kanıtlı |
| 1779 | T449 ara-hüküm: VA-152 AÇIK-SÜRER | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-152'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1774+, ÖNCE-YAZILDI) · `01_SORULAR/tur-449-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va152-*.md` (5 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** enzim-farkı-tavanı; insan-sprey-tavanı; kesinti-alım-ölçüm-tavanı; L1/L2-çakışma-çifte-sayım-riski (1774/1775-ayrıştırmasıyla-kapatıldı).
