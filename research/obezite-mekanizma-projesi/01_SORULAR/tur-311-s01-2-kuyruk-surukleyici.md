# TUR 311: S01.2 — KUYRUK-SÜRÜKLEYİCİSİ (YETİŞKİN-KADIN; ÇOCUK DURUR)

`#S01-2` `#kuyruk` `#surukleyici` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.2'nin açık kalan yarısı: kuyruğu KİM sürüklüyor? NHANES ırk×cinsiyet şiddetli-% eğimleri. (T310 numarası peer VA-162 turuna ait olduğundan T311'e taşındı; kayıtlar + betik-ref'leri taşındı, içerik değişmedi.)
**Kullanılan tanımlar (okuma/hesap ÖNCESİ):** kuyruk-sürücüsü (en-dik ırk×cinsiyet-hücreleri); homojen-kuyruk (aralık <2 SE bandı).
**Kapsam kilidi:** Yeni VA açılmadı. Peer dosya/satırlarına dokunulmadı.
**İlgili iddialar:** T305/Ç-1225-1226 (desen-kanıtı) · yeni 1241–1242.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1241 (sürükleyici, D4/E3) · 1242 (T311 kapanış-sentezi, D9) |
| Şerh düşülen | yok (eski satır değişmedi) |
| Kapanan borç | S01.2 sürükleyici-tanımı (mekanizma açık kalır) |
| Öz-düzeltme | 1 (betik URL-desen hazırdı; T310→T311 yeniden-numaralandırma) |
| K13 | Ö1 tuttu, Ö2 kısmi, Ö3 tuttu, Ö4 tuttu |
| Zayıflatan iddiam | yok (T305 satırlarına dokunulmadı) |
| Yanlış öngörüm | Ö2'nin erkek-yarısı (E-Meksika orta-sıra; kadın-önderliği genel) |
| Bulduğum aleyhte | Ogden-çocuk-homojenliği + tüm-erişkin-anlamlılık + kompozisyon-uyarıları |

---

## 1. K13 ÖN-KAYIT (OKUMA/HESAP ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Kuyruk-büyümesi belirli ırk×cinsiyet-hücrelerinde yoğunlaşır · %65 · doğrulama: hücre-eğim-sıralaması
### Ö2 — Meksika-kökenli hücreler en-dik · %60 · doğrulama: K/E-Meksika eğimleri
### Ö3 — K5: aleyhte BULUNACAK (homojen-seri veya kompozisyon-artefaktı) · %50 · doğrulama: ayrı K5 geçişi
### Ö4 — S01.2 sürükleyici-küme tanımlanır veya yaygın-kalır · %55 · doğrulama: tur sonu S01.2 notu
### En çok yanlış çıkmasını beklediğim: Ö2 (T307/T309'daki Meksika-önderliği kuyrukta tekrarlanmayabilir).
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Tüm hücre-eğimleri homojense (aralık <2 SE bandı) → kuyruk-sürücüsü YOK, S01.2 mekanizması yaygın-kalır.

## 2. K13 SONUCU (hesap + swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | Aralık 0.37 >> 2SE; K-Meksika +0.48 en-dik, K-Siyah +0.30, K-Beyaz +0.29; erkekler düz-daha-düz |
| Ö2 | ⚠️ **KISMİ (kadın-yarısı)** | K-Meksika #1 ama E-Meksika orta-sıra (+0.24, #6); sürükleyici = yetişkin-KADIN (ırk-ötesi kadın-önderliği) |
| Ö3 | ✅ **TUTTU** | Ogden-çocuk-hücreleri homojen-durgun + tüm-erişkin-anlamlılık + Hispanik-kırılması/Asya-eklemi/yanıt-çöküşü + 2021-23 birleştirme-uyarısı |
| Ö4 | ✅ **TUTTU** | S01.2 sürükleyici-tanımlandı (yetişkin-kadın; çocuk-kuyruk ayrı-fenomen); mekanizma AÇIK |
| En çok yanlış beklenen | Ö2 | Erkek-yarısı tutmadı — kadın-önderliği genel desen çıktı |
| Kendi hatam | Betik-ön-hata ×1 (parantez-dengesizliği) — kapanış-öncesi yakalandı |

## 3. ERİŞİM + ARAMA KAYDI (2026-11-04 damgalı)

| # | Kaynak | Dönen | Dahil |
|---|---|---|---|
| HESAP | NHANES 11 döngü (manifest-desen, SHA-doğrulamalı) | 10-12 hücre/döngü | eğim-sıralama CSV'leri |
| L1 | ırk-kuyruk taraması | 6 hit | Skinner-2018 Fig/Tab + Wang-2011 Fig-borcu |
| K5 | homojen-kuyruk avı | S-kümeleri + Ogden-Fig + kompozisyon | sınır-çerçevesi (çocuk/erişkin ayrımı) |

Kayıtlar: `02_LITERATUR/kayitlar/2026-s01-02-T311-*` (2 dosya; T310 etiketinden taşındı) + `07_ANALIZ/betik/s01_2_kuyruk_surukleyici.py` + 2 CSV. Örnekleme-doğrulama: L1 Skinner-yönü + K5 Ogden-yönü kayıtlarla uyumlu; hesap-hücreleri CSV'den okunur.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1241** (sürükleyici, D4/E3, olası) · **1242** (T311 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `INDEX.md` DURUM (T311 satırı) · `AI-START-HERE.md` (Son tur + Aktif iddia) · `soru-haritasi.md` S01.2 (sürücü-cümlesi).
- **Şerh:** yok (T305 satırlarına dokunulmadı).
- **Sentez:** `uret.py` + `sentez_uret.py` üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR + KURAL-KAYDI (yeni VA YOK)

| Borç | İçerik |
|---|---|
| İkincil analiz | GLP-1-baskı-miktarı + 70+-SES-tabakası (T305 borusuyla birleşebilir) |
| Yeniden-numaralandırma | T310→T311 (peer dosyası 109 sn daha eski: 10:06:02 vs 10:07:51; ilk-yazan-korur) |
| Sapma notu | S01.2 satırına sürücü-cümlesi §2b 3-hücre kuralıyla eklendi |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → final koşumda **10 passed, 141 subtests passed** (sayaçlar: rows 1240, verified 1126, backfill 114, range_600_885 643 — peer T308 satırları 1236–1240 diskten dahil).
- `kontrol.ps1 -Yeni 1241,1242` (-Sessiz) → beklenen iddialar yerinde; §1b uzlaşma ✅ (1240/1240); 9-boru ✅; §2 kırık-yok; §3 yeni-çakışma YOK (T308 peer'in, T310 peer'in, T311 benim — ilk-yazan-korur); §10 K12d: yeni satır yok (D4/E3 + D9); §11 ✅ (Son tur T311 = max tur); §12 ✅; §13 ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162).
- `pmid` hedefli Europe PMC doğrulaması (L1/K5 yönleri; kayıt-uyumlu).
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → final koşumda **4/4 passed** (map-regen proje-dizininden).
- K14: sayılar bağımsız-hesap CSV'sinden (hücre-eğim-sıralaması) + L1/K5 Fig-yönleri; yokluk-hükümleri `olası/veri yok` tavanında.
- **Sıralama notu:** T310-çarpışması çözüldü — peer dosyası daha eski (10:06:02 vs 10:07:51) → peer T310'da kaldı, benim tur+kayıtlar+betik-ref'leri T311'e taşındı (içerik değişmedi).
