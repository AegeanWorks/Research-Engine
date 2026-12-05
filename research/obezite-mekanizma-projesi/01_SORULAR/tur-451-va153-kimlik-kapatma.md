# TUR 451: VA-153 — KİMLİK-KAPATMA (K12g YAZAR-EKSENİ; FLANNERY-KİŞİ-VAR/OBEZİTE-YOK + KASHIWAGI-TASLAK + ECHTAY-DOĞRULANDI; KISMEN-AÇIK)

`#VA-153` `#K12g` `#kimlik` `#Echtay`

**Tarih:** 2026-11-06
**Hedef:** VA-153 (889 Flannery/Bluteau/Kashiwagi + 627 Echtay-adayı; yazar-ekseniyle kimlik kapatma; VA-153 kısmen-açık-sürer).
**Kullanılan operasyonel tanımlar:** §0 (yazar-ekseni-kuralı + taslak-kuralı + künye-doğrulama-kriteri).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: kişi-var-ama-bağlam-YOK → 889-düşürme-onaylı; taslak → iddia-üretmez; künye-doğrulandı-ama-POMC-YOK → 627-askıda. H-kartı/envanter YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İlgili iddialar:** 1785-1788 (disk-doğrulamalı: 1782 tekil → 1786 tekil, max 1788; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-153-yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T451-satırı K0-birleştirme-kuralıyla.

---

## 0. TUR-KAPSAMLI TANIMLAR (okuma öncesi)

### Yazar-ekseni-kuralı-1
- **Operasyonel tanım:** AUTH:"Soyad X" + konu-anahtarı + yıl-aralığı EuropePMC REST core; dergi/cilt türetilmiş-nitelik olarak düşürülür (K12g). Başlık-tahmini kullanılmaz.
- **Ölçüm:** hitCount + EN-İYİ-1 birincil Fig-kaydı; üçlü denenmeden "makale yok" hükmü YOK.

### Taslak-kuralı-2
- **Operasyonel tanım:** Tam-metin-açılmadıysa kayıt taslaktır (K1); VERİ-sayısı-YOK → iddia-üretmez, D9/E4-tavanlı belirsiz.
- **Ölçüm:** erişim-durumu + hasSuppl + n/doz-borcu.

---

## 1. K13 ÖN-KAYIT (SWARM ÖNCESİ)

### Ö1 — Flannery-CR kişisi bulunur ama obezite-bağlamı bulunamaz · güven: orta (%55) · doğrulama: Fig-kaydı
### Ö2 — Bluteau/Kashiwagi obezite-birincili bulunamaz (taslak/kayıt-dışı) · güven: orta (%60) · doğrulama: Fig-kaydı/taslak
### Ö3 — Echtay-12912909 künyesi doğrulanır (EMBOJ-2003) · güven: yüksek (%75) · doğrulama: EuropePMC-hitCount-1 + PMC-tam-metin
### En çok yanlış çıkmasını beklediğim: Ö1-yönü — kişi-bile-bulunamaz (20-isabet-çıkar).
### Taban-oran: kimlik-sınıfı; Ö3-kalibrasyonu %70.
### FALSİFİKATÖR: Flannery/Bluteau-obezite-birincili + Echtay-POMC-köprüsü → VA-153-KAPANIR; kişi-var/bağlam-YOK + taslak + POMC-YOK → KISMEN-AÇIK-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA

- **K5 ayrı geçiş mi:** bu tur kimlik-turudur; aleyhte-ayak = yazar-ekseni-negatifi (L1/L2'nin kendisi); ek K5-tarama ayrıca-değil (kapsam-kilidi).
- **Operasyonel tanım var mı:** evet — §0 iki kural.
- **Chunk planı:** indeks-önce; hedef VA-153; çapraz-chunk 1785+ takibi.
- **Paralel batch'ler bağımsız mı:** evet — 3 kayıt-dosya (ayrı yollar).
- **Yanlış varsayımlar:** (a) kişi-yok=kanıt-yok (kişi-var ama bağlam-yok ayrımı); (b) abstract=kanıt (taslak-kuralı); (c) künye-doğrulama=mekanizma-kapanışı (POMC-köprü-tavanı). Ucuz alternatif: EuropePMC-core önce okundu.
- **Revizyon:** L3 dosya-D1-hatası D5-olarak-düzeltildi (1787). Plan revize edildi, swarm koşuldu.

---

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Little-1999 (Flannery-CR kıkırdak; PMID 10548534) | yazar-ekseni |
| L2 | Kashiwagi-2004 (PMID 15281502; taslak) | yazar-ekseni |
| L3 | Echtay-2003 (PMID 12912909; PMC175801) | künye-doğrulama |

## 5. SONUCU

### 5.1 Kayıt
- L1: Flannery-CR kişisi kıkırdak-literatüründe VAR (20-isabet; EN-İYİ-1 Fig-kanıtlı) ama histamin/reseptör/obezite-bağlamı YOK → 1785 (889-düşürme-onaylı).
- L2: Kashiwagi-M solunum-preparatı taslak (tam-metin-duvarlı, sayı-YOK) → 1786 (iddia-üretmez); Bluteau-obezite-birincili YOK.
- L3: Echtay künyesi DOĞRULANDI (hitCount-1, PMC-açık, Fig-düzeyi HNE-UCP) ama POMC/Hsp70.1 YOK → 1787 (627-askıda-sürer).

### 5.2 Falsifikatör
- Falsifikatör: ATEŞLENMEDİ (kısmi). Killer-yok. → **VA-153 KISMEN-AÇIK-SÜRER** (1788). Revival: Echtay-POMC-köprüsü + Kashiwagi-tam-metni.

## 6. K13 SONCU

| Ö1 (kişi-var/bağlam-YOK) | ✅ **TUTTU** | Little-1999 |
| Ö2 (taslak/kayıt-dışı) | ✅ **TUTTU-kısmi** | Kashiwagi-taslak |
| Ö3 (Echtay-doğrulandı) | ✅ **TUTTU** | hitCount-1 + PMC |
| En çok yanlış | Ö1 | Korku-gerçekleşmedi — kişi-bulundu |
| Kendi hatam | Ö1-yönünde-iyimserdim | Yokluğu-kişiye-yordum; bağlam-ayrımı-korundu |

## 7. YENİ İDDİALAR (1785-1788; D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1785 | Flannery-kişi-var/obezite-YOK | D7/E4 | korele (yokluk) | kanıtlı (yokluk) |
| 1786 | Kashiwagi-taslak (iddia-üretmez) | D9/E4 | korele (belirsiz) | belirsiz (taslak) |
| 1787 | Echtay-doğrulandı (D5-düzeltmeli) | D5/E3 | katkılı | kanıtlı (tavanlı) |
| 1788 | T451 ara-hüküm: VA-153 KISMEN-AÇIK | D9 | korele (kısmi) | belirsiz (tavanlı) |

Stale-check: VA-153'e betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (canonical, 1785+, ÖNCE-YAZILDI) · `01_SORULAR/tur-451-*.md` · `02_LITERATUR/kayitlar/va153-*.md` (3 yeni) · `INDEX.md` DURUM · `AI-START-HERE.md` §2.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** L1-RA-üstsimge-borcu; L2-tam-metin-duvarı; L3-POMC-köprü-tavanı; kişi-var/bağlam-YOK-ayrım-riski (1785/1788-ayrıştı).
