# TUR 444: VA-159 — H3-OBEZİTE-RKÇ-AVI TURU (SERİ-0 + PİTOLİSANT-ADC + K5-NULL; AÇIK-KALDI)

`#VA-159` `#H3` `#pitolisant` `#RKCT` `#advers-olay`

**Tarih:** 2026-11-06
**Hedef:** VA-159 (H3 antagonisti obezite RKÇ'si: registry + Harmony-III + pediatrik-RKCT + meta-tarama; registry-verified veri-aciklari.md VA-159; H01/UPF-ayarı; time-series-dışı RCT-avı kolu): kesintisiz-seri-avı + pitolisant-kilo-ADC + K5-null. Birinci VA-159 turu (RCT-avı kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + RKÇ-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. RCT-avı-kuralı: kilo-birincil-H3-RKÇ → GÜÇLENİR; RKCT-YOK-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1757+ (disk-doğrulamalı: 1756 tekil, max 1756; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-159-yeni-dosya-yokluğu (va159-*) yazım-ÖNCESİ diskten doğrulandı (T340–T443 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T444-satırı K0-T445-birleştirme-kuralıyla (T392-T443 satırı genişletilir).

---

## 0. TUR-KAPSAMLI RKCT TANIMI (okuma öncesi)

### RKÇ-kriteri-1
- **Operasyonel tanım:** H3-ligandı × obez-kilo-birincil-sonlanımlı-randomize-deneme (registry + Fig/Tab; TEAE-sayımı-kohort-ayrı).
- **Ölçüm:** hitCount-20/3-taraması + registry-NCT-sayımı (0-dedicated = yokluk-hükmü).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — H3-obezite-RKCT BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-20/3 + registry-taraması
### Ö2 — Pitolisant-kilo-ADC çıkar (Harmony-III + pediatrik-RKCT) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%75) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: endikasyon-ayrışması + erken-terminasyon-borcu · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kilo-birincil-çıkar (ADC-düzeyli-çıktı).
### Taban-oran tahmini: RCT-avı-sınıfı (birinci); Ö4-kalibrasyonu %60 (T443'te açık-kaldı).
### FALSİFİKATÖR (çift-yönlü): Kilo-birincil-H3-RKÇ → GÜÇLENİR; RKCT-YOK-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Harmony-III-AE + pediatrik-AE-null) + K5b null (meta-10-RKCT-0 + PWS-RECRUITING) + K5c 2-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 RKCT-kriteri; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-159; çapraz-chunk iddia-no takibi (1757+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 3 kayıt-dosya (va159-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (RKCT-serisi) + Z2/Z4 (AE + doz) + Z5 (endikasyon-doğal-ayırma + PAF) ayrı ayaklarda; advers-olay-sayısı etkinlik-sanılmayacak.
- **Yanlış varsayımlar:** (a) AE-varlığı=etkinlik (sonlanım-tavanı); (b) nörolojik-endikasyon=obezite-endikasyonu (endikasyon-tavanı); (c) derleme=birincil-kanıt (K12-tavanı); (d) PWS-devam=tamam (kayıt-tavanı). Ucuz alternatif: Harmony-Tab1 + NCT-AE-tablosu + meta-sayaç önce okunur.
- **Revizyon:** K5c'ye site-terminasyon-ayrımı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (registry + Fig; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | H3 × obezite-RKCT (hitCount-20/3 + registry-NCT) | RCT-avı (0) |
| L2 | Harmony-III + pediatrik-NCT02611687 + TEAE-tablosu | kilo-ADC (Fig) |
| L3 | Meta-10 + PWS-Faz3 + Díaz-derlemesi | K5-null |
| K5a | En-güçlü-pro (AE-sayımı) | aleyhte-çekirdek |
| K5b | Null (RKCT-0 + ters-yön) | ayrım/tavan |
| K5c | 2-tavan (endikasyon + erken-terminus) | konfounder/tavan |

Fig/registry-düzeyinde okuma → `02_LITERATUR/kayitlar/va159-*.md` (3 dosya; 1 D4/E4-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: RKCT-0 (hitCount-20/3; dedicated-kilo-birincil-RCT-YOK; kayıt-0/4-dedicated); kayıt TASLAK → 1757-bağlamı.
- L2: kilo-ADC (Harmony-III-8/102 + pediatrik-0/73; ortalama-kg-YOK); kayıt: va159-pitolisant-kilo.md → 1758.
- L3: K5-null (meta-10-RKCT-0 + PWS-RECRUITING + tek-site-terminasyon); kayıt: va159-k5-null.md → 1759.
- K5c: 2-tavan → aleyhte-sütunlarda (kayıt: va159-k5c-tavan.md YOK — K5-dosyasında; ek-dosya açılmadı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro advers-olay-kutbu (8/102-TEAE + etiket-%0.9) AMA ortalama-kg-YOK + komorbid-narkolepsi.
- En-güçlü-null RKCT-boşluğu (10/10-dedicated-YOK + PWS-devam + Ali/Barak-Fig-borcu).
- Falsifikatör: ATEŞLENMEDİ (RCT-avı-kol). Killer-yok (dedicated-RKCT-YOK). → **VA-159 AÇIK (RKCT-YOK + AE-sinyali; KAPANMADI)** (1760). Revival: H3-obezite-RKCT.

## 6. K13 SONCU

| Ö1 (RKCT-0) | ✅ **TUTTU** | hitCount + registry-0 |
| Ö2 (ADC-çıktı) | ✅ **TUTTU-kısmi** | AE-düzeyli |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | RCT-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 2-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — ADC-düzeyli-çıktı |
| Kendi hatam | Ö2-iyimserdim | AE-sayısını-sonlanım-sandım; kayıt-ayrımı-korundu |

## 7. YENİ İDDİALAR (1757+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1757 | Seri-0 + RKCT-YOK (hitCount-20/3; kayıt-0/4-dedicated) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1758 | Pitolisant-AE (Harmony-III-8/102 + pediatrik-0/73; ort-kg-YOK) | D3z/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1759 | K5-null (meta-10-RKCT-0 + PWS-RECRUITING + site-terminus) | D9/E4 | korele (null) | kanıtlı (yokluk-dahil) |
| 1760 | T444 ara-hüküm: VA-159 AÇIK (RKCT-YOK + AE-sinyal) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-159'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1757+, ÖNCE-YAZILDI) · `01_SORULAR/tur-444-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va159-*.md` (3 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** AE/sonlanım-ayrımı-tavanı; endikasyon-tavanı; Fig-borcu-tavanı (Ali/Barak); kayıt-devam-tavanı.
