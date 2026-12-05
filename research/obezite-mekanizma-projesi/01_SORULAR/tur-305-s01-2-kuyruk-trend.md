# TUR 305: S01.2 — ŞİDDETLİ-OBEZİTE KUYRUĞU (DESEN-KANITLANDI, MEKANİZMA-AÇIK)

`#S01-2` `#NHANES` `#kuyruk` `#diverjans` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.2 — ortalama plato yaparken şiddetli-obezite neden artmaya devam ediyor? NHANES mikroverisinden bağımsız-hesap: kuyruk-trendinin zamanlaması + büyüklüğü (tetikleyici-arama için desen-zemini).
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** şiddetli-obezite = BMI≥40 (20+); plato = eğim≈0 (NS); ayrışma = kuyruk-sürerken-ortalama-durur; falsifikatör eşiği: şiddetli-trendde 2005-06 kırılması.
**Kapsam kilidi:** Yeni VA açılmadı (S01.2'nin VA'sı yok). Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T01-B2 çerçevesi + db508 · yeni 1225–1226.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1225 (kuyruk-trendi, D4/E3) · 1226 (T305 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 desen-kısmı (mekanizma açık kalır) |
| Öz-düzeltme | 2 (betik: manifest-dışı URL + [:4]/[:6] sihir-sayı hatası; ikisi de aynı turda yakalandı) |
| K13 | Ö1 güçlü-tuttu, Ö2 tuttu, Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T01 satırlarına dokunulmadı) |
| Yanlış öngörüm | yok (erişim-engeli korkusu boşa çıktı — manifest-desen çalıştı) |
| Bulduğum aleyhte | B1 yanıt-çöküşü + B2 GLP-1-gradyanı + C Hırvatistan-null/NCD-RisC-cepleri (sınır, katil değil) |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Şiddetli-obezite prevalansı 2000→2023 monoton artar · %70 · doğrulama: NHANES mikroveri-trendi
### Ö2 — 2005-06'da kırılma yok; geç-dönem ≥ erken-dönem hız · %55 · doğrulama: segment-eğim karşılaştırması
### Ö3 — K5: yanıt-çöküşü + GLP-1-kontaminasyonu + karşı-seri BULUNACAK (sınır-çerçeve) · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.2 desen-düzeyinde kapanır (mekanizma açık kalır) veya erişim-negatif kapanır · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö2 (kuyruk da plato yapabilir) + erişim-engeli (VA-66b emsali).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Şiddetli-trend 2005-06'da plato yaparsa kuyruk-ayrışması ÖLÜR (S01.2 negatif-kapanır).

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **GÜÇLÜ-TUTTU** | Eğim +0.227 %puan/yıl GA95 [0.187,0.267]; yayın-karşılığı hücre-hücre eşleşti (2013-14 %7.68 vs %7.7; 2021-23 %9.43 vs %9.7, %40.27 vs %40.3) |
| Ö2 | ✅ **TUTTU** | Erken +0.155 vs geç +0.289 — kırılma yok, hızlanma var |
| Ö3 | ✅ **TUTTU (sınır-olarak)** | B1 (%25.6 yanıt + NCHS no-major-bias hükmü) + B2 (GLP-1 gradiyanı, ters-yönlü headwind) + C (Hırvatistan-null, NCD-RisC cepleri) — hiçbiri falsifikatör değil, hepsi sınır |
| Ö4 | ✅ **TUTTU (kısmi-kapanış)** | S01.2 "desen-kanıtlandı, mekanizma-açık" durumuna yükseldi |
| En çok yanlış beklenen | Ö2 + erişim | İkisi de lehte çözüldü: kırılma yok; manifest-desen çalıştı |
| Kendi hatam | Betik-ön-hata ×2 (URL-desen + [:4]/[:6]) — ikisi de kapanış-öncesi yakalandı, CSV'ye giren sayı etkilenmedi (CSV'ler düzeltilmiş-koşumdan) |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desenli indirme, SHA-doğrulamalı) | 11/11 OK | trend + segment CSV'leri |
| L1 | şiddetli-trend taraması | 80 hit | Kranjac 2023 Fig + Emmerich + E-Stat + Skinner/Skelton |
| P1 | db508 doğrulama | PMID 39800653 OA | %7.7→%9.7 vs %37.7→%40.3(NS) Fig-karşılığı |
| K5 | B1/B2/C adversarial | B1 + B2 + C (Hırvatistan Fig + NCD-RisC) | sınır-çerçevesi |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T305-*` (3 dosya) + `07_ANALIZ/betik/s01_2_siddetli_trend.py` + 2 CSV. Örnekleme-doğrulama: bağımsız-hesap ↔ yayın-Fig hücre-eşleşmesi (3 hücre) + 3 PMID OA-künye-teyiti.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1225** (kuyruk-trendi, D4/E3, olası) · **1226** (T305 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T305 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (desen-kanıtlandı notu).
- **Şerh:** yok (T01-B2 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR + KURAL-KAYDI (yeni VA YOK)

| Borç | İçerik |
|---|---|
| İkincil analiz | Yaş-standardize seri + SES/ırk-tabakası + GLP-1-baskı-miktarı hesabı (tur-dışı) |
| Araç-borcu | Betik-docstring'e P-değeri hesabı eklenmedi (GA-yeterli sayıldı; istenirse eklenir) |
| Kalıcı kural (v4) | Defter-ekleri TEK editte: oldString = ayraçlı-kuyruk (" · <tur> §2 · <VA> |"), newString = AYNI + yeni-satır(lar) + boşluk + Durum-satırı. T303/T305'te füzyonsuz eklendi (9'ar boru, §1b temiz) |
| Sapma notu | S01.2 satırına desen-notu `soru-haritasi.md`'ye İŞLENDİ (VA-satırı değil, soru-satırı — tablo-riski düşük) |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 138 subtests passed** (sayaçlar: rows 1224, verified 1110, backfill 114, range_600_885 627).
- `kontrol.ps1 -Yeni 1225,1226` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1224/1224); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 305); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T305 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (3 PMID; §3) — P1/L1/K5 yönleriyle uyumlu (39800653 + Kranjac + B1/B2/C kayıtları).
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (db508-hücre-eşleşmeli: 2013-14 %7.68/%7.7, 2021-23 %9.43/%9.7 + %40.27/%40.3) + Europe PMC kayıtlarından; yokluk-hükümleri `olası/veri yok` tavanında (S01.2 mekanizma-açık).
