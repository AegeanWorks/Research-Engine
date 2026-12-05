# TUR 314: S01.4 — 70+ AYRIŞIMI + YAŞ-STANDARDİZASYON DUYARLILIĞI (GRADYAN MÜHÜRLENDİ)

`#S01-4` `#duyarlilik` `#standardizasyon` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.4 T307/T309 bulgularının iki zayıf noktası: (a) 70+ toplulaştırması (70–74 vs 75+ ayrışınca gradyan duruyor mu?), (b) yaş-standardizasyon duyarlılığı. T309 kapanış-borçlarının tahsil turu.
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** 70+-ayrışımı (70–74 vs 75+ eğim-karşılaştırması); standardize-eğim (2000-Census doğrudan); homojenlik-eşiği (aralık <2 SE).
**Kapsam kilidi:** Yeni VA açılmadı. Irk×PIR-etkileşimi ayrı-tur borcu. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T307/T309 (gradyan-haritasi) · yeni 1252–1253.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1252 (duyarlılık-hesabı, D4/E3) · 1253 (T314 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.4 saha-kapanışı (gradyan mühürlendi; yorum-boyutu ayrı soru) |
| Öz-düzeltme | 1 (defter-çapa kuralı v6: kısa-kuyruk-ankraj DÖRDÜNCÜ kez tutmadı; uzun-ayrıt-çapa zorunlu) |
| K13 | Ö1 tuttu, Ö2 tuttu, Ö3 tuttu (en-güçlü kart lehte-çalıştı), Ö4 tuttu |
| Zayıflatan iddiam | yok (T307/T309 satırlarına dokunulmadı) |
| Yanlış öngörüm | yok (70+-tersine-dönüş korkusu gerçekleşmedi — 70-74 ≈ 75+) |
| Bulduğum aleyhte | K5 (Gray yaş-trajektörleri + HSTAT crude≈adjusted + Ekvador/Gana + hücre-içi-yaş) — en-güçlüsü lehte |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — 70-74 ile 75+ AYNI yön/büyüklükte çıkar (toplulaştırma masumdur) · %60 · doğrulama: ayrışmış eğimler
### Ö2 — Standardize-sıralama ham-sıralamayla aynıdır (30-49 önderliği sürer) · %60 · doğrulama: standardize-eğim-sıralaması
### Ö3 — K5: kompozisyon-artefaktı VEYA standardize-null BULUNACAK · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.4 saha-kapanışına gider veya ölçüm-şerhine düşer · %55 · doğrulama: tur sonu S01.4 notu
### En çok yanlış çıkmasını beklediğim: Ö1 (70-74 bandı düz çıkarsa sürükleyici-küme yeniden yazılır).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Standardize-eğimler homojense VEYA 70+-ayrışımı gradyanı tersine-çevirirse T309-hükmü geri alınır.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | 70-74 +0.24 (SE 0.069) vs 75+ +0.24 (SE 0.028) — AYNI (SE-bantları örtüşür) |
| Ö2 | ✅ **TUTTU** | Standardize-toplam +0.22 (ham-sıralamayla aynı yön); 30-39 en-dik, 60-69 en-düz korunur |
| Ö3 | ⚠️ **TERSİNE-TUTTU** | K5'in en-güçlü kartı (HSTAT crude≈adjusted ±0.2pp) lehte-çalıştı; null-av boş; kompozisyon kısmi-sınırda |
| Ö4 | ✅ **TUTTU** | S01.4 saha-kapandı: gradyan = 30-49 sürükler, 60-69 düz, 70+ nötr |
| En çok yanlış beklenen | Ö1 | Korku gerçekleşmedi: toplulaştırma masum çıktı |
| Kendi hatam | Defter-çapa kuralı: kısa kuyruk-ankraj DÖRDÜNCÜ kez tutmadı (T296/T301/T313/T314); kural v6 = uzun-ayrıt-çapa zorunlu |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desen, SHA-doğrulamalı) | 70+-ayrışım + standardize-eğimler | CSV'ler |
| L1 | standardize-değişim taraması | 1116 hit → ilk-100 | Li-2025 yöntem-şablonu + de Groot + Zhong/A4 Fig-borcu |
| K5 | standardizasyon-karşıtı av | Gray-trajektörleri + HSTAT + Ekvador/Gana + hücre-içi-yaş | sınır-çerçevesi |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-04-T314-*` (2 dosya) + `07_ANALIZ/betik/s01_4_yas_duyarlilik.py` + 2 CSV. Örnekleme-doğrulama: K5 Fig-yönleri kayıt-uyumlu; hesap-ham-CSV'den okunur.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1252** (duyarlılık-hesabı, D4/E3, olası) · **1253** (T314 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T314 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.4 (saha-kapanış notu).
- **Şerh:** yok (T307/T309 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR + KURAL-KAYDI (yeni VA YOK)

| Borç | İçerik |
|---|---|
| İkincil analiz | 2017-20 P_-penceresi hariç-tutma + hücre-içi-yaş-kayması düzeltmesi (duyarlılık-analizi) |
| Kalıcı kural (v6) | Defter-ekleri: oldString = AYIRT-EDİCİ UZUN-CÜMLE + kuyruk (örn. sonuç-cümlesi + "\| ... \| TNNN §2 \| VA \|"); KISA kuyruk-ankrajı ("· TNNN §2 · VA \|") DÖRT KEZ tutmadı. newString = AYNI + yeni-satır(lar) + boşluk + Durum-satırı |
| Sapma notu | S01.4 satırına saha-kapanış-notu §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 144 subtests passed** (sayaçlar: rows 1251, verified 1137, backfill 114, range_600_885 654).
- `kontrol.ps1 -Yeni 1252,1253` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1251/1251); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 314); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T314 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 yönleri; §3) — çekirdek-künye + Fig-yönleri kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (70+-ayrışım + standardize-eğimler) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
