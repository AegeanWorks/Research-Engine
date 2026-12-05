# TUR 318: VA-153 — PMID-KİMLİK BAĞIMSIZ-TEKRAR-TÜRETİMİ + VA-144-152 ENVANTERİ

`#VA-153` `#VA-154` `#K12d` `#katalog`

**Tarih:** 2026-11-04
**Hedef:** VA-153 — 627/888/889 iddialarının PMID-kimliklerinin adversarial yeniden-türetimi + VA-144-152 kayıt-boşluğunun envanteri. 2026-10 denetiminin (iddia 931) bulgularını bağımsız-yöntemle teyit; denetimi TEKRARLAMAZ, derecelendirmez.
**Kullanılan tanımlar (okuma/sorgu ÖNCESİ):** PMID-kimliği (EXT_ID→başlık→iddia-eşleşmesi); kayıt-boşluğu (VA-satırı var, kayitlar/-da Fig-kaydı yok); teyit-zinciri (bağımsız-yöntemle aynı-sonuç, yeni-keşif-değil).
**Kapsam kilidi:** Yeni VA açılmadı. Derecelendirme-hükmü YOK (denetime ait). Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** 627/888/889 (kimlik-satırları) + 931 (denetim) · yeni 1260-1261.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1260 (teyit-zinciri, D9/E4) · 1261 (T318 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi — Kural 7) |
| Kapanan borç | VA-153 (doğrulanmış-açık: 4-yanlış-teyit + 1-doğru, gerçek-kimlikler yok) |
| Öz-düzeltme | 1 (kısa kuyruk-ankraj yine tutmadı; uzun-ayrıt-çapa ile onarıldı — kural v4 teyitli) |
| K13 | Ö1 tuttu, Ö2 tuttu (yeniden-türetim-anlamında), Ö3 kısmi (boş-döndü = dürüst-null), Ö4 tuttu |
| Zayıflatan iddiam | yok (denetim-satırlarına dokunulmadı) |
| Yanlış öngörüm | Ö2'nin "yeni-uyumsuzluk" beklentisi (4/4 denetim-listesindeydi — yeni-keşif YOK) |
| Bulduğum aleyhte | 4-yanlış-kimlik (teyit) + VA-152 tur-239 "936" yazım-hatası + derecelendirme-asimetrisi (gözlem, hüküm-değil) |

---

## 1. K13 ÖN-KAYIT (ARAMA/SORGU ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Üç iddianın PMID-künyeleri Europe PMC ile çözülür · %85 · doğrulama: EXT_ID hitCount=1 kayıtları
### Ö2 — EN AZ BİR uyumsuzluk bulunur · %60 · doğrulama: başlık-vs-iddia eşleşme-tablosu
### Ö3 — K5: adversarial ters-doğrulama (PMID'lerin DOĞRU olduğunu kanıtlama-yönü DAHİL çift-kör) · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — VA-153 kapanır (kimlikler doğrulandı/düzeltildi) + VA-144-152 envanteri çıkarılır · %55 · doğrulama: tur sonu VA notu
### En çok yanlış çıkmasını beklediğim: Ö2 (katalog zaten temiz olabilir).
### Taban-oran: S01-sınıfı ~%25–30 (katalog-turları için muhafazakâr).
### FALSİFİKATÖR: Herhangi bir D1/E1 iddianın PMID'si çözülemezse/yanlışsa → o iddia K12d'ye takılır.

## 2. K13 SONUCU (swarm + sorgu dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | 5/5 EXT_ID çözüldü (hitCount=1): 12594514/10562534/11440656/15280384 + 16836633 |
| Ö2 | ⚠️ **TUTTU-AMA-BİLİNEN** | 4/4 uyumsuzluk 2026-10 denetiminin listesiyle BİREBİR örtüştü (iddia 931) — yeni-keşif sıfır; teyit-zinciri değeri var, keşif-değeri yok |
| Ö3 | ⚠️ **KISMİ (boş-döndü)** | K5 en-güçlü kartı bulamadı (denetim-zaten-kapsamlı); boş-dönüş dürüst-null olarak kayda geçti |
| Ö4 | ✅ **TUTTU** | VA-153 doğrulanmış-açık (4-yanlış-teyit + 1-doğru, gerçek-kimlikler YOK) + VA-144-152 envanteri tamam (9/9 tanımlı, 0 kayıt, PMID-listeli) |
| En çok yanlış beklenen | Ö2 | Yeni uyumsuzluk çıkmadı — katalog denetim-sonrası stabil |
| Kendi hatam | Defter-çapa: uzun-ayrıt-çapa v4 kuralı uygulandı, füzyon yok |

## 3. ARAMA + SORGU KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| K5 | adversarial EXT_ID (5 PMID) + başlık-vs-iddia eşleşme-tablosu | 4-yanlış + 1-doğru teyidi | kayıt-şablonu |
| L1 | VA-144-152 tur-dosyalari taraması + kayitlar-grep | 9/9 VA tanımlı, 0 kayıt (Fig-borcu) + PMID-listeleri | envanter-kaydi |
| Doğrulama | Europe PMC REST EXT_ID (ana-oturum, spot-check) | 16836633 OA + 5 hitCount=1 | K14 künye-teyiti |

Kayıtlar: `02_LITERATUR/kayitlar/2026-va153-T318-*` + `2026-va154-T318-*` (2 dosya). Örnekleme-doğrulama: 888↔16836633 eşleşmesi defter-satırıyla çapraz-teyitli; 889-şerhi defterde mevcut (yeniden-yazılmadı).

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1260** (teyit-zinciri, D9/E4, olası) · **1261** (T318 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T318 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia).
- **Şerh/değişiklik YOK:** 627/632/888/889/891 satırlarına dokunulmadı (denetim-hükümleri aynen durur; asimetri-gözlemi 1261'de not edildi).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK)

| Borç | İçerik |
|---|---|
| VA-154 | VA-144-152 kayıt-boşluğu (9 VA, PMID-listeli envanter hazır; Fig-kayıtları ayrı tur ister — 3'erli dalgalar önerilir) |
| VA-152 tur-dosyası | Tur-239'daki 5× "936" yazımı → tur-sahibine düzeltme-notu (bu turda dosya-değişikliği YOK) |
| Sapma notu | Envanter tur-dosyası-beyanına dayanır (Fig-doğrulaması VA-154'ün işi) |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 147 subtests passed** (sayaçlar: rows 1259, verified 1145, backfill 114, range_600_885 662).
- `kontrol.ps1 -Yeni 1260,1261` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1259/1259); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 318); §10 K12d: yeni satır yok (D9/E4 + D9); §11 ✅ (Son tur T318 = max tur); §12 ✅; §13 ✅. Toplam **25 SORUN — 24'ü ön-borç** (23× VA-RAPOR + K12d-1162) **+ 1 yapısal**: K0 INDEX 36.1KB > 36KB (T318-satırı tavanı aştı; tek-taraflı düzeltme yok — koordinasyon borcu).
- `pmid` hedefli Europe PMC doğrulaması (5 EXT_ID; §3) — hepsi hitCount=1, künye-uyumlu (4-yanlış + 1-doğru teyitli).
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar Europe PMC EXT_ID-kayıtlarından (künye-başlıklar) + L1 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
