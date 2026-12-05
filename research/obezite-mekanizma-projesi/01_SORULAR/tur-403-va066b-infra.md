# TUR 403: VA-66b — ORTAM-SICAKLIĞI İNFRA-TARAMA TURU (KAYNAK-775 + BAT-DEVRESİ + K5-NULL + 4-TAVAN; T361-363-BAĞLAMI)

`#VA-66b` `#ortam-sıcaklığı` `#infra` `#BAT` `#AC`

**Tarih:** 2026-11-06
**Hedef:** VA-66b-infra (AC/ortam-sıcaklığı/termonötralite/EE kaynak taraması; T361-363-infra-açık bağlamı): kaynak-tarama + BAT-devresi + K5-null + 4-tavan. Birinci-infra-tarama-turu (infra-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi ekolojik/devre-tanımı + recompute-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. İnfra-kuralı: insan-AC-kaydı + EE-eşleşmesi → AÇILIR; devre + null-kutup → SÜRER (infra-borçlu); yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T361-363-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Recompute-kuralı:** RECS/BRFSS-hesabı bu-turda-YAPILMADI (erişim-bacağı-bloke; recompute-koşulu-yok). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1596+ (disk-doğrulamalı: 1595 tekil, max 1595).
**Sıra-güvenliği:** max-id + VA-066b-yeni-dosya-yokluğu (va066b-infra-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 35.9 KB sınırda; T403-satırı K0-T404-birleştirme-kuralıyla (T392-T402 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Ekolojik/devre-tanımı-1
- **Operasyonel tanım:** AC-prevalansı/ortam-sıcaklığı × obezite-ekolojisi (hitCount-775-tarama; ekolojik-korelasyon-kanıt-değil) + soğuk-aklimasyon-BAT-devresi (insan-Fig; büyüklük-taşınamaz).
- **Ölçüm:** K1/K2-Fig + Tayvan-ters-yön + S2/S3-null; ekolojik→birey-taşınamaz.

### Recompute-kuralı-1
- **Operasyonel tanım:** VA-66b-RECS/BRFSS-hesabı erişim-blokeli (T294/T362); bu-turda-hesap-YOK; recompute-koşulu-açık.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — İnsan-AC-kaydı + EE-eşleşmesi BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: kohort-taraması
### Ö2 — Kaynak-taraması kısmi-bulunur (2-kayıt) · güven: orta (%55) · doğrulama ölçütü: hitCount-775-taraması
### Ö3 — BAT-devre-özeti çıkar (3-kaynak) · güven: orta (%60) · doğrulama ölçütü: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: Tayvan-ters-yön + S2/S3-null + ısınma-obez-uc-null · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 4-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — web-kolu-429-borcu (sayı-çekilemez).
### Taban-oran tahmini: infra-sınıf (ikinci); Ö4-kalibrasyonu %60 (T402'de infra-sürdü).
### FALSİFİKATÖR (çift-yönlü): İnsan-AC + EE-eşleşme → AÇILIR; devre + null → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Henkel-REE + Song-korelasyon + BAT-devre) + K5b null (Tayvan-ters + S2/S3-null + Class2-ns) + K5c 4-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-66b; çapraz-chunk iddia-no takibi (1596+; T361-363-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va066b-infra-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (ekolojik-seri) + Z2/Z4 (BAT-devre + doz) + Z5 (AC-doğal-deney + soğuk-aklimasyon) ayrı ayaklarda; ekolojik-korelasyon nedensel-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) hitCount-tarama=tam-tarama (kapsam-tavanı); (b) laboratuvar-soğuğu=iç-ortam (süre-şiddet-tavanı); (c) BAT-varlığı=kilo-etkisi (büyüklük-tavanı); (d) preprint-tasarım=kanıt (preprint-tavanı). Ucuz alternatif: Henkel-Tab2 + Song-Tab8 + van-der-Lans-Fig önce okunur.
- **Revizyon:** K5c'ye iç-ortam/AC-ölçüm-körlüğü eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | AC/ortam/termonötral × obezite/EE (hitCount-775; ilk-20) | kaynak (2-kayıt) |
| L2 | Henkel-2025 + Song-2025 + Tayvan-WBGT tam-metin | ekolojik-Fig |
| L3 | van-der-Lans + Yoneshiro + Ouellet BAT-devresi | devre (3-kaynak) |
| K5a | En-güçlü-pro (REE + korelasyon + BAT) | aleyhte-çekirdek |
| K5b | Null (ters-yön + S2/S3-null + Class2-ns) | ayrım/tavan |
| K5c | 4-tavan (insan-YOK + popülasyon + sinyal + tasarım) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va066b-infra-*.md` (4 dosya). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: kaynak-2 (Henkel-REE + Song-korelasyon; web-2×429-borcu; 1570-vahşi-kol-kapsam-dışı); kayıt: va066b-infra-kaynak.md → 1596.
- L2: ekolojik-Fig (Henkel-+96/+73 + Song-r0.89/S2-S3-null + Tayvan-ters); kayıt: va066b-infra-kaynak.md → 1596-bağlamı.
- L3: BAT-devre-3 (van-der-Lans-NST + Yoneshiro-yağ + Ouellet-substrat; 47-VERİ; E2-büyüklük-tavanlı); kayıt: va066b-infra-devre.md → 1597.
- K5b: null-üçlü (Tayvan-ters + S2/S3-null + Class2-r0.41-ns); kayıt: va066b-infra-k5-null.md → 1598.
- K5c: 4-tavan → aleyhte-sütunlarda (kayıt: va066b-infra-k5c-tavan.md → 1598-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro ekolojik-korelasyon + BAT-devre-kutbu AMA ekolojik→birey-taşınamaz + büyüklük-taşınamaz (E2).
- En-güçlü-null yön-kırılması (ters-yön + gradyan-kırılması + obez-uc-null).
- Falsifikatör: ATEŞLENMEDİ (infra-kol). Killer-yok (insan-AC + EE-eşleşmesi-YOK). → **VA-66b İNFRA-AÇIK-SÜRER (devre-VAR + ekolojik-karışık; KAPANMADI)** (1599). Revival: RECS/BRFSS-recompute + insan-AC-EE-kohortu.

## 6. K13 SONCU

| Ö1 (insan-AC-EE-yok) | ✅ **TUTTU** | eşleşme-YOK |
| Ö2 (kaynak-kısmi) | ✅ **TUTTU** | 2-kayıt-Fig-düzeyinde |
| Ö3 (devre-özeti) | ✅ **TUTTU** | 3-kaynak-47-VERİ |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | ters + null-üçlü |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 4-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-web-borcu | Korku-gerçekleşti — 2×429 |
| Kendi hatam | Yok-yönde | Ekolojik-taraması-temiz; recompute-borcu-korundu |

## 7. YENİ İDDİALAR (1596+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1596 | Kaynak-2 (Henkel-REE-+96/+73; Song-r0.89/S2-S3-null; hitCount-775) | D2/E2 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1597 | BAT-devre-3 (NST + yağ-kütlesi + substrat-tavanı; 47-VERİ) | D2/E2 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1598 | K5-null-üçlü + 4-tavan (ters + S2/S3-null + Class2-ns) | D4/E3 | korele (null/tavan) | kanıtlı |
| 1599 | T403 ara-hüküm: VA-66b İNFRA-AÇIK-SÜRER (devre + karışık) | D9 | korele (infra) | belirsiz (tavanlı) |

Stale-check: VA-66b'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); T361-363 yeniden-okunmadı; kesit-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-403-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va066b-infra-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1596+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T361-363 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** web-429-borcu; ekolojik-tavan; E2-büyüklük; preprint-tasarım; recompute-bloke.
