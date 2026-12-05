# TUR 447: VA-01 — NHEFS/VA01C-DOĞRULAMA TURU (TEKRAR-ÜRETİM + SEQN-ANAHTARI + N82-REÇETE; KISMEN-KAPANDI)

`#VA-01` `#NHEFS` `#tekrar-üretim` `#NHANES-III` `#SEQN`

**Tarih:** 2026-11-06
**Hedef:** VA-01 1980–88 kırılma-penceresi (NHEFS-1982-84 ulusal-takip + NHANES-III-MA-alt-örneklem): va01c-scripti bit-aynı-tekrar-üretimi (erkek-%20.70/kadın-%33.20) + n1_DU4111-SEQN-anahtarı-doğrulaması (23.808-benzersiz) + N82int-edinim-reçetesi. Birinci VA-01-analitik turu (analitik-kol; NHEFS-kolu-açık-kalır).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi tekrar-kriteri + anahtar-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Analitik-kuralı: tekrar-bit-aynı + anahtar-geçerli → KISMEN-KAPANIR (N82-seri-borçlu); bloklanırsa → SÜRER-notlu. H-kartı/envanter satırı YALNIZ Z-değişirse. Ham-veriye YAZILMADI (salt-okur); N82int-indirilmedi (53-MB T448-işi). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1769+ (disk-doğrulamalı: 1768 tekil, max 1768; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id yazım-ÖNCESİ diskten doğrulandı (T340–T446 dersi; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.1 KB sınırda (izleniyor); T447-satırı K0-T448-birleştirme-kuralıyla (T392-T446 satırı genişletilir; taşarsa kısalt).

---

## 0. TUR-KAPSAMLI ANALİTİK TANIMLAR (okuma öncesi)

### Tekrar-kriteri-1
- **Operasyonel tanım:** va01c-scripti değişmeden-yeniden-koşum; bit-aynı-sonuç = doğrulandı (erkek-%20.70/kadın-%33.20).
- **Ölçüm:** konsol-çıktısı + n-birleşik/yetişkin/MA-sayıları.

### Anahtar-kuralı-1
- **Operasyonel tanım:** n1_DU4111 ilk-5-hane SEQN: %100-sayısal + benzersiz + N82-LRECL-4356-ile-birleşebilir-tasarım; N82int-dosya-YOK → edinim-reçetesi.
- **Ölçüm:** 23.808-satır-taraması + CDC-NCHS-NHEFS-URL-kaydı.

---

## 1. K13 ÖN-KAYIT (ANALİZ ÖNCESİ)

### Ö1 — va01c bit-aynı-tekrar-üretilir · güven: yüksek (%85) · doğrulama ölçütü: konsol-çıktısı
### Ö2 — SEQN-anahtarı geçerli-çıkar (23.8k-benzersiz) · güven: yüksek (%80) · doğrulama ölçütü: dosya-taraması
### Ö3 — N82int repoda BULUNMAZ (edinim-reçetesi-yazılır) · güven: yüksek (%80) · doğrulama ölçütü: dizin-taraması
### Ö4 — Aleyhte: Flegal-farkı-açıklanır (filtre-farkı) + 53-MB-indirme-borcu · güven: yüksek (%70) · doğrulama ölçütü: rapor-notu
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — SEQN-bozuk-çıkar (temiz-çıktı).
### Taban-oran tahmini: analitik-sınıf (birinci); Ö4-kalibrasyonu %60 (T446'da açık-kaldı).
### FALSİFİKATÖR (çift-yönlü): Tekrar-bit-aynı + anahtar-geçerli → KISMEN-KAPANIR; bloklanırsa → SÜRER-notlu.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş:** YOK (analitik tur; aleyhte = N82-dosya-YOK + Flegal-farkı — §4'te).
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-01; çapraz-chunk iddia-no takibi (1769+; ikinci-sayı-YOK).
- **Paralel batch:** YOK (tek-kişilik analitik tur; 53-MB-N82 T448'e).
- **Trigger-vs-background:** Z1 (MA-trendi) + Z2/Z4 (kohort-bağlantısı) + Z5 (NHEFS-doğal-takip) ayrı ayaklarda; tek-kohort-izlem ulusal-seri sayılmayacak.
- **Yanlış varsayımlar:** (a) SEQN-ilk-5-hane (doğrulandı); (b) N82int-repoda (YOK — reçete-yazıldı); (c) Flegal-eşleşme-tam (birkaç-puan-filtre-farkı — açıklandı). Ucuz alternatif: va01c-aynen-koş (yapıldı, ek-kod-YOK).
- **Revizyon:** K5c yerine aleyhte-notu (§4). Plan revize edildi, analize başlandı.

---

## 3. ANALİZ DALGASI (salt-okur; 2026-11-06)

| # | Komut | Sonuç |
|---|---|---|
| A1 | `python 07_ANALIZ/betik/va01c_nhanes3_meksikali_amerikali.py` (değişikliksiz) | Bit-aynı: erkek-%20.70 (n2127), kadın-%33.20 (n2068); birleşik-18.162/yetişkin-14.452/MA-4.195 |
| A2 | n1_DU4111 SEQN-taraması (ilk-5-hane) | 23.808-satır, %100-sayısal, benzersiz (örnek 20751/00946/25061) |
| A3 | N82int.txt araması (repo-geneli) | YOK → CDC-NCHS-NHEFS-1982-84 edinim-reçetesi (T448) |
| K5a | Flegal-farkı-açıklaması (filtre-farkı: %24/%35 vs %20.70/%33.20) | aleyhte-kapalı |
| K5c | 53-MB-indirme-borcu + LRECL-4356-doğrulanmadı | tavan-kaydı |

Ham-veriye yazılmadı (salt-okur); N82int indirilmedi. Chat özeti kayıt değildir.

## 5. LİTERATÜR-DIŞI SONUÇ (analiz çıktısı — Stage 3)

### 5.1 Kayıt
- A1: VA-01c-tekrar → 1769 (bit-aynı; Flegal-yönünde-aynı-mertebe).
- A2+A3: SEQN-anahtar + N82-reçetesi → 1770 (anahtar-TAMAM; dosya-borçlu).
- K5: aleyhte-kapalı (Flegal-farkı-filtre + indirme-borcu).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro: bit-aynı-tekrar + SEQN-temizliği.
- En-güçlü-tavan: N82-dosya-YOK (edinim-T448).
- Falsifikatör: KISMEN-ATEŞLENDİ. → **VA-01 KISMEN-KAPANDI (MA-doğrulaması-TAMAM; NHEFS-seri-BORÇLU)** (1770). Revival: N82int-indirme + SEQN-birleştirme + BMI-değişim-serisi.

## 6. K13 SONCU

| Ö1 (tekrar-bit-aynı) | ✅ **TUTTU** | %20.70/%33.20 |
| Ö2 (SEQN-geçerli) | ✅ **TUTTU** | 23.808-benzersiz |
| Ö3 (N82-YOK) | ✅ **TUTTU** | reçete-yazıldı |
| Ö4 (aleyhte-kapalı) | ✅ **TUTTU** | filtre + borç |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşmedi — anahtar-temiz |
| Kendi hatam | Yok-yönde | Analitik-tur-temiz; indirme-ertelemesi-korundu |

## 7. YENİ İDDİALAR (1769+; ≤400 krk)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1769 | VA-01c-tekrar-üretim (bit-aynı: %20.70/%33.20; n18k/14k/4k) | D9/E1 | korele (doğrulandı) | kanıtlı (tekrar) |
| 1770 | N1-SEQN + N82-reçetesi (23.808-benzersiz; 53-MB-borç) | D9 | korele (kısmi) | belirsiz (tedarik-bekler) |

Stale-check: VA-01'e betik YOK (ölçülmüyor-kolu; stale borcu yok; va01c/va01-hhanes dokunulmadı). Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1769+, ÖNCE-YAZILDI) · `01_SORULAR/tur-447-*.md` (bu dosya) · `INDEX.md` DURUM · `AI-START-HERE.md` §2 (2 hücre). Yeni kayıt-dosyası YOK (çıktı-konsolu-tur-içinde).
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · ham-veri-dosyalari (salt-okur) · trap dosyalar · peer kayıtları · va01c/va01-hhanes (değişiklik-YOK).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** N82-büyük-dosya-borcu; SEQN-bağlantı-tasarım-borcu; Flegal-filtre-farkı-açıklandı.
