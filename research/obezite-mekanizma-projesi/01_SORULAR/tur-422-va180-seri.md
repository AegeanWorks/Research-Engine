# TUR 422: VA-180 — HPF/UPF-ZAMAN-SERİSİ TURU (SERİ-2 + BESLAY/HALL + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONSEKİZİNCİ)

`#VA-180` `#HPF` `#UPF` `#time-series` `#NOVA`

**Tarih:** 2026-11-06
**Hedef:** VA-180 (HPF/UPF ayrımı + prospektif obezite; time-series kolu on-sekizinci turu): UPF-eş-seri-2 + HPF-seri-0 + Beslay/Hall + Fazzino-CSOD + K5-null + 3-tavan. Birinci VA-180 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + katkı-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + HPF-ayrışması → GÜÇLENİR; NOVA-karışması-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1672+ (disk-doğrulamalı: 1651 tekil, max 1651).
**Sıra-güvenliği:** max-id + VA-180-yeni-dosya-yokluğu (va180-*) yazım-ÖNCESİ diskten doğrulandı (T340–T421 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T422-satırı K0-T423-birleştirme-kuralıyla (T392-T421 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### HPF/UPF-seri-kriteri-1
- **Operasyonel tanım:** HPF (Fazzino-tanımlı) / UPF-eş-serisi (≥2 zaman-noktası Fig/Tab; SISVAN-kayıtları + POF-anketi).
- **Ölçüm:** Penha/Barbosa/Louzada-Fig + HPF-0/25-taraması; prospektif-ayrım-ayrı-satırda.

### Katkı-kuralı-1
- **Operasyonel tanım:** UPF-gradyanı vs katkı-null-ayrışması (Beslay-HR + Atary-tam-null + Hall-negatif-kontrol); formal-mediation-YOK.
- **Ölçüm:** HR-gradyanı + Tab-null + ED-dörtlüsü.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-UPF-eş-serisi BULUNUR (2-aday) AMA HPF-serisi BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: SISVAN-taraması
### Ö2 — Beslay/Hall-paneli çıkar (n110k + n20-RKÇ) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: katkı-null + NOVA-karışması + HPF-negatif-kontrol · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1-yönü — UPF-serisi-HPF'yi-temsil-eder (ayrıştı).
### Taban-oran tahmini: time-series-sınıfı (on-sekizinci); Ö4-kalibrasyonu %60 (T421'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + HPF-ayrışması → GÜÇLENİR; NOVA-karışması-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Beslay-UPF + Fazzino-CSOD + SISVAN-serisi) + K5b null (Atary-tam-null + Griffin-sönüm + Braesco-karışma) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-180; çapraz-chunk iddia-no takibi (1672+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va180-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (SISVAN-serisi) + Z2/Z4 (UPF + HPF + katkı) + Z5 (NOVA-doğal-sınıflama + formal-mediation-YOK) ayrı ayaklarda; UPF-gradyanı HPF-kanıtı sayılmayacak.
- **Yanlış varsayımlar:** (a) UPF-serisi=HPF-serisi (tanım-tavanı); (b) NOVA-skoru=mekanizma (sınıf-tavanı); (c) formal-mediation-YOK=ayrışma-tamam (analiz-tavanı); (d) Hall-negatif=UPF-null (tasarım-tavanı). Ucuz alternatif: Penha-Tab + Beslay-Tab2/3 + Fazzino-Tab önce okunur.
- **Revizyon:** K5c'ye HPF-negatif-kontrol eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | UPF × eş-seri (Penha/Barbosa/Louzada) + HPF × seri-avı (0/25) | seri-avı (2+0) |
| L2 | Fazzino-CSOD + Beslay-UPF + Hall-negatif-kontrol | prospektif-ayrım (Fig) |
| L3 | Atary-tam-null + Griffin-sönüm + Braesco-karışma | K5-null |
| K5a | En-güçlü-pro (Fazzino-CSOD + Beslay + SISVAN) | aleyhte-çekirdek |
| K5b | Null (katkı-tam-null + HPF-negatif) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + NOVA + katkı) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va180-*.md` (4 dosya; seri-avı TASLAK-ağırlıklı). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: UPF-eş-seri-2 (Penha-SISVAN-gebe + Barbosa-SISVAN-yerli + Louzada-POF-adayı) + HPF-seri-0 (0/15+0/10); kayıt: va180-seri-avi.md → 1672.
- L2: Fazzino-CSOD-prospektif-öngörü (β-0.354/0.247 + UPF-null) + Beslay-UPF + Hall-HPF-negatif; kayıt: va180-beslay-hall.md → 1673.
- L3: K5-null (Atary-tam-null + Griffin-sönüm-p0.209 + Braesco-κ-karışma); kayıt: va180-k5-null.md → 1674.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va180-k5c-tavan.md → 1674-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro HPF-öngörüsü (Fazzino-CSOD + SISVAN-serisi) AMA UPF-null + terim-belirsizliği.
- En-güçlü-null katkı-tam-null + ayar-sönümü + HPF-negatif-kontrol + sınıflama-karışması.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (HPF-seri-YOK + katkı-doz-YOK). → **VA-180 AÇIK-SÜRER (UPF-seri-VAR + HPF-ayrışmalı; KAPANMADI)** (1675). Revival: HPF-serisi + katkı-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (UPF-seri-2/HPF-0) | ✅ **TUTTU** | SISVAN-Fig + HPF-0/25 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Beslay + Hall-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | eklemli-analiz-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | tam-null + karışma |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö1-yönü | Korku-gerçekleşti — HPF-ayrıştı |
| Kendi hatam | Ö1-iyimserdim | UPF-serisini-HPF-sandım; terim-ayrımı-korundu |

## 7. YENİ İDDİALAR (1672+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1672 | UPF-seri-2 + HPF-seri-0 (Penha/Barbosa/Louzada + 0/25) | D9/E4 | korele (kısmi) | kanıtlı (Fig; tavanlı) |
| 1673 | Tüketim-kohort (Beslay-HR + Fazzino-CSOD + Hall-negatif) | D3z/D2 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1674 | K5-null (Atary-tam-null + Griffin-sönüm + Braesco-karışma) | D3z/E1 | korele (null) | kanıtlı |
| 1675 | T422 ara-hüküm: VA-180 AÇIK-SÜRER (UPF-seri + HPF-ayrışma) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-180'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-422-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va180-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1672+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** UPF/HPF-terim-karışması; NOVA-sınıf-tavanı; formal-mediation-YOK; besin-dışı-konfounder.
