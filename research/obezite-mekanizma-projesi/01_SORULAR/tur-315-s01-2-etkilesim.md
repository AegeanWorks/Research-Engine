# TUR 315: S01.2 — IRK×SES-ETKİLEŞİMİ (SÜRÜKLEYİCİ MÜHÜRLENDİ: YETİŞKİN-KADIN)

`#S01-2` `#etkilesim` `#surukleyici` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.2'nin açık kalan SON falsifikatörü: ırk×SES-etkileşimi (T311 ırk + T313 SES'i birleştirir). Meksika-kadın-önderliği SES-katmanı SONRASI da duruyor mu?
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** ırk×SES-hücresi (RIDRETH1 × PIR-katmanı); sürükleyici-mührü (standardize+SES-sonrası da en-dik); homojenlik-eşiği (aralık <2 SE).
**Kapsam kilidi:** Yeni VA açılmadı. Irk×yaş-etkileşimi ayrı-tur borcu. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T311 (ırk-sürücü) + T313 (SES-dayanıklılık) · yeni 1254–1255.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1254 (etkileşim-hesabı, D4/E3) · 1255 (T315 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 sürükleyici-mührü (yetişkin-düşük/orta-gelirli kadın) |
| Öz-düzeltme | yok (defter-eki v6 kuralıyla füzyonsuz: uzun-ayrıt-çapa) |
| K13 | Ö1 tuttu, Ö2 kısmi (erkek-yarısı heterojen), Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T311/T313 satırlarına dokunulmadı) |
| Yanlış öngörüm | Ö2'nin erkek-yarısı (E-Meksika-orta düz; kadın-önderliği genel) |
| Bulduğum aleyhte | K5 çocuk-homojenliği + SES-paralelliği + kompozisyon-kısmi-tavanı + erkek-içi-inversiyon |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Standardize + SES-katmanlı ırk×cinsiyet eğimleri aralıklıdır (homojen DEĞİL) · %65 · doğrulama: hücre-eğim-aralığı vs 2SE
### Ö2 — Meksika-kadın en-dik kalır (T311-uyumu) · %60 · doğrulama: eğim-sıralaması
### Ö3 — K5: aleyhte BULUNACAK (etkileşim-null veya kompozisyon-tam-açıklama) · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.2 sürücü-tanımlanır veya mekanizması SES-karışımına indirgenir · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö1 (SES-karışımı Meksika-etkisini yiyebilir — aralık 2SE-altına düşer).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Hücre-eğimleri homojense (aralık <2 SE) → sürükleyici-ididdiası ÇÖKER, S01.2 mekanizması SES-karışımına indirgenir.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | Aralık 0.44 >> 2SE-bandı (en-geniş SE ~0.20'ye karşı); falsifikatör ateşlenmedi |
| Ö2 | ⚠️ **KISMİ (kadın-yarısı)** | K-Meksika-orta +0.55 en-dik; E-Meksika-düşük +0.28 orta, E-Meksika-orta +0.11 düz — erkek-içi SES-inversiyonu |
| Ö3 | ✅ **TUTTU** | K5: çocuk-homojenliği + SES-paralelliği (Zhang/Miech gradyan-sönümlenmesi) + kompozisyon-tavanı %40.5-kısmi; hiçbiri homojenlik-getirmedi |
| Ö4 | ✅ **TUTTU** | S01.2 sürükleyici-mührü: yetişkin-düşük/orta-gelirli kadın; mekanizma AÇIK (NEDEN bu hücreler? — ayrı soru) |
| En çok yanlış beklenen | Ö1 | Aralık beklentinin ÜSTÜNDE çıktı (0.44 vs ~0.1 eşiği) — falsifikatör uzaktan ateşlenemedi |
| Kendi hatam | Defter-çapa v6 uygulandı (füzyon yok); betik-ön-hata YOK (kopya-desen olgunlaştı) |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desen, SHA-doğrulamalı) | ırk×SES×cinsiyet eğimleri | CSV'ler |
| L1 | ırk×SES-etkileşim taraması | 78 hit → formal-etkileşim YOK (literatür-boşluğu) | WIC/Li-2021 bağlam |
| K5 | etkileşim-null avı | null-çarpım YOK; homojenlik-cepleri + SES-paralelliği + tavan-kısmi | sınır-çerçevesi (katil-değil) |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T315-*` (2 dosya) + `07_ANALIZ/betik/s01_2_irk_ses_etkilesim.py` + 2 CSV. Örnekleme-doğrulama: K5 Fig/Tab-yönleri kayıt-uyumlu; hesap-ham-CSV'den okunur.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1254** (etkileşim-hesabı, D4/E3, olası) · **1255** (T315 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T315 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (mühür-cümlesi).
- **Şerh:** yok (T311/T313 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK)

| Borç | İçerik |
|---|---|
| Irk×yaş-etkileşimi | T311'deki ırk-sıralamasının yaş-tabakalı teyidi (bu tur SES-katmanlıydı) |
| Mekanizma | NEDEN yetişkin-düşük/orta-gelirli kadın? (kohort/gebelik/SES-paneli ister — ayrı soru, bu turun kapsamı dışı) |
| Sapma notu | S01.2 satırına mühür-cümlesi §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 145 subtests passed** (sayaçlar: rows 1253, verified 1139, backfill 114, range_600_885 656).
- `kontrol.ps1 -Yeni 1254,1255` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1253/1253); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 315); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T315 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 yönleri; §3) — P1 çekirdek-künye + K5 Fig-yönleri kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-aralığı) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
