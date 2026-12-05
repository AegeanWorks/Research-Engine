# TUR 402: VA-86 — VAGAL İNFRA-TARAMA TURU (NTS/DMV-DEVRE + VAGOTOMİ-NULL + İNSAN-0 + 4-TAVAN; T361-363-BAĞLAMI)

`#VA-86` `#vagal` `#infra` `#NTS` `#vagotomi`

**Tarih:** 2026-11-06
**Hedef:** VA-86-infra (vagal-afferent kaynak taraması 790; T361-363-infra-açık bağlamı): NTS/DMV-sinyal-devresi + vagotomi-null + insan-kayıt-avı + kaynak-tarama + 4-tavan. Birinci-infra-tarama-turu (infra-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi devre-kanıt-tanımı + sham-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. İnfra-kuralı: doğrudan-insan-vagal-kaydı + NTS-eşleşmesi → AÇILIR; devre + null-kutup → SÜRER (infra-borçlu); yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T361-363-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** kaynak-tarama + insan-avı TASLAK (D4/E3; yokluk-çıkarımı-tavanlı). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1591+ (disk-doğrulamalı: 1590 tekil, max 1590).
**Sıra-güvenliği:** max-id + VA-086-yeni-dosya-yokluğu (va086-infra-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 35.9 KB sınırda; T402-satırı K0-T403-birleştirme-kuralıyla (T392-T401 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Devre-kanıtı-1
- **Operasyonel tanım:** Vagal-afferent → NTS → efferent-yay devresinin Fig-düzeyi gösterimi (Hayes/Ruiter/Kinzig; erkek-sıçan-akut-tavanlı; sürücü-hükmü-YOK).
- **Ölçüm:** site-kontrolü (NTS-vs-ventrikül) + hastalık-ayrışması (CeA) + doz-tavanı-notu.

### Sham-kuralı-1
- **Operasyonel tanım:** Vagotomi-başarısının çift-kriterle (CCK-8 + mide-ağırlığı) doğrulanması + sham-operasyon-içsel-geçerliliği (Morais-%83).
- **Ölçüm:** başarı-oranı + distansiyon-eşiği + pair-fed-eksikliği-notu.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — İnsan-vagal-kaydı BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: kohort-taraması
### Ö2 — 790-kaynak-taraması kısmi-bulunur (2-kayıt) · güven: orta (%55) · doğrulama ölçütü: hitCount-2361-taraması
### Ö3 — NTS/DMV-devre-özeti çıkar (3-kaynak) · güven: orta (%60) · doğrulama ölçütü: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: vagotomi-null + sinyal-karışması · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 4-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — kaynak-tarama-tam-metinsiz-kalır (abstract-tavanı).
### Taban-oran tahmini: infra-sınıf (birinci); Ö4-kalibrasyonu %60 (T401'de AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): İnsan-kayıt + NTS-eşleşmesi → AÇILIR; devre + null → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (NTS/DMV-devre) + K5b null (vagotomi + sham + sinyal-karışması) + K5c 4-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-86; çapraz-chunk iddia-no takibi (1591+; T361-363-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 5 kayıt-dosya (va086-infra-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (kaynak-serisi) + Z2/Z4 (devre + doz) + Z5 (vagotomi-doğal-lezyon + sham) ayrı ayaklarda; hayvan-devre insan-sürücü sayılmayacak.
- **Yanlış varsayımlar:** (a) abstract-kayıt=Fig-kayıt (tavan); (b) NTS-sinyali=obezite-sürücüsü (yön-tavanı); (c) sham-sız-karşılaştırma=vagotomi-etkisi (sham-tavanı); (d) tek-cinsiyet-akut=kronik (süre-tavanı). Ucuz alternatif: Hayes-Fig1 + Morais-Tab1 + Ruiter-Fig önce okunur.
- **Revizyon:** K5c'ye piloroplasti-karıştırıcısı + pair-fed-eksikliği eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Vagal/NTS/leptin (hitCount-2361; 20-tara-2-kayıt) | kaynak (TASLAK) |
| L2 | Hayes-2009 + Ruiter-2010 + Kinzig-2002 tam-metin | devre (3-kaynak) |
| L3 | Morais-2023-vagotomi + sham + bariatrik | null (REE-ns) |
| K5a | En-güçlü-pro (devre-Fig) | aleyhte-çekirdek |
| K5b | Null (vagotomi + sham + sinyal-karışması) | ayrım/tavan |
| K5c | 4-tavan (insan-YOK + tür + sinyal + sham) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va086-infra-*.md` (5 dosya; 2 TASLAK-av). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: kaynak-2 (Marongiu-2025 + Ritchey-2026; abstract-only-TASLAK; 429-web-borcu); kayıt TASLAK → 1591-bağlamı.
- L2: devre-3 (Hayes-GLP-1 + Ruiter-leptin + Kinzig-site-ayrışımı; erkek-sıçan-akut; 31-VERİ + 7-Fig); kayıt: va086-infra-nts-dmv.md → 1591.
- L3: vagotomi-null (Morais-REE-ns + BAT-ns + hipotalamik-ns; sham-%83; CCK+mide-çift-kriter); kayıt: va086-infra-k5-vagotomi.md → 1592.
- İnsan-avı: 0 (üçlü-taşıyan-yok; 2-aday-obezite-kovaryetsiz-TASLAK); kayıt TASLAK → 1593.
- K5c: 4-tavan → aleyhte-sütunlarda (kayıt: va086-infra-k5c-tavan.md → 1594).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro devre-kutbu (NTS-site-kontrollü + CeA-hastalık-ayrışması) AMA erkek-sıçan-akut + E4 + sürücü-hükmü-YOK.
- En-güçlü-null vagotomi-REE-ns (sham-içsel-geçerli; pair-fed-YOK; piloroplasti-YOK-artı).
- Falsifikatör: ATEŞLENMEDİ (infra-kol). Killer-yok (insan-kayıt-0). → **VA-86 İNFRA-AÇIK-SÜRER (devre-VAR + insan-YOK; KAPANMADI)** (1595). Revival: insan-vagal-kayıt + NTS-eşleşmesi.

## 6. K13 SONCU

| Ö1 (insan-0) | ✅ **TUTTU** | üçlü-taşıyan-0 |
| Ö2 (kaynak-kısmi) | ✅ **TUTTU-kısmi** | 2-kayıt-ama-TASLAK |
| Ö3 (devre-özeti) | ✅ **TUTTU** | 3-kaynak-31-VERİ |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | vagotomi-null + karışma |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 4-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku-gerçekleşti — tam-metinsiz-kaldı |
| Kendi hatam | Ö2-iyimserdim | Abstract-tavanını-hafife-aldım; TASLAK-oranı-%40 |

## 7. YENİ İDDİALAR (1591+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1591 | NTS/DMV-devre (Hayes + Ruiter + Kinzig; 31-VERİ; site-kontrollü) | D5/E4 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1592 | Vagotomi-null (Morais-REE-ns; BAT-ns; sham-%83; GLP-1-körelme) | D5/E1 | korele (null) | kanıtlı |
| 1593 | İnsan-kayıt-0 + kaynak-TASLAK (hitCount-2361; 2-abstract; 0-Fig) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1594 | 4-tavan (insan-YOK + tür + sinyal-karışması + sham) | D9 | korele (tavan) | kanıtlı (tavan) |
| 1595 | T402 ara-hüküm: VA-86 İNFRA-AÇIK-SÜRER (devre-VAR + insan-YOK) | D9 | korele (infra) | belirsiz (tavanlı) |

Stale-check: VA-86'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); T361-363 yeniden-okunmadı; kesit-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-402-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va086-infra-*.md` (5 yeni; 2 TASLAK-av) · `02_LITERATUR/iddia-defteri.md` (1591+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T361-363 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** abstract-tavanı (%40-TASLAK); erkek-sıçan-akut; E4-insan-dozu-bilinmez; sham/pair-fed-tavanı.
