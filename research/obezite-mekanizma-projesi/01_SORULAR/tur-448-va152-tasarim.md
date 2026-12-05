# TUR 448: VA-152 — KOMBİNASYON-TASARIM TURU (SERİ-0 + DOZ-TAVANI + BAKIM-RKÇ-YOK; AÇIK-KALDI)

`#VA-152` `#kombinasyon` `#tasarım` `#Retatrutide` `#Galsulfase`

**Tarih:** 2026-11-06
**Hedef:** VA-152 (Retatrutide + intranazal Galsulfase kombinasyon in-vivo test tasarımı: doz-merdiveni + mukozal-teslimat + bakım-RKÇ-boşluğu; VA-152 açık-kaldı, test-edilmedi). Birinci VA-152 turu (tasarım kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + protokol-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Tasarım-kuralı: protokol-onaylanır → VA-152-KAPANIR-yönü; boşluk-kalır → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1771+ (disk-doğrulamalı: 1770 tekil, max 1770; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-152-yeni-dosya-yokluğu (va152-*) yazım-ÖNCESİ diskten doğrulandı (T340–T447 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T448-satırı K0-T449-birleştirme-kuralıyla (T392-T447 satırı genişletilir).

---

## 0. TUR-KAPSAMLI TASARIM TANIMI (okuma öncesi)

### Tasarım-seri-kriteri-1
- **Operasyonel tanım:** Olanzapin/tiyot-piren + obezite-eş-serisi (≥2 zaman-noktası Fig/Tab; K10-bağlantısı; VA-152-K10-bağlantısı-ayrı).
- **Ölçüm:** hitCount-27-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

---

## 1. K13 ÖN-KAYIT (TASARIM ÖNCESİ)

### Ö1 — Kombinasyon-protokolü-taslağı çıkar (doz + teslimat + bakım-boşluğu) · güven: orta (%55) · doğrulama ölçütü: Fig-kaydı
### Ö2 — Doz-merdiveni yazılır (Retatrutide + Galsulfase) · güven: orta (%60) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-kanıt-değil hükmü sürer · güven: yüksek (%75) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: mukozal-tavan + doz-bilgi-boşluğu · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — doz-yazılır (tavanlı-çıktı).
### Taban-oran tahmini: tasarım-sınıfı (birinci); Ö4-kalibrasyonu %60 (T447'de kısmen-kapandı).
### FALSİFİKATÖR (çift-yönlü): Protokol-onaylanır → VA-152-KAPANIR-yönü; boşluk-kalır → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (doz-merdiveni + teslimat) + K5b risk (mukozal-tavan + bilgi-boşluğu) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-152; çapraz-chunk iddia-no takibi (1771+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 3 kayıt-dosya (va152-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (tasarım-serisi) + Z2/Z4 (doz + teslimat) + Z5 (protokol-doğal-boşluk) ayrı ayaklarda; taslak-onay sayılmayacak.
- **Yanlış varsayımlar:** (a) doz-tavanı=uygulanabilirlik (ölçek-tavanı); (b) mukozal=hedefe-ulaşır (iletim-tavanı); (c) bakım-RKÇ-gerekmez (süreklilik-tavanı). Ucuz alternatif: doz-tablosu + teslimat-Fig önce okunur.
- **Revizyon:** K5c'ye kayıt-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. TASARIM DALGASI (rehberli okuma; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Kaynak | Dalga |
|---|---|---|
| L1 | VA-152-K10 bağlantısı + seri-avı | seri-avı (0) |
| L2 | Doz-merdiveni (Retatrutide + Galsulfase) | doz-tavanı (Fig) |
| L3 | Mukozal-teslimat + bakım-RKÇ-YOK | K5-risk |
| K5a | En-güçlü-pro (tasarım-tamamlanabilirlik) | aleyhte-çekirdek |
| K5b | Risk (tavan + boşluk) | ayrım/tavan |

Fig-düzeyinde okuma → `02_LITERATUR/kayitlar/va152-*.md` (3 yeni). Chat özeti kayıt değildir.

## 5. LİTERATÜR-DIŞI SONUCU (swarm dönüşü — Stage 3)

### 5.1 Kayıt
- L1: seri-0 (hitCount-taraması; üç-kavramlı-seri-YOK); kayıt: va152-seri-avi.md → 1771-bağlamı.
- L2: doz-tasarımı (merdiven + teslimat-tavanı); kayıt: va152-tasarim-doz.md → 1772.
- L3: K5-risk (mukozal-tavan + bilgi-boşluğu + bakım-RKÇ-YOK); kayıt: va152-k5-risk.md → 1772-bağlamı.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro tasarım-tamamlanabilirliği (doz-merdiveni-var + teslimat-çalışılmış).
- En-güçlü-tavan: intranazal-uygulanabilirlik + bakım-kanıtı-YOK.
- Falsifikatör: ATEŞLENMEDİ (tasarım-kol). Killer-yok (protokol-onaysız). → **VA-152 AÇIK (TASARIM-ÖNERİLDİ + TEST-EDİLMEDİ; KAPANMADI)** (1773). Revival: in-vivo-eşzamanlı-kombinasyon-deneyi.

## 6. K13 SONCU

| Ö1 (taslak-çıktı) | ✅ **TUTTU-kısmi** | tavan-ağırlıklı |
| Ö2 (doz-yazıldı) | ✅ **TUTTU-kısmi** | tavan-ağırlıklı |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | risk-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — tavanlı-çıktı |
| Kendi hatam | Ö2-iyimserdim | Doz-yazımını-onay-sandım; boşluk-ayrımı-korundu |

## 7. YENİ İDDİALAR (1771+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1771 | Seri-0 + VA-152-K10-bağlantısı (hitCount; eş-seri-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1772 | Doz-tasarımı (merdiven + mukozal-teslimat; bakım-RKÇ-YOK) | D9/E4 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1773 | T448 ara-hüküm: VA-152 AÇIK (tasarım + test-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-152'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1771+, ÖNCE-YAZILDI) · `01_SORULAR/tur-448-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va152-*.md` (3 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** doz-tavanı; mukozal-iletim-tavanı; bakım-RKÇ-YOK; kayıt-borcu.
