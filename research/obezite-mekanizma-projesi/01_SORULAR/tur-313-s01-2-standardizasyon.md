# TUR 313: S01.2 — YAŞ-STANDARDİZASYON + TABAKALI KUYRUK (DESEN MÜHÜRLENDİ)

`#S01-2` `#standardizasyon` `#kompozisyon` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.2 kuyruk-büyümesinin kompozisyon-artefaktı olmadığının testi: (a) yaş-standardize şiddetli-% trendi, (b) PIR-tabakalı eğimler. T305'in ikincil-borcu.
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** yaş-standardize şiddetli-% (2000-Census doğrudan, 2010-duyarlılık); kompozisyonel-artefakt (ham-trendin yaş/SES-karışımıyla açıklanması); sürücü-küme (T311'den: yetişkin-kadın).
**Kapsam kilidi:** Yeni VA açılmadı. Irk×PIR-etkileşimi ayrı-tur borcu. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T305/Ç-1225-1226 (desen) + T311 (sürücü) · yeni 1250–1251.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1250 (standardize-trend + PIR-tabakası, D4/E3) · 1251 (T313 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 desen-sağlamlığı (standardizasyon-dayanıklı mührü) |
| Öz-düzeltme | 1 (defter-çapa kuralı v5: kısa-kuyruk-ankraj yine tutmadı; uzun-ayrıt-çapa çalıştı) |
| K13 | Ö1 güçlü-tuttu, Ö2 kısmi (tümü-pozitif, Meksika-detayı bu turda YOK — T311'e atıf), Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T305/T311 satırlarına dokunulmadı) |
| Yanlış öngörüm | yok (bant-tavanı doğru kalibre edilmişti: Ö2'de "aralıklı" beklenti) |
| Bulduğum aleyhte | K5 null-av boşluğu + Flegal/Ogden crude≈adjusted (±0.2pp) + kompozisyon-kısmi-açıklamaları |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Yaş-standardize şiddetli-trend hâlâ yükselir (eğim>0, GA sıfırı dışlar) · %70 · doğrulama: NHANES mikroverisi
### Ö2 — Tabakaların TAMAMI yükselir (tek sürükleyici YOK) veya Meksika-kadın domine eder · %55 · doğrulama: PIR×cinsiyet eğimleri
### Ö3 — K5: kompozisyon-artefaktı VEYA standardize-null BULUNACAK · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.2 deseni pekişir veya kompozisyonel-şerhe düşer · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö1 (yaşlanma-ayarlaması eğimi silebilir).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Yaş-standardize eğim NS/sıfır → T305-deseni KOMPOZİSYONEL-ARTEFAKT; S01.2 ölçüm-koşullu mühürlenir.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **GÜÇLÜ-TUTTU** | std2000 +0.241 (SE 0.023), std2010 +0.235 — ham (+0.227) ile AYNI; standart-değişimi sonucu oynatmaz |
| Ö2 | ⚠️ **KISMİ** | PIR-düşük/orta/yüksek hepsi pozitif (+0.25/+0.29/+0.19); E/K ikisi de pozitif; Meksika-detayı bu turda YOK (T311'e atıf) |
| Ö3 | ✅ **TUTTU** | K5 null-avı BOŞ; Flegal/Ogden crude≈adjusted bağımsız-doğrulama; kompozisyon kısmi-açıklama sınırında |
| Ö4 | ✅ **TUTTU** | S01.2 "desen-kanıtlı + sürücü-tanımlı + standardize-dayanıklı" — mekanizma açık kalır |
| En çok yanlış beklenen | Ö1 | Korku gerçekleşmedi: standardizasyon eğimi SIFIRLAMADI, hafifçe YÜKSELTTİ |
| Kendi hatam | Defter-çapa kuralı: kısa kuyruk-ankrajı ÜÇÜNCÜ kez tutmadı (T296/T301/T313); kural v5 = uzun-ayrıt-çapa zorunlu |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desen, SHA-doğrulamalı) | std2000/std2010/PIR/E/K eğimleri | CSV'ler |
| L1 | yaş-standardize tarama | 4 hit | Kranjac-2023 + Lin-2026-yönü + 2 Fig-borcu |
| K5 | standardize-null avı | 0 null (boş-av) + Flegal/Ogden crude≈adjusted + SES-gradyanı | sınır-çerçevesi |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T313-*` (2 dosya) + `07_ANALIZ/betik/s01_2_standardize_trend.py` + 2 CSV. Örnekleme-doğrulama: K5-Fig-yönü kayıt-uyumlu; hesap-ham-CSV'den okunur.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1250** (standardize-trend, D4/E3, olası) · **1251** (T313 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T313 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (standardizasyon-cümlesi).
- **Şerh:** yok (T305/T311 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR + KURAL-KAYDI (yeni VA YOK)

| Borç | İçerik |
|---|---|
| İkincil analiz | Irk×PIR-etkileşimi (T311 ırk + T313 PIR birleşimi; hücre-n gerekir) |
| Kalıcı kural (v5) | Defter-ekleri: oldString = AYIRT-EDİCİ UZUN-İFADE + kuyruk (örn. "tur-dışı borç); PIR öz-bildirimli. \| **olası** \| T313 §2 \| S01.2 \|"); kısa kuyruk-ankrajı ("... §2 \| VA \|") ÜÇ KEZ tutmadı (T296/T301/T313). newString = AYNI + yeni-satır(lar) + boşluk + Durum-satırı |
| Sapma notu | S01.2 satırına standardizasyon-cümlesi §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 143 subtests passed** (sayaçlar: rows 1249, verified 1135, backfill 114, range_600_885 652).
- `kontrol.ps1 -Yeni 1250,1251` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1249/1249); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 313); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T313 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 yönleri; §3) — P1 çekirdek-künye + K5 Fig-yönleri kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (standardize-eğimler + PIR-tabakası) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
