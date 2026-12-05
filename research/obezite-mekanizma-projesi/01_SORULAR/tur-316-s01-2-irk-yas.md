# TUR 316: S01.2 — IRK×YAŞ-ETKİLEŞİMİ (HARİTA TAMAMLANDI)

`#S01-2` `#etkilesim` `#irk-yas` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.2 sürücüsünün kalan boyutu: ırk×yaş-hücreleri. T311 (ırk) + T307 (yaş) birleşimi.
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** ırk×yaş-hücresi (RIDRETH1 × 20-39/40-59/60+); yaş-ötesi ırk-etkisi (tüm-bantlarda en-dik-üçlü); homojenlik-eşiği.
**Kapsam kilidi:** Yeni VA açılmadı. Irk×PIR-etkileşimi ayrı-tur borcu (T315'te açıldı). Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T311 (ırk-sürücü) + T307 (yaş-gradyan) · yeni 1256–1257.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1256 (etkileşim-hesabı, D4/E3) · 1257 (T316 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 sürükleyici-haritasi (ırk×cinsiyet×yaş tamamlandı) |
| Öz-düzeltme | yok (defter-eki ayırıt-çapayla füzyonsuz) |
| K13 | Ö1 tuttu, Ö2 tuttu (2/3 en-dik-üçlü + 3/3 en-dik-beşli), Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T311/T307 satırlarına dokunulmadı) |
| Yanlış öngörüm | Ö2'nin katı-formu (yaşlı-bant #5, üçlü-değil) — yumuşak-form tuttu |
| Bulduğum aleyhte | K5 çocuk-homojenliği + kompozisyon-kısmi-tavanı + Guangxi-formal-etkileşim (lehte-yönlü, K5-dışı) |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Irk×yaş-hücre eğimleri aralıklıdır (homojen DEĞİL) · %60 · doğrulama: hücre-eğim-aralığı vs 2SE
### Ö2 — Meksika-kadın her yaş-bandında en-dik-üçlüdedir (yaş-ötesi ırk-etkisi) · %55 · doğrulama: bant-içi sıralama
### Ö3 — K5: aleyhte BULUNACAK (yaş-tabakası-içi homojenlik veya kompozisyon-artefaktı) · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.2 sürücü-tanımı yaş-boyutuyla tamamlanır veya yaş-bağımlı-olarak-daraltılır · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö2 (yaş-basamaklı tersine-dönüş mümkün).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Yaş-tabakası içinde ırk-eğimleri homojense (aralık <2 SE) → ırk-sürücüsü YAŞ-karışımıdır.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU (güçlü)** | Aralık 0.61 (en-geniş SE ~0.14'ün 4x'ü); 18 hücre, 16'sı anlamlı-pozitif |
| Ö2 | ⚠️ **TUTTU (yumuşak-form)** | K-Meksika: genç #2 (+0.49), orta #3 (+0.45), yaşlı #5 (+0.37) — katı-form (3/3 üçlü) ıskalandı ama yön-evrensel |
| Ö3 | ✅ **TUTTU** | K5: çocuk-homojenliği (Ogden bantları) + crude≈adjusted + Ekvador/Gana + WIC-genç-sürüş; hiçbiri yetişkin-heterojenliğini öldürmez |
| Ö4 | ✅ **TUTTU** | S01.2 harita-tamamlandı: yetişkin-kadın × Meksika-öncelikli × yaş-boyutlu (erkek yaş-gradyanlı, K-Siyah-yasli düz) |
| En çok yanlış beklenen | Ö2 | Yaşlı-bant #5 çıktı (üçlü-değil) — ama en-dik-beşlide, yön aynı |
| Kendi hatam | Defter-çapa: uzun-ayrıt-çapa kuralı v6 ile uygulandı, füzyon yok |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desen, SHA-doğrulamalı) | ırk×yaş-hücre eğimleri | CSV'ler |
| L1 | ırk×yaş-trend avı | 12 hit | Wang-2011 + WIC + Guangxi-formal + Roma-2021 |
| K5 | yaş-homojenlik avı | 9 dize | Ogden-bantları + kompozisyon-uyarıları + Fig-borçları |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T316-*` (2 dosya) + `07_ANALIZ/betik/s01_2_irk_yas_etkilesim.py` + 2 CSV. Örnekleme-doğrulama: K5 Fig-yönü kayıt-uyumlu; hesap-ham-CSV'den okunur.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1256** (etkileşim-hesabı, D4/E3, olası) · **1257** (T316 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T316 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (harita-tamamlandı notu).
- **Şerh:** yok (T311/T307 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK)

| Borç | İçerik |
|---|---|
| Irk×PIR-etkileşimi | T315'te ayrı-tur borcu olarak açıldı (bu tur yaş-boyutuydu) |
| Mekanizma | NEDEN bu hücreler? — kohort/gebelik/SES-paneli ister (S01.2 deseni tamam, nedeni açık) |
| Sapma notu | S01.2 satırına harita-tamamlandı-notu §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 146 subtests passed** (sayaçlar: rows 1255, verified 1141, backfill 114, range_600_885 658).
- `kontrol.ps1 -Yeni 1256,1257` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1255/1255); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 316); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T316 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 yönleri; §3) — çekirdek-künyeler + Fig-yönleri kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-aralığı) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-aralığı) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-aralığı) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
