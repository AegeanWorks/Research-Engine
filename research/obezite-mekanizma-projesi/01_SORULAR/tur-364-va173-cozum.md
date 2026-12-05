# TUR 364: VA-173 — POP AJAR-ÇÖZÜM TURU (CHAMACOS-ERKEK-TEKRARI + YENİ-PENCERE + K5b-KIZ-NULL)

`#VA-173` `#POP` `#AJAR-cozum` `#CHAMACOS`

**Tarih:** 2026-11-04
**Hedef:** VA-173 AJAR-çözüm (T339/1330-1333-bağlam): CHAMACOS-erkek-pozitifin bağımsız-tekrarı + yeni-pencere-2024-26 + K5b-kız-null/karışık + makas-güncellemesi (BPA/BPS-devamı) + 00_ARSIV-dışı. En-eski-AJAR-açık-soru (T339). Omurga T339-kayıtları (5-dosya) yeniden okunmaz; bu tur çözüm-kanıtı-avı (tekrar + yeni-veri), tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-bağımsız-sinyal → AJAR-sürer (güçlenir); yeni-null/karışık → sürücü-ölür (kapanış); yeni-veri-YOK → AJAR-sürer (teyit). H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-5-kayıt yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Tekrar-tavanı:** CHAMACOS-aynı-kohort-uzantısı bağımsız-tekrar DEĞİL. **Makas-tavanı:** BPA-düşüş/BPS-yükseliş maruziyet-azalış-kanıtı DEĞİL (ikame-tavanı). Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1431+ (disk-doğrulamalı: 1428 satır, max 1430, tekil).
**Sıra-güvenliği:** max-id + VA-173-yeni-dosya-yokluğu (va173-cozum-*) yazım-ÖNCESİ diskten doğrulandı (T340–T363 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T364-satırı eklenecek, tavan-aşılırsa T341-T344-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı
- **Operasyonel tanım:** AJAR-hükmünü-kapatan-veya-güçlendiren-yeni-bağımsız-kanıt (tekrar-kohortu/yeni-pencere/kız-kolu): kapanış-şartı (yeni-null/karışık) veya güçlenme-şartı (yeni-bağımsız-sinyal).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + cinsiyet-kolu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Aynı-kohort-uzantısı çözüm-kanıtı DEĞİL (tekrar-tavanı ayrı-satırda).

### Erkek-özgüllük
- **Operasyonel tanım:** POP-etkisinin-erkek-kolunda-anlamlı-kız-kolunda-null-çıkması (CHAMACOS-paterni); çözüm-şartı: bağımsız-kohortta-aynı-patern.
- **Ölçüm:** erkek-β + kız-β + etkileşim-p; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Tek-kohort-patern genelleme-kanıtı DEĞİL.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — CHAMACOS-erkek-bağımsız-tekrarı BULUNAMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Yeni-pencere-2024-26 sürücü-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö3 — Kız-kolu-null/karışık-sürer · güven: orta-yüksek (%60) · doğrulama ölçütü: cinsiyet-kolu-kaydı
### Ö4 — Aleyhte BULUNACAK: makas-güncellemesi + K5b-null · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — İkame-tavanı (BPS/BPF) + kohort-bağımsızlık-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — bağımsız-erkek-tekrarı-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (ilk); Ö4-kalibrasyonu %60 (T363'te düzeltme-ile-kapandı).
### FALSİFİKATÖR (çift-yönlü): Yeni-bağımsız-erkek-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık-veya-tekrar-YOK-ama-makas-sürer → SÜRÜCÜ-ÖLÜR (VA-173-kapanır); hiçbir-yeni-veri-YOK → AJAR-SÜRER (teyit).

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (CHAMACOS-erkek-tekrar-avı) + K5b kız-null/karışık + K5c makas-ikame; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, erkek-özgüllük); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-173; çapraz-chunk iddia-no takibi (1330-1333 + omurga-5-kayıt; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va173-cozum-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (makas-güncellemesi) + Z2/Z4 (tekrar + cinsiyet + doz) + Z5 (ikame-duyarlılık + kohort-bağımsızlık) ayrı ayaklarda; aynı-kohort-uzantısı bağımsız-kanıt sayılmayacak (tekrar-tavanı).
- **Yanlış varsayımlar:** (a) erkek-patern = genelleme (tek-kohort-tavanı çürütür); (b) BPA-düşüş = maruziyet-azalış (ikame-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) kız-null = etkisizlik (güç-tavanı). Ucuz alternatif: kız-kolu + makas-güncellemesi önce okunur (tek Fig, öldürücü-tavan adayı).
- **Revizyon:** K5c'ye kohort-bağımsızlık-denetimi eklendi (T339-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-04 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("POP" OR "persistent organic pollutant" OR DDT OR PBDE) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))` | makas-serisi-güncellemesi |
| L2 | `TITLE_ABS((CHAMACOS OR "prenatal POP") AND TITLE_ABS:(adiposity OR obesity OR BMI) AND TITLE_ABS:(sex-specific OR boy OR girl))` | erkek-tekrar-avı |
| L3 | 2024–2026: POP-adipozite-güncellemesi + BPS/BPF-ikame | yeni-pencere |
| K5a | En-güçlü-pro (erkek-pozitif-tekrar + doz-penceresi) | aleyhte-çekirdek |
| K5b | Kız-null/karışık + cinsiyet-etkileşim-NS | ayrım/tavan |
| K5c | İkame-tavanı (BPS/BPF) + kohort-bağımsızlık | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va173-cozum-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 31-hit ilk-25 → 0 dörtlü-eklemli (5-POP-TREND-ADAY-Fig-borcu-sayılmadı); kayıt: va173-cozum-trend-makas.md (TASLAK) → 1431.
- L2: erkek-tekrar-avı → repeat-YOK (intra-CHAMACOS-uzantılar-tavan-dışı); kayıt: va173-cozum-erkek-tekrar.md (TASLAK) → 1431-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK; kayıt: va173-cozum-guncelleme.md (TASLAK) → 1431-bağlamı.
- K5a: Vafeiadi-2015-Rhea-Fig (n=689; HCB/DDE-lineer-GAM-erkek+kız-ayrı; PCB-null; erkek-dahli-pozitif) → 1432-YENİ-PRO.
- K5b: Hoyer-2014-INUENDO-Fig (n=1109-3-ülke; prenatal+postnatal-ikili-null; sex-no-difference; Grönland-yüksek-uç-dahil-SIFIR) → 1433-öldürücü-tavan.
- K5c: ikame-tavanı-her-satırda (düşüş≠yük-düşüşü; kişi-bağımsızlık-VAR-hüküm-bağımsızlık-YOK) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Rhea bağımsız-tekrar taşır (CHAMACOS-dışı + GAM-lineer + PCB-null-özgüllük) ama kohort-arası-cinsiyet-karışık + kesim-farklı → bağımsız-sürücü kuramaz.
- En-güçlü-tavan INUENDO: 3-ülke + ikili-null + sex-no-difference + yüksek-uç-SIFIR → erkek-patern-genellemesi kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1431) + yeni-bağımsız-pro-tavanlı (1432; kohort-var) + sex-tavanlı-null (1433) → **VA-173 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1434). Revival: cinsiyet-ayarlı-eklemli-seri + ön-kayıtlı-tekrar.

## 6. K13 SONCU

| Ö1 (tekrar-bulunamaz) | ⚠️ **KISMEN-YANLIŞ (uniform-YOK; bağımsız-pro-VAR)** | Uniform-tekrar-YOK-ama-Rhea-çıktı |
| Ö2 (yeni-pencere-sürücüsüz) | ✅ **TUTTU** | Fig-doğrulanmış-YOK |
| Ö3 (kız-null-sürer) | ✅ **TUTTU** | Sex-no-difference + karışık |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | INUENDO-ikili-null (öldürücü) |
| Ö5 (ikame-tavanı) | ✅ **TUTTU** | Düşüş≠yük + tekrar-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — bağımsız-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Uniform-tekrar-tavanı sinyali-öldürmedi, AJAR-güçlendirdi |

## 7. YENİ İDDİALAR (1431+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1431 | Eklemli-sıfır + tekrar-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1432 | Rhea-pro: bağımsız-düşük-doz-tekrar (erkek-dahli) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1433 | INUENDO-null + sex-ceiling (öldürücü) | D3/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1434 | T364 ara-hüküm: VA-173 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-173'e betik YOK (tavan-kolu; stale borcu yok); omurga-va173 yeniden-okunmadı. Peer kayıtları alıntılanmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-364-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va173-cozum-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1431+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va173 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** tekrar=uzantı-sanılması; ikame-tavanı; kız-güç-tavanı; makas=maruziyet-sanılması.
