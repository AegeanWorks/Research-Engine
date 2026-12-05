# TUR 362: VA-66b — EİA-HC6.1-BLOKE + RECOMPUTE-YOK + VA-AÇIK (ERİŞİM-NEGATİF-İKİNCİ-GEÇİŞ)

`#VA-66b` `#erisim-negatif` `#EIA` `#kayit-disi`

**Tarih:** 2026-11-04
**Hedef:** VA-66b — EIA-HC6.1-erişim-durumu + recompute-koşulu + VA-açıklık-durumu (T294/1191-ikinci-geçiş; disk-gözlemi; literatür-YOK; swarm-YOK). Nedensel-iddia YOK; ledger'a yalnızca erişim-durum-satırı yazılır (D9/E4).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. EIA-dışı-erişim-denemesi YASAK (erişim-negatif-kuralı). Recompute-koşulu-sadece (kod-koşul-doğrulaması, çalıştırma-YOK). H-kartı/envanter değişmez (Z-yok). Omurga T294/1191 yeniden okunmaz. Peer dosya/kayıtlarına dokunulmayacak. 00_ARSIV'e dokunulmaz.
**İlgili iddialar:** erişim-durum-satırı · yeni 1425+ (disk-doğrulamalı: 1422 satır, max 1424, tekil).
**Sıra-güvenliği:** max-id yazım-ÖNCESİ diskten doğrulandı (T340–T361 dersi).
**K0-güvenliği:** INDEX 35.8 KB (tavan-altı); T362-satırı eklenecek, tavan-aşılırsa T341-T344-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Erişim-bloke
- **Operasyonel tanım:** EIA-HC6.1-kaynağına-erişimin-engelli-olduğunun-disk/belge-gözlemiyle-doğrulanması (hata-mesajı/kayıt-satırı).
- **Ölçüm:** erişim-durumu + gözlenen-kanıt; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Erişim-denemesi-tekrarı YASAK (kural-ihlali); gözlem-yeterli.

### Recompute-koşulu
- **Operasyonel tanım:** Yeniden-hesabın-koşulduğu-girdinin (erişim + betik + çıktı-yolu) diskte-tam-olduğunun-doğrulanması; eksikse recompute-YOK-hükmü.
- **Hüküm kuralı:** Koşul-tamamlanmadan-hesap-çalıştırılmaz (tavan-kuralı).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — literatür-yok)

### Ö1 — EIA-erişim-bloke-sürer · güven: yüksek (%70) · doğrulama ölçütü: dosya-gözlemi
### Ö2 — Recompute-koşulu-sağlanamaz · güven: orta-yüksek (%65) · doğrulama ölçütü: dosya-gözlemi
### Ö3 — VA-açık-kalır · güven: orta-yüksek (%70) · doğrulama ölçütü: dosya-gözlemi
### Ö4 — Aleyhte BULUNACAK: erişim-açılırsa-hesap-koşulu · güven: düşük-orta (%40) · doğrulama ölçütü: ayrı-geçişte ≥1 dosya-gözlemi
### Ö5 — Arşiv-yeri karakterize edilir · güven: orta (%60) · doğrulama ölçütü: dosya-gözlemi
### En çok yanlış çıkmasını beklediğim: — (erişim-turu; yanılma-yönü-yok).
### Taban-oran tahmini: Erişim-kapanış sınıfı (ikinci-geçiş); Ö4-kalibrasyonu %40.
### FALSİFİKATÖR: EIA-açılır + recompute-koşar → VA-kapanır; aksi-halde açık-kalır (AJAR-değil-açık).

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5b erişim-emsali (T329/VA-160-bağlam, yeniden-okuma-yok).
- **Operasyonel tanım var mı:** evet — §0 iki tanım (erişim-bloke, recompute-koşulu); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-66b; çapraz-chunk iddia-no takibi (T294/1191; aynı-borçta-ikinci-sayı-yok — 1424-bağlam-dışı).
- **Paralel batch'ler bağımsız mı:** evet — 2 kayıt-dosya-gözlemi (va66b-*.md; ayrı yollar, paylaşılan dosya yok); literatür-swarm-YOK-erişim-gerekçesiyle.
- **Trigger-vs-background:** YOK (nedensel-iddia-yok; Z-yok; H-yok).
- **Yanlış varsayımlar:** (a) erişim-denemesi-tekrarı-gerekir (yasak — gözlem-yeterli); (b) borç-kapanış=nedensel (değil — D9/E4-sabit); (c) chat=kanıt (değil — disk-şart).
- **Revizyon:** Recompute-çalıştırma-kolu-kaldırıldı (koşul-doğrulaması-yeterli). Plan revize edildi, uygulamaya hazır (Stage-3'te ana-oturuş-disk-gözlemi, subagent-yok).

---

## 3. GÖZLEM DALGALARI (disk-gözlemi — 2026-11-04 damgalı; Stage-3'te ana-oturuşta koşulacak; swarm-YOK)

| # | Gözlem | Dalgası |
|---|---|---|
| L1 | EIA-HC6.1-erişim-durumu + T294/1191-bağlam-denetimi | erişim-gözlemi |
| L2 | Recompute-koşulu (betik + çıktı-yolu + erişim-üçlüsü) | koşul-gözlemi |
| K5b | T329/VA-160-erişim-negatif-emsali (yeniden-okuma-yok) | aleyhte-örnek |

Repo-durumu → `02_LITERATUR/kayitlar/va66b-*.md` (bir borç = bir dosya). Chat özeti kayıt değildir. EIA-dışı-erişim-denemesi YASAK. 00_ARSIV'e dokunulmaz.

## 5. GÖZLEM SONUCU (disk-gözlemi dönüşü — Stage 3; swarm-YOK-erişim-gerekçesiyle)

### 5.1 Gözlem kaydı sonucu
- L1: T294/1191-bağlamı-geçerli (HEAD-503 + redirect; RECS-yok) + betik-VAR + çıktı-YOK → recompute-koşulu-sağlanmadı; indirme-tekrarı-YAPILMADI; kayıt: va66b-erisim-gozlem.md → 1425 (bloke-sürer).
- L2: koşul-üçlüsü-eksik (erişim-bacağı-yok) → recompute-YOK; kayıt: va66b-erisim-gozlem.md-bağlamı → 1425-bağlamı.
- K5b: T329/VA-160-erişim-negatif-emsali-GEÇERLİ + VA-66b-AÇIK-KALIR; kayıt: va66b-k5b-emsal.md → 1426 (açık-kalır).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-emsal T329: erişim-negatif → kayıt-dışı-mümkün; ama VA-66b-borcu-diskte → kapanış-kurulamaz.
- Falsifikatör: YOK (infra-turu; killer-tanımlanmaz). Erişim-bloke + recompute-YOK → **VA-66b BORÇ-AÇIK-KALIR** (1427; nedensel-hüküm-YOK).

## 6. K13 SONCU

| Ö1 (bloke-sürer) | ✅ **TUTTU** | Bağlam-geçerli + çıktı-YOK |
| Ö2 (koşul-sağlanamaz) | ✅ **TUTTU** | Erişim-bacağı-eksik |
| Ö3 (açık-kalır) | ✅ **TUTTU** | Kapanış-koşulu-yok |
| Ö4 (erişim-açılırsa) | ⚠️ **KISMEN** | Koşul-bekler (gelecek-tur) |
| Ö5 (arşiv-belirsiz) | ✅ **TUTTU** | Arşiv-yeri-belirsiz |
| En çok yanlış çıkmasını beklediğim | — | Erişim-turu; yanılma-yönü-yok |
| Kendi hatam | — | Plan-hatası yok; gözlem-tamamlandı |

## 7. YENİ İDDİALAR (1425+; ≤400 krk, D9/E4-sabit + aleyhte dolu; nedensel-YOK)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1425 | EIA-bloke-sürer + recompute-YOK | D9/E4 | korele (açık) | kanıtlı (disk) |
| 1426 | T329-emsal-geçerli + VA-açık-kalır | D9/E4 | korele (açık) | olası/veri yok |
| 1427 | T362 ara-hüküm: borç-açık-kalır | D9 | korele (açık) | olası/veri yok |

Stale-check: VA-66b'ye betik VAR-ama-çıktı-YOK (recompute-koşulu-sağlanmadı; stale borcu yok — hesap-kolu). Omurga-T294 yeniden-okunmadı. Peer kayıtlarına dokunulmadı. EIA-dışı-erişim-denemesi-YAPILMADI. 00_ARSIV-dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-362-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va66b-*.md` (2 yeni) · `02_LITERATUR/iddia-defteri.md` (1425+, ≤400 krk, D9/E4-sabit + aleyhte dolu; nedensel-YOK) · `INDEX.md` DURUM (1 satır; K0-tavanda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-T294 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** EIA-dışı-erişim-denemesi-yasağı-ihlali; kayıt-dışı-kapanışın-nedensel-sanılması; K0-tavan-aşımı.
