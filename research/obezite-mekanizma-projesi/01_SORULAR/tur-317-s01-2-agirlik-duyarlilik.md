# TUR 317: S01.2 — AĞIRLIK-DUYARSIZLIK TESTİ (HAM = AĞIRLIKLI, DESEN MÜHÜRLÜ)

`#S01-2` `#duyarlilik` `#yanit-yanliligi` `#K5`

**Tarih:** 2026-11-04
**Hedef:** T305 deseninin en-büyük metodolojik açığı: NHANES yanıt-oranı %76.3→%25.7 çökerken ağırlıklandırma trendi kurtarıyor mu? Ham-vs-MEC-ağırlıklı paralel-eğim testi.
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** ham-eğim (ağırlıksız-ortalama eğimi); fark-oranı (|ham-ağırlıklı|/ağırlıklı); duyarlı-değil (fark <%30 + işaret-aynı).
**Kapsam kilidi:** Yeni VA açılmadı. Gözlenmeyen-seçim K12i dürüstlük-sınırıdır (falsifikatör-değil). Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T305/Ç-1225-1226 (desen) · yeni 1258–1259.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1258 (ham-vs-ağırlıklı, D4/E3) · 1259 (T317 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 desen-sağlamlığı (üçlü-mühür: ham=standardize=ağırlıksız) |
| Öz-düzeltme | yok (defter-eki ayırıt-çapayla füzyonsuz; betik ilk-koşumda temiz) |
| K13 | Ö1 tuttu, Ö2 güçlü-tuttu (%0.2!), Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T305 satırlarına dokunulmadı) |
| Yanlış öngörüm | yok (yanıt-çöküşü korkusu boşa çıktı — post-stratifikasyon yeterli) |
| Bulduğum aleyhte | K5 Ward (yanlış-hedef: öz-bildirim≠MEC-ölçüm, yargıyla elendi) + Fakhouri/dalga-uyarıları (sınır) |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Ham ve ağırlıklı eğimler AYNI yönde anlamlı-pozitif · %70 · doğrulama: paralel-hesap
### Ö2 — Fark-oranı <%30 (büyüklük-istikrarı) · %55 · doğrulama: |ham-ağırlıklı|/ağırlıklı
### Ö3 — K5: yanıt-yanlılığı VEYA kompozisyon-artefaktı BULUNACAK · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.2 ya mühürlenir (duyarlı-değil) ya ölçüm-şerhine düşer · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö2 (ham/ağırlıklı makası büyük çıkabilir — özellikle 2021-23 düşük-yanıt dalgasında).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Ham-vs-ağırlıklı eğim işaret-çapraz VEYA fark ≥%100 → T305-deseni AĞIRLIK-ARTEFAKTIDIR.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | Ham +0.2283 (GA [0.201,0.255]) vs ağırlıklı +0.2279 (GA [0.190,0.266]) — İKİSİ anlamlı-pozitif |
| Ö2 | ✅ **GÜÇLÜ-TUTTU** | Fark-oranı %0.2 (4-ondalıkta eşit!) — %30 eşiğinin 150'de-biri |
| Ö3 | ⚠️ **KISMİ (yanlış-hedef + sınır)** | Ward-2016 öz-bildirime ait (MEC-ölçümümüze işlemez — yargıyla elendi, kayda geçti); Fakhouri/dalga-uyarıları sınır-olarak kalır |
| Ö4 | ✅ **TUTTU** | S01.2 deseni üçlü-mühürlü (ham/standardize/ağırlıksız); mekanizma AÇIK |
| En çok yanlış beklenen | Ö2 | Makas %0.2 çıktı — korkulan 2021-23-bozulması gerçekleşmedi |
| Kendi hatam | — | Plan-PMID hatası yok; K5-yön Karar-notuyla ayrıştı (lehte/a ITS) |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desen, SHA-doğrulamalı) | ham + ağırlıklı paralel-eğimler | CSV'ler |
| L1 | ağırlık-duyarlılık taraması | 45 hit | Haddad-marjinal-etki + Fakhouri-borcu |
| K5 | yanıt-tersinme avı | Ward-Fig + Fakhouri + dalga-uyarıları + OverviewBrief-birincil | sınır-çerçevesi (katil-değil) |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T317-*` (2 dosya; T-sonekleri T317) + `07_ANALIZ/betik/s01_2_agirlik_duyarlilik.py` + 2 CSV. Örnekleme-doğrulama: K5 Fig-yönü kayıt-uyumlu; hesap-ham-CSV'den okunur.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1258** (ham-vs-ağırlıklı, D4/E3, olası) · **1259** (T317 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T317 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (üçlü-mühür notu).
- **Şerh:** yok (T305 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK)

| Borç | İçerik |
|---|---|
| Gözlenmeyen-seçim | Ağırlıklandırma-dışı seçim (K12i dürüstlük-sınırı; falsifikatör-değil) |
| 2017-20 P_-penceresi | Hariç-tutma duyarlılığı (tur-dışı) |
| Sapma notu | S01.2 satırına üçlü-mühür-notu §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 147 subtests passed** (sayaçlar: rows 1257, verified 1143, backfill 114, range_600_885 660).
- `kontrol.ps1 -Yeni 1258,1259` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1257/1257); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 317); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T317 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 yönleri; §3) — P1 çekirdek-künye + Fig-yönleri kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (ham-vs-ağırlıklı) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
