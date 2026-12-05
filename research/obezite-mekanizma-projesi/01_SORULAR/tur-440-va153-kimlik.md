# TUR 440: VA-153 — PMID-KİMLİK TURU (FLANNERY-0 + BLUTEAU/KASHIWAGI-0 + ECHTAY-ADAY + K5-TAVAN; KİMLİK-DENETİMİ)

`#VA-153` `#PMID` `#kimlik` `#K12g` `#atıf-zinciri`

**Tarih:** 2026-11-06
**Hedef:** VA-153 (iddia-889 üçlüsü: Flannery-1999/Bluteau-2001/Kashiwagi-2004 + iddia-627'nin 12594514-yerine-kaynağı): yazar-eksenli kimlik-avı + K5-atıf-tavanı + 889-DÜŞÜRME-onayı + 627-askıda-kararı. Birinci VA-153 turu (kimlik-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi kimlik-kriteri + düşürme-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kimlik-kuralı: yazar+konu+yıl-ayrı-ayrı-denendi → kimlik-varsa-YAZ, yoksa-DÜŞÜRME-öner; tahmini-başlık-HÜKÜM-DEĞİL (K12g). H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** kimlik-kayıtları TASLAK (iddia-üretmez; VERİ yalnızca arama-kaydı). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1744+ (disk-doğrulamalı: 1743 tekil, max 1743; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-153-yeni-dosya-yokluğu (va153-*) yazım-ÖNCESİ diskten doğrulandı (T340–T439 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T440-satırı K0-T441-birleştirme-kuralıyla (T392-T439 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Kimlik-kriteri-1
- **Operasyonel tanım:** Yazar+konu+yıl-ayrı-ayrı-denenmiş Europe PMC eşleşmesi (hitCount + PMID + inPMC); tahmini-başlık-tek-sorgu HÜKÜM-DEĞİL.
- **Ölçüm:** her-eksen-hitCount + en-yakın-komşu-başharf-kontrolü.

### Düşürme-kuralı-1 (K12g)
- **Operasyonel tanım:** Kimlik-YOK → `D1/E2 → D3/E3` + `kanıtlı` statüsü askıya; KİMLİK-ŞERHİ satır-içinde zaten-varsa (889: TAVAN-D3/E3-askıda) DÜŞÜRME-onaylanır; aday-varsa (627: Echtay-12912909) tam-metin-borçla ASKIDA-kalır.
- **Ölçüm:** satır-şerhi + tur-hükmü-çift-kayıt.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Üç-ayak-ta-null-çıkar (Flannery/Bluteau/Kashiwagi) · güven: yüksek (%75) · doğrulama ölçütü: yazar-ekseni-taraması
### Ö2 — 627-strike-doğrulanır (12594514-maya) · güven: yüksek (%80) · doğrulama ölçütü: EXT_ID-doğrulama
### Ö3 — Echtay-adayı-bulur-ama-tam-metin-açılmaz · güven: orta (%55) · doğrulama ölçütü: tur-K5
### Ö4 — Aleyhte BULUNACAK: atıf-zinciri-tavanı + tahmini-başlık-tavanı · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçiş
### Ö5 — K12g-düşürme-yolu karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — strike-doğrulanmaz (doğrulandı).
### Taban-oran tahmini: kimlik-sınıfı (birinci); Ö4-kalibrasyonu %60 (T439'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kimlik-bulunur → statü-korunur; null-sürer → DÜŞÜRME; aday-borçlu → ASKIDA.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Echtay-adayı) + K5b null (üç-ayak-null) + K5c 2-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-153; çapraz-chunk iddia-no takibi (1744+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va153-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (kimlik-serisi) + Z2/Z4 (yazar-ekseni + Fig-borcu) + Z5 (atıf-doğal-kayıt + K12g) ayrı ayaklarda; tahmini-başlık hüküm sayılmayacak.
- **Yanlış varsayımlar:** (a) tek-türetme=yokluk (eksen-tavanı — 4-eksen-aşıldı); (b) struck=çözümlü (aday-borcu); (c) dergi/yıl-karışması=aynı-makale (tur-kayması — düzeltildi: Nature-2002=11780125 vs EMBOJ-2003=12912909); (d) K12d-şerhi=düşürme-tamam (askı-devam).
- **Revizyon:** K5c'ye tur-kayması-düzeltmesi eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | AUTH:Flannery-CR + histamin/reseptör (0-hit + 6-kıkırdak + 8-reseptör) | kimlik-avı (0) |
| L2 | Bluteau-1999-2003 (12-kayıt) + Kashiwagi-2002-2006 (50-kayıt) | kimlik-avı (0) |
| L3 | EXT_ID-12594514 (maya-strike) + Echtay-adayı + tur-kayması | 627-karşıtı (1-aday) |
| K5a | En-güçlü-pro (Echtay-adayı) | aleyhte-çekirdek |
| K5b | Null (üç-ayak-null + zincir-kırığı) | ayrım/tavan |
| K5c | 2-tavan (zincir + tahmini-başlık) | konfounder/tavan |

Kimlik-düzeyinde okuma → `02_LITERATUR/kayitlar/va153-*.md` (4 dosya; 4 TASLAK-av). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: Flannery-null (AUTH-0 + 6-kıkırdak + 8-reseptör-dışı; komşular-farklı-kişi); kayıt TASLAK → 1744.
- L2: Bluteau/Kashiwagi-null (12 + 50 tarama; en-yakın-A-imirli); kayıt TASLAK → 1745.
- L3: 627-strike-doğrulandı (12594514-maya) + Echtay-adayı-12912909 (Fig-borçlu) + tur-kayması-düzeltildi; kayıt TASLAK → 1746.
- K5c: 2-tavan (zincir-kırığı + tahmini-başlık); kayıt TASLAK → 1746-bağlamı.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-null üç-ayak-null (Flannery + Bluteau + Kashiwagi-M) + kayıtların-obezite-dışı-kesişimi.
- En-güçlü-aday Echtay-EMBOJ (4-HNE) AMA Fig-borçlu + tam-metin-şartlı.
- Falsifikatör: KISMEN-ATEŞLENDİ (889-kolu: DÜŞÜRME-onay; 627-kolu: ASKIDA). Killer-yok (Echtay-tam-metni-YOK). → **VA-153 KISMEN-AÇIK (889-DÜŞÜK-onaylı + 627-ASKIDA; KAPANMADI)** (1747). Revival: Echtay-tam-metni (eşik + POMC/K-ATP + Hsp70.1 Fig).

## 6. K13 SONCU

| Ö1 (üç-ayak-null) | ✅ **TUTTU** | yazar-ekseni-taraması |
| Ö2 (strike-doğrulandı) | ✅ **TUTTU** | EXT_ID-tekil |
| Ö3 (aday-borçlu) | ✅ **TUTTU-kısmi** | Fig-açılmadı |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | zincir-tavanı |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 2-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşmedi — strike-doğrulandı |
| Kendi hatam | Yok-yönde | Kimlik-taraması-temiz; K12g-yolu-korundu |

## 7. YENİ İDDİALAR (1744+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1744 | Flannery-null (AUTH-0 + 6-kıkırdak + 8-reseptör-dışı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1745 | Bluteau/Kashiwagi-null (12 + 50 tarama; A-imirli-dışı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1746 | 627-strike + Echtay-aday (12594514-maya; 12912909-TASLAK) | D9/E4 | korele (kısmi) | belirsiz (tavanlı) |
| 1747 | T440 ara-hüküm: VA-153 KISMEN-AÇIK (889-DÜŞÜK + 627-ASKIDA) | D9 | korele (kısmi) | belirsiz (tavanlı) |

Stale-check: VA-153'e betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1744+, ÖNCE-YAZILDI) · `01_SORULAR/tur-440-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va153-*.md` (4 yeni, hepsi TASLAK-av) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** tahmini-başlık-tavanı; EXT_ID-0/5-Fig-borcu; dergi/yıl-kayması; K12g-karar-borcu (Echtay-tam-metni).
