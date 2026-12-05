# TUR 309: S01.1 — CİNSİYET-AYRIŞMASI YOK (PARALEL-SÜRÜŞ + ERKEK-YAVAŞLAMA)

`#S01-1` `#cinsiyet` `#NHANES` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.1 — erkek-ortalama 2005-06'dan sonra durdu mu, kadın sürükledi mi? NHANES mikroverisiyle replikasyon (P1'in ırk×cinsiyet-çözümünü bağımsız-hesapla test).
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** plato (segment-eğim≈0, NS); ayrışma (cinsiyet-eğim-farkı); kırılma-penceresi (2005-06 ±2 döngü).
**Kapsam kilidi:** Yeni VA açılmadı. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T01-B2 + P1 (NHSR-122) · yeni 1234–1235.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1234 (paralel-sürüş, D4/E3) · 1235 (T309 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.1 (ayrışma-yok negatif-kapanış; ırk×cinsiyet-yeniden-formülasyon notu) |
| Öz-düzeltme | 1 (betik: BMXWT-sütunu + seqn-tanımı + iloc; kapanış-öncesi yakalandı) |
| K13 | Ö1 yanlış (paralel-sürüş), Ö2 kısmi (yavaşlama-var/plato-yok), Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T01 satırlarına dokunulmadı) |
| Yanlış öngörüm | Ö1 (erkek-plato beklentisi çöktü; geç-dönem +0.19/yıl) |
| Bulduğum aleyhte | Ogden-2020 iki-cinsiyet-artışı + Sun erkek-dik + kompozisyon-uyarıları + K-Siyah/K-Diğer düzlükleri |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Erkek-genel NS + kadın-genel anlamlı-pozitif (ayrışma) · %60 · doğrulama: cinsiyet-trend Fig'i
### Ö2 — Kırılma 2005-06 penceresinde anlamlıdır · %50 · doğrulama: segment-eğim-farkı
### Ö3 — K5: plato-çürüten seri VEYA kompozisyon-artefaktı BULUNACAK · %55 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.1 kapanır (zamanlama-doğrulandı) veya negatif-kapanır · %55 · doğrulama: tur sonu S01.1 notu
### En çok yanlış çıkmasını beklediğim: Ö2 (kırılma-yılı kayabilir; yumuşak-dönüş çıkabilir).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: İki cinsiyet eğrisi de kırılmazsa (paralel-sürüş) → S01.1 "ayrışma-yok" olarak negatif-kapanır.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ❌ **YANLIŞ (paralel-sürüş)** | E +0.1985 (SE 0.034) vs K +0.1993 (SE 0.015) — NOKTA-AYNI, ikisi de p<0.001; erkek-plato YOK |
| Ö2 | ⚠️ **KISMİ (yavaşlama-var/plato-yok)** | E 0.50→0.19 (yavaşlama ama durma DEĞİL); K 0.15→0.21 (hızlanma); P1'in ırk-hücre kırılması yön-uyumlu |
| Ö3 | ✅ **TUTTU** | Ogden-2020 iki-cinsiyet-artışı + Sun erkek-dik + kompozisyon-uyarıları (yanıt-çöküşü, Hispanik-kırılma, Asya-eklemesi, 88/100 eşik-asimetrisi) |
| Ö4 | ✅ **TUTTU** | S01.1 ayrışma-yok-negatif kapandı; ırk×cinsiyet-yeniden-formülasyon notu (yeni-VA yok) |
| En çok yanlış beklenen | Ö2 | Kırılma-yılı kaymadı — kırılma-TÜRÜ değişti (plato → yavaşlama) |
| Kendi hatam | Betik-ön-hata ×3 (BMXWT-sütunu, seqn-tanımı, iloc) — kapanış-öncesi yakalandı; CSV'ler düzeltilmiş-koşumdan |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desenli, SHA-doğrulamalı) | 11/11 OK | cinsiyet + ırk×cinsiyet-hücre CSV'leri |
| P1 | NHSR-122 (PMID 30707668, PDF-tam) | Tablo 1/2/5/7 Fig-çıkarımı | ırk-hücre-plato + toplam-satır-çürütmesi |
| L1 | cinsiyet-trend taraması | 89 hit | Sun-2022 Fig + A2-A10 Fig-borcu + P1-çapraz |
| K5 | plato-karşıtı av | Ogden-2020 + Hales + Fryar-toplam + Sun-ters-yön + kompozisyon | sınır-çerçevesi |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-01-T309-*` (3 dosya) + `07_ANALIZ/betik/s01_1_cinsiyet_trend.py` + 2 CSV. Örnekleme-doğrulama: betik-hücreleri P1-Fig yönüyle uyumlu (yön-karşılaştırması §2); PMID-künye teyitli.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1234** (paralel-sürüş, D4/E3, olası) · **1235** (T309 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T309 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.1 (3-hücre kuralıyla şerh).
- **Şerh:** yok (P1 kaydına dokunulmadı — kayıt swarm-çıktısıdır).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK)

| Borç | İçerik |
|---|---|
| İkincil analiz | 2005-06 kırılma-testi (segment-SE/CI ile) + 70+ ayrıştırması + 2017-20 P_-penceresi (dışarıda bırakıldı) |
| Sapma notu | S01.1 satırına not `soru-haritasi.md` §2b 3-hücre kuralıyla işlendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed** (sayaçlar: rows 1238, verified 1124, backfill 114, range_600_885 641 — peer T308 satırları 1236–1240 diskten dahil).
- `kontrol.ps1 -Yeni 1234,1235` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1238/1238); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (T308 peer'in, T309 benim — ilk-yazan-korur); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T309 = max tur); §12 ✅; §13 ✅. Toplam **25 SORUN — 24'ü ön-borç** (23× §6 VA-RAPOR + K12d-1162) **+ 1 yapısal**: §4 K0 INDEX 36.1KB > 36KB (T306-onarımı tutmadı; tek-taraflı düzeltme yok — koordinasyon borcu).
- `pmid` hedefli Europe PMC doğrulaması (P1 künyesi; §3) — 30707668 + Ogden-2020 + Sun-2022 kayıt-uyumlu.
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-sıralaması) + P1 Fig-hücreleri + K5 kayıtları; yokluk-hükümleri `olası/veri yok` tavanında.
- **Sıralama notu:** T308-çarpışması çözüldü — peer dosyası daha eski (09:41 vs 10:00) → peer T308'de kaldı, benim tur+kayıtlar+betik-ref'leri T309'a taşındı (içerik değişmedi).
