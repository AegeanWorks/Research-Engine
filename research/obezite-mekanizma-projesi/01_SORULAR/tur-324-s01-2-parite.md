# TUR 324: S01.2 — PARİTE MEKANİZMA-ADAYI ELENDİ (YOĞUN-MARJİNDE DOZ-YANIT YOK)

`#S01-2` `#parite` `#falsifikator` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.2 kuyruk-sürücüsünün mekanizma-adayı: parite (canlı-doğum-sayısı). NHANES reprodüktif-hikâye + BMI, 10 döngü, yoğun-marjinal doz-yanıt testi. (T310 numarası peer VA-162 turuna ait olduğundan T324'e taşındı; kayıtlar T324-etiketli yazıldı.)
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** parite-gradyanı (1-2 vs 3+ şiddetli-% eğim-farkı); yoğun-marjinal-test (anneler-arası doz-yanıt); ekstansif-marjin (annelik-vs-değil — tasarım-dışı).
**Kapsam kilidi:** Yeni VA açılmadı. Emzirme-ayrıştırma K5-borcu (hüküm-dışı). Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T311-sürücü (yetişkin-kadın) · yeni 1272–1273.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1272 (parite-hesabı, D4/E3, olası) · 1273 (T324 kapanış-sentezi, D9, olası/veri yok) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 parite-adaylığı (yoğun-marjinde ELENDİ; ekstansif-marjin açık) |
| Öz-düzeltme | 1 (RHQ160-tarama-sorusu varsayımı ÇÖKTÜ — 2003+ betik-içi keşif ile düzeltildi, P0 tasarım-dışı bırakıldı) |
| K13 | Ö1 yanlış (gradyan YOK), Ö2 geçersiz-kaldı, Ö3 GÜÇLÜ-tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T311-sürücü-satırları aynen durur — sürücü HARİTASI geçerli, mekanizma-adayı elendi) |
| Yanlış öngörüm | Ö1 (pozitif-gradyan bekledim; P1-2 +0.28 vs P3+ +0.31 PARALEL) |
| Bulduğum aleyhte | K5 ALSWH-ayarlı-null + Pacy-ters-J + MOAD-marjinal + emzirme-karıştırma + yaş-konfounder |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Parite-gradyanı ANLAMLI-pozitif (3+ > 1-2 eğimi) · %55 · doğrulama: yoğun-marjinal eğim-farkı
### Ö2 — Yaş-ayarlaması gradyanı SIFIRLAMAZ · %45 · doğrulama: yaş-katmanlı segment (gerekirse)
### Ö3 — K5: aleyhte BULUNACAK (null-kohort VEYA emzirme-konfounder VEYA yaş-artefaktı) · %55 · doğrulama: ayrı K5 geçişi
### Ö4 — Parite ya S01.2-mekanizma-adayı OLARAK mühürlenir ya ELENİR · %60 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö2 (yaş-ayarlaması gradyanı SIFIRLAYABİLİR — falsifikatörün ilk kolu).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Yoğun-marjinal gradyan NS/sıfırsa → parite ELENİR (S01.2 mekanizma-araması daralır).

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ❌ **YANLIŞ (falsifikatör ateşlendi)** | P1-2 +0.276 (SE 0.062) vs P3+ +0.308 (SE 0.042) — fark 0.03, GA'lar tam-örtüşür |
| Ö2 | — **GEÇERSİZ-KALDI (moot)** | Test-edilecek gradyan YOK (Ö1 çöktü); yaş-katmanı gereksizleşti |
| Ö3 | ✅ **GÜÇLÜ-TUTTU** | ALSWH ayarlı-null (n=8009, GEE) + Pacy ters-J Fig (OR 0.47) + MOAD marjinal + emzirme-karıştırma + yaş-konfounder |
| Ö4 | ✅ **TUTTU** | Parite ELENDİ (yoğun-marjinde); ekstansif-marjin açık-bırakıldı (ayrı test ister) |
| En çok yanlış beklenen | Ö2 | Yaş-ayarına gerek kalmadı — gradyan ham-düzeyde YOKTU |
| Kendi hatam | RHQ160-tarama-sorusu varsayımı (nullipar-ayrışır sandım); betik-içi keşifle düzeltildi, P0 tasarım-dışı bırakıldı, analiz yoğun-marjine daraltıldı |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 10 döngü (1999-2018; manifest-desen, SHA-doğrulamalı; rhq160) | P1-2/P3+ paralel-seriler + eğimler | CSV'ler |
| L1 | parite-obezite taraması (485 hit, 2026-11-04) | Fig-düzeyli çekirdek (Fig-düzeyli çekirdek + Fig-borcu-listesi) | kayıt L1 |
| K5 | parite-null avı | ALSWH + Pacy + MOAD + emzirme + yaş-konfounder | kayıt K5 |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T324-*` (2 dosya) + `07_ANALIZ/betik/s01_2_parite_aracilik.py` + 2 CSV. Örnekleme-doğrulama: tur-dosyasındaki K13-sayıları betik-CSV'siyle eşleşir (eğim +0.276/+0.308).

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1272** (parite-hesabı, D4/E3, olası) · **1273** (T324 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T324 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (parite-elendi notu).
- **Şerh:** yok (T305/T311/T313/T316/T317 satırları aynen durur).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK)

| Borç | İçerik |
|---|---|
| Ekstansif-marjin | Annelik-vs-değil karşılaştırması (nullipar-ayrışımı tarama-sorusu ister; bu tur tasarım-dışı bıraktı) |
| Emzirme-ayrıştırma | Emzirme-süresi × parite-etkileşimi (K5-borcu; ayrı veri-turu ister) |
| 2021-23 RHQ | RHQ_L soru-kodu değişikliği (rhq160→bilinmeyen) — kod-kitabı-borcu; 10-döngü yeterli görüldü |
| Sapma notu | S01.2 satırına parite-elendi-notu §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 147 subtests passed** (sayaçlar: rows 1271, verified 1157, backfill 114, range_600_885 676).
- `kontrol.ps1 -Yeni 1272,1273` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1271/1271); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (max tur 324); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T324 = max tur); §12 ✅; §13 ✅. Toplam **25 SORUN — 24'ü ön-borç** (23× VA-RAPOR + K12d-1162) **+ 1 yapısal**: §4 K0 INDEX 36.9KB > 36KB (T324-satırı tavanı aştı — koordinasyon borcu, tek-taraflı düzeltme YOK).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 Fig-yönleri; §3).
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → (koşuldu, sonuç aşağıda).
- K14: sayılar bağımsız-hesap CSV'sinden (parite-egrim-farkı) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında (katil-değil, aday-eleme).
