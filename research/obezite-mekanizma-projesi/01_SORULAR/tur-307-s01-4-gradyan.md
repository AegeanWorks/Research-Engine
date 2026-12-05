# TUR 307: S01.4 — YAŞ-CİNSİYET GRADYANI (YENİDEN-HARİTALANDI: 30-49 SÜRÜKLER)

`#S01-4` `#gradyan` `#NHANES` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.4 — en-çok-kayan alt-gruplar (Advance Data 347: kadın 20–29 +13.1 kg, erkek 60–74 +14.9 kg): NHANES mikroverisiyle modern-pencerede replikasyon. (T306 numarası peer VA-168 turuna ait olduğundan T307'ye yeniden numaralandı; kayıtlar + betik taşındı, içerik değişmedi.)
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** yaş-cinsiyet-hücresi (10-yıllık bant × cinsiyet); sürükleyici-küme (en-dik-eğim); gradyan-yok (hücre-eğimleri homojen, örtüşen GA).
**Kapsam kilidi:** Yeni VA açılmadı. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** Advance Data 347 (PMID 15544194) · yeni 1232–1233.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1232 (gradyan-haritasi, D4/E3) · 1233 (T307 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.4 gradyan-haritasi (yeniden-haritalandı) |
| Öz-düzeltme | 1 (betik URL-desen + [:4]/[:6] + BMXWT/KeyError + iloc — 4 hata, hepsi kapanış-öncesi yakalandı) |
| K13 | Ö1 yanlış (beklenen-hücreler çöktü), Ö2 kısmi (gradyan var, yeri değişti), Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T01 satırlarına dokunulmadı) |
| Yanlış öngörüm | Ö1 (modern-pencerede 20-29K/60-74E bekledim; 30-49 çıktı) |
| Bulduğum aleyhte | Penman homojen-kayma (Fig) + kompozisyon-uyarıları + db508-kesit-tersi + 60-69-düzlüğü |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — 20–29 kadın + 60–74 erkek en-hızlı-kayan dilimler olarak doğrulanır · %60 · doğrulama: hücre-eğim sıralaması
### Ö2 — Gradyan 2000-sonrası da sürer (kohort değil dönem) · %50 · doğrulama: eğim-aralığı homojen-değil
### Ö3 — K5: kompozisyon-artefaktı VEYA null-seri BULUNACAK · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.4 kapanır (gradyan-doğrulandı + sürükleyici-küme) veya negatif-kapanır · %55 · doğrulama: tur sonu S01.4 notu
### En çok yanlış çıkmasını beklediğim: Ö1 (Advance-347 eski seri; kompozisyon kaymış olabilir).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Hücre-eğimleri homojense (gradyan YOK) → S01.4 "gradyan-yok" olarak negatif-kapanır.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ❌ **YANLIŞ (yer-değiştirdi)** | Modern-pencerede en-dik: E30-39 (+0.37), K30-39 (+0.32), E40-49 (+0.27); beklenenler: K20-29 yedinci (+0.20), E60-69 SONUNCU (+0.08, Δ+0.86kg/24yıl) |
| Ö2 | ⚠️ **KISMİ (gradyan var, yeri değişti)** | 4.6x yayılım (homojen DEĞİL) ama sürükleyici-küme 30-49; 60-69 düzlüğü iki cinsiyette de |
| Ö3 | ✅ **TUTTU** | Penman (Fig) + Flegal/Razak yönü + kompozisyon-uyarıları + db508-kesit-tersi (40-59 en-yüksek: eğim-bulgusuyla tutarlı — 30-49 biriktirir, 40-59 stoklar) |
| Ö4 | ✅ **TUTTU** | S01.4 "gradyan-yeniden-haritalandı: 30-49 sürükler, 60-69 düz" olarak güncellendi |
| En çok yanlış beklenen | Ö1 | Korku gerçekleşti — ama falsifikatör ateşlenmedi (gradyan var, homojen değil) |
| Kendi hatam | Betik-ön-hata ×4 (URL-desen, [:4]/[:6], BMXWT-sütunu, iloc) — tamamı kapanış-öncesi yakalandı; CSV'ler düzeltilmiş-koşumdan |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desenli indirme, SHA-doğrulamalı) | 11/11 OK | hücre-trend + eğim-sıralama CSV'leri |
| P1 | Advance Data 347 (PMID 15544194, meta-kayıt) | Tablo 7/6/10/9 hücreleri | K20-29 +13.1 / E60-74 +14.9 doğrulandı |
| K5 | gradyan-karşıtı av | Penman Fig + Flegal/Razak + kompozisyon + db508-kesiti | sınır-çerçevesi |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-04-T307-*` (2 dosya; T306 etiketinden taşındı) + `07_ANALIZ/betik/s01_4_yas_cinsiyet_gradyan.py` + 2 CSV. Örnekleme-doğrulama: P1 künye/yön-uyumu + PMID-teyit (15544194); K5 Fig-yönü kayıtla uyumlu.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1232** (gradyan-haritasi, D4/E3, olası) · **1233** (T307 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T307 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.4 (3-hücreli tablo-kuralına uygun şerh).
- **Şerh:** yok (T01 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR + KURAL-KAYDI (yeni VA YOK)

| Borç | İçerik |
|---|---|
| İkincil analiz | 70+ ayrıştırması (70-74 vs 75+) + yaş-standardize seri + hücre-içi-yaş-kayması düzeltmesi |
| Yeniden-numaralandırma | T306→T307 (peer dosyası 8 dk daha eski: ilk-yazan-korur); kayıtlar+betik-ref'leri taşındı, içerik değişmedi |
| Sapma notu | S01.4 satırına not `soru-haritasi.md` §2b 3-hücre kuralıyla işlendi (uzun-satır bölünmedi) |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed** (sayaçlar: rows 1231, verified 1117, backfill 114, range_600_885 634 — peer T306 satırları 1227–1231 diskten dahil).
- `kontrol.ps1 -Yeni 1232,1233` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1231/1231); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (T306 peer'in, T307 benim — ilk-yazan-korur); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T307 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (1 PMID; §6 P1) — 15544194 meta-kayıt + yön-uyumu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-sıralaması) + P1 Fig-hücreleri + K5 kayıtları; yokluk-hükümleri `olası/veri yok` tavanında.
- **Sıralama notu:** T306-çarpışması çözüldü — peer dosyası daha eski → peer T306'da kaldı, benim tur+kayıtlar+betik-ref'leri T307'ye taşındı (içerik değişmedi).
