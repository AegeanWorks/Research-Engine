# TUR 323: S01.2 — ALIM-FARKLILAŞTIRMA TESTİ NHANES-RAPORUYLA YAPILAMAZ (FALSİFİKATÖR ATEŞLENDİ, HİPOTEZ DEĞİL ARAÇ ÖLDÜ)

`#S01-2` `#alim` `#raporlama-yanliligi` `#K5` `#falsifikator`

**Tarih:** 2026-11-04
**Hedef:** S01.2 mekanizma-adayı (alım-farklılaştırıcı): NHANES 24-saat-hatırlatmasıyla şiddetli-vs-obez-olmayan şeker/kcal farkı testi. Yanlılık-tavanı ÖN-kayıtlı.
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** alım-farkı (şiddetli-vs-obez-olmayan, ham + MEC-ağırlıklı); yanlılık-tavanı (%10/%20/%30 duyarlılık-bantları); ölçüm-tavanı (araç-hipotezi-öldürür, biyolojik-hipotezi-değil).
**Kapsam kilidi:** Yeni VA açılmadı. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T311-sürücü (mekanizma-sorusu) · yeni 1270–1271.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1270 (falsifikatör-hesabı, D4/E3, olası) · 1271 (T323 kapanış-sentezi, D9, olası/veri yok) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | Alım-farklılaştırıcının NHANES-raporu-testi (araç-ölü, hipotez-açık) |
| Öz-düzeltme | 1 (defter-çapa kuralı v6 teyit edildi: kısa-kuyruk + ayraçlı-çapa, füzyonsuz) |
| K13 | Ö1 yanlış (fark YOK), Ö2 geçersiz-kaldı, Ö3 GÜÇLÜ-tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T311/sürücü-satırlarına dokunulmadı — desen AYAKTA) |
| Yanlış öngörüm | Ö1 (pozitif-ayrışma bekledim; ham-fark −0.14g/−8.7kcal, NS) |
| Bulduğum aleyhte | FALSİFİKATÖR (ateşlendi, tam-isabet) + K5 DLW-gerçek-farkı (maskeli +189 kcal, OR 3.7-4.5) + eksik-bildirim-tavanları |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Şiddetli-grup ANLAMLI-pozitif alım-farkı gösterir (yanlılık-tavanını aşar) · %45 · doğrulama: ham + MEC-ağırlıklı dönem-serisi
### Ö2 — Fark ≥%10 (tavan-altı DEĞİL) ve işaret-pozitif · %40 · doğrulama: duyarlılık-bantları
### Ö3 — K5: aleyhte BULUNACAK (yanlılık-tam-açıklama VEYA gerçek-fark-kanıtı) · %55 · doğrulama: ayrı K5 geçişi
### Ö4 — Alım-farklılaştırıcı ya aday-olur ya elenir · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö1 (yanlılık SSB'yi de yutar — en muhtemel sonuç fark-bulunamamasıdır).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Ham-ve-ağırlıklı fark İKİSİ de NS/sıfır-civarıysa (işaret-rastgele) → NHANES-raporu AYIRT-EDEMEZ (araç-ölümü; biyolojik-hüküm YOK).

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ❌ **YANLIŞ (falsifikatör ateşi)** | Şeker −0.14g (SE 1.46), kcal −8.7 (SE 27.6); dönem-farkları rastgele-sarmal |
| Ö2 | — **GEÇERSİZ-KALDI (ölçüm-tavanı)** | Tavan-sorusu anlamsızlaştı: fark YOKSA tavan-test edilemez |
| Ö3 | ✅ **GÜÇLÜ-TUTTU** | Emond-2014 (DLW-doğrulanmış, n=250): GERÇEK-bildiricilerde +189 kcal/gün (+%9.0, p=0.003) + içecek +147 (+%82.6) + OR 3.7-4.5; ham-örneklemde maskeli (−15, NS) |
| Ö4 | ✅ **TUTTU** | S01.2 mekanizması AÇIK (alım-boyutu DLW-verisine muhtaç); T311-sürücü-haritası + sağlamlık-zinciri AYAKTA |
| En çok beklenen yanlış | Ö1 | Korku gerçekleşti — ama bu turun TASARLANAN sonucuydu (falsifikatör çalıştı) |
| Kendi hatam | K13 metni "SSB-gram" dedi, hesap "toplam-şeker" yaptı (FNDDS-eşlemesi harici-bağımlılık olurdu — §5 sapma-notunda belgelendi, falsifikatör-yapısı aynı) |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 9 döngü (2003-2023; DR1TOT manifest-doğrulamalı, SHA) | ham + ağırlıklı şeker/kcal serisi | CSV'ler |
| L1 | eksik-bildirim taraması (230 hit) | Emond/Howes/CLEVER/Portekiz/Waterworth/Sınıf-III | yanlılık-tavanları |
| K5 | ters-yönlü destek-avı | Emond-2014 Fig-düzeyi (DLW) + 100%-meyve-suyu-negatif-kontrolü | §5 ayrışım-notu |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T323-*` (2 dosya) + `07_ANALIZ/betik/s01_2_alim_farki.py` + 2 CSV. Örnekleme-doğrulama: Emond-künye + yön-uyumu Europe PMC-teyitli (PMID 23867782); betik-ham-CSV'den okundu.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1270** (falsifikatör-hesabı, D4/E3, olası) · **1271** (T323 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T323 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (araç-ölümü notu — §2b 3-hücre).
- **Şerh:** yok (T311-sürücü + T313/T315/T316/T317 sağlamlık-satırları aynen durur).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR + SAPMALAR (yeni VA YOK)

| Kalem | İçerik |
|---|---|
| DLW-doğrulanmış alım-farkı | S01.2 mekanizmasının gerçek testi ayrı-veri ister (tur-dışı) |
| K13-metni vs hesap | K13 "SSB-gram" yazdı; hesap "toplam-şeker" yaptı (FNDDS-eşlemesi harici-bağımlılık olurdu — §2.4 K12f-gerekçe). Falsifikatör-yapısı AYNI; sapma BURADA belgelenmiştir |
| Sapma notu | S01.2 satırına araç-ölümü-notu §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 148 subtests passed** (sayaçlar: rows 1269, verified 1155, backfill 114, range_600_885 672).
- `kontrol.ps1 -Yeni 1270,1271` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1269/1269); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 323); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T323 = max tur); §12 ✅; §13 ✅. Toplam **25 SORUN — 24'ü ön-borç** (23× VA-RAPOR + K12d-1162) **+ 1 yapısal**: §4 K0 INDEX 36.8KB > 36KB (T323-satırı tavanı aştı — koordinasyon borcu, tek-taraflı düzeltme YOK).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 Fig-yönleri; §3).
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → (koşuldu, sonuç aşağıda).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 Fig-yönleri; §3) — 41368199 OA-teyitli + K5-künyeleri kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (ham-vs-ağırlıklı fark-oranları) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında (katil-değil, araç-kapanışı).
