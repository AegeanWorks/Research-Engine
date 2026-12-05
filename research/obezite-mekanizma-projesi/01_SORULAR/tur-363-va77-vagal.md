# TUR 363: VA-77 — VAGAL-KAYNAK-ARŞİVİ + 00_ARSIV-DIŞI-ARAMA + VA-89-BAĞLAMI

`#VA-77` `#vagal` `#arsiv` `#kayit-disi`

**Tarih:** 2026-11-04
**Hedef:** VA-77 — vagal-kaynak-arşivi (kayıtlar-taraması + 00_ARSIV-dışı-repo-taraması-okuma-sadece) + arşiv-yeri-sabitimi + VA-89-bağlamı (T361-bağlam). Bu tur literatür-swarmı-YOK turdur (repo-arama; ana-oturuş); 00_ARSIV'e YAZMA-YOK (sadece-okuma).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Nedensel-iddia YOK; ledger'a yalnızca arşiv-durum-satırı yazılır (D9/E4). 00_ARSIV'e YAZMA-YOK (sadece-okuma; kural). Tuzak dosyalara dokunulmaz. Peer dosya/kayıtlarına dokunulmayacak. H-kartı/envanter değişmez (Z-yok).
**İlgili iddialar:** arşiv-durum-satırı · yeni 1428+ (disk-doğrulamalı: 1425 satır, max 1427, tekil).
**Sıra-güvenliği:** max-id yazım-ÖNCESİ diskten doğrulandı (T340–T362 dersi).
**K0-güvenliği:** INDEX 35.9 KB (tavan-altı); T363-satırı eklenecek, tavan-aşılırsa T341-T344-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Arşiv-bulgu
- **Operasyonel tanım:** Vagal-kaynağın-repo-içinde-yolu-sabitlenmiş-bulması (dizin + dosya-adı + satır-aralığı).
- **Ölçüm:** yol + tarih-damgası; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Yol-sabitlenmeden-kapanış kurulmaz.

### Arşiv-dışı-kapsam
- **Operasyonel tanım:** 00_ARSIV-dışı-tüm-repo-alanlarında-tamamlanmış-tarama (kayıtlar + sorular + analiz + gözlemler).
- **Ölçüm:** taranan-dizin-listesi + eşleşme-sayısı (0-da-sonuçtur).
- **Hüküm kuralı:** Kapsam-tamamlanmadan-YOK-hükmü kurulmaz.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — literatür-yok)

### Ö1 — Vagal-kayıt-diskte-YOK-sürer · güven: orta-yüksek (%70) · doğrulama ölçütü: dosya-taraması
### Ö2 — Arşiv-yeri-belirsiz-sürer · güven: orta-yüksek (%65) · doğrulama ölçütü: dosya-taraması
### Ö3 — VA-89-bağlamı-açık-kalır · güven: orta-yüksek (%65) · doğrulama ölçütü: dosya-taraması
### Ö4 — Aleyhte BULUNACAK: kayıt-bulunursa-arşiv-yeri · güven: düşük-orta (%40) · doğrulama ölçütü: ayrı-geçişte ≥1 dosya-gözlemi
### Ö5 — 00_ARSIV-dışı-arama-tamamlanır · güven: orta (%60) · doğrulama ölçütü: tarama-kapsamı
### En çok yanlış çıkmasını beklediğim: — (arşiv-turu; yanılma-yönü-yok).
### Taban-oran tahmini: Arşiv-kapanış sınıfı (ilk av); Ö4-kalibrasyonu %40.
### FALSİFİKATÖR: Kayıt-bulunur + yeri-sabitlenir → VA-kapanır (kayıt-dışı); aksi-halde açık-kalır (AJAR-değil-açık).

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5b emsal (VA-66b/160-kalıbı, yeniden-okuma-yok).
- **Operasyonel tanım var mı:** evet — §0 iki tanım (arşiv-bulgu, arşiv-dışı-kapsam); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-77; çapraz-chunk iddia-no takibi (T361/1423-bağlam; aynı-borçta-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 2 kayıt-dosya-taraması (va77-*.md; ayrı yollar, paylaşılan dosya yok); swarm-YOK-arşiv-gerekçesiyle.
- **Trigger-vs-background:** YOK (nedensel-iddia-yok; Z-yok; H-yok).
- **Yanlış varsayımlar:** (a) 00_ARSIV'e-yazılabilir (YASAK — sadece-okuma); (b) borç-kapanış=nedensel (değil — D9/E4-sabit); (c) chat=kanıt (değil — disk-şart).
- **Revizyon:** 00_ARSIV-yazma-kolu-kaldırıldı (sadece-okuma-şartı-eklendi). Plan revize edildi, uygulamaya hazır (Stage-3'te ana-oturuş-disk-taraması, subagent-yok).

---

## 3. TARAMA DALGALARI (disk-taraması — 2026-11-04 damgalı; Stage-3'te ana-oturuşta koşulacak; swarm-YOK)

| # | Gözlem | Dalgası |
|---|---|---|
| L1 | kayitlar + sorular-taraması (vagal/vagus/VN/kaynak) | kayıt-taraması |
| L2 | 00_ARSIV-dışı-repo-taraması (analiz + gözlemler + sorular; 00_ARSIV-sadece-okuma) | repo-taraması |
| K5b | VA-66b/160-erişim-emsali (yeniden-okuma-yok) | aleyhte-örnek |

Repo-durumu → `02_LITERATUR/kayitlar/va77-*.md` (bir tarama = bir dosya). Chat özeti kayıt değildir. 00_ARSIV'e YAZMA-YOK (sadece-okuma).

## 5. TARAMA SONUCU (disk-taraması dönüşü — Stage 3; swarm-YOK-arşiv-gerekçesiyle)

### 5.1 Tarama kaydı sonucu
- L1: kayitlar + sorular-taraması → 5+2-eşleşme (fruktoz-R9 + va150-surgical + DVC + Barak + va086-notu); kayıt: va77-kayit-taramasi.md → 1428 (kayıt-dağınık-VAR; T361-kayıt-YOK-hükmü-YANLIŞ).
- L2: 00_ARSIV-dışı-repo-taraması-tamam (betik/kök-YOK + gozlemler-5 + 00_ARSIV-dizin-sadece-okundu); kayıt: va77-kayit-taramasi.md-bağlamı → 1428-bağlamı.
- K5b: VA-66b/160-erişim-emsali-GEÇERLİ + arşiv-derleme-YAPILMADI (00_ARSIV-yasağı); kayıt: va77-k5b-emsal.md → 1429 (düzeltme-geçerli).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-buluntu: vagal-kaynaklar-DAĞINIK-VAR (kayitlar-5 + gozlemler-5) → T361-kayıt-YOK-hükmü-çöktü.
- En-güçlü-tavan: tek-arşiv-YOK + derleme-kapsam-dışı + 00_ARSIV-yasağı → arşiv-borcu-sürer.
- Falsifikatör: YOK (infra-turu; killer-tanımlanmaz). Kayıt-dağınık + arşiv-yok → **VA-77 BORÇ-AÇIK-KALIR** (1430; nedensel-hüküm-YOK).

## 6. K13 SONCU

| Ö1 (kayıt-YOK-sürer) | ❌ **YANLIŞ (kayıt-bulundu)** | 5+2-eşleşme-diskte |
| Ö2 (yer-belirsiz-sürer) | ✅ **TUTTU** | Tek-arşiv-YOK |
| Ö3 (VA-89-açık-kalır) | ✅ **TUTTU** | Arşiv-derleme-yok |
| Ö4 (kayıt-bulunursa) | ✅ **TUTTU** | Buluntu-yer-değil (düzeltme) |
| Ö5 (dışı-arama-tamamlanır) | ✅ **TUTTU** | Kapsam-tamamlandı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — kayıt-diskte-çıktı |
| Kendi hatam | Ö1-yönü | T361-hükmü-aceleciydi; bu-tur-düzeltti |

## 7. YENİ İDDİALAR (1428+; ≤400 krk, D9/E4-sabit + aleyhte dolu; nedensel-YOK)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1428 | Vagal-kayıt-dağınık-VAR + arşiv-YOK (düzeltme) | D9/E4 | korele (kısmi) | kanıtlı (tarama) |
| 1429 | T361-hükmü-düzeltildi + emsal-geçerli | D9/E4 | korele (açık) | kanıtlı (tarama) |
| 1430 | T363 ara-hüküm: borç-açık-kalır | D9 | korele (açık) | olası/veri yok |

Stale-check: VA-77'ye betik YOK (arşiv-kolu; stale borcu yok). Omurga-yok. Peer kayıtlarına dokunulmadı. 00_ARSIV'e-YAZMA-YOK-sadece-okuma-korundu.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-363-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va77-*.md` (2 yeni) · `02_LITERATUR/iddia-defteri.md` (1428+, ≤400 krk, D9/E4-sabit + aleyhte dolu; nedensel-YOK) · `INDEX.md` DURUM (1 satır; K0-tavanda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (YAZMA-YOK; sadece-okuma) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** 00_ARSIV'e-yazma-yasağı-ihlali; kayıt-dışı-kapanışın-nedensel-sanılması; K0-tavan-aşımı.
