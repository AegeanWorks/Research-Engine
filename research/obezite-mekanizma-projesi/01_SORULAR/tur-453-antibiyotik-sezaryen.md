# TUR 453: VA-162 + VA-163 — ANTİBİYOTİK-SERİ (EŞ-SERİ-YOK) + SEZARYEN-SERİ (AYRIM-YOK) + KARDEŞ-NULL; İKİSİ-DE-AÇIK

`#VA-162` `#VA-163` `#antibiyotik` `#sezaryen` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-162 (antibiyotik tüketim-serisi + kohort) + VA-163 (sezaryen-serisi); ikisi-de-açık-sürer.
**Tanımlar:** §0 (es-seri-kriteri + taslak-kuralı + kardeş-null-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: es-seri-YOK + taslak + sabit-etkide-sonme → SÜRER. H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1794-1798 (disk-doğrulamalı: 1791 tekil → 1796 tekil, max 1798; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T453-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Es-seri-kriteri-1
- **Operasyonel tanım:** Maruziyet-serisi × obezite-serisi eş-zamanlı (≥2 ortak-nokta Fig/Tab); tek-seri Z1-kapatmaz.
- **Ölçüm:** DDD/1000 + ülke-hızı + ortak-nokta-sayımı (0=yokluk).

### Kardeş-null-kuralı-2
- **Operasyonel tanım:** Popülasyon-doz-yanıtı discordant-kardeş/ikiz-sabit-etkide null'a-düşerse taşıyıcı aile-karıştırmadır.
- **Ölçüm:** Tab-3-pop vs Tab-4-sabit-etki (3-tahmin).

---

## 1. K13 ÖN-KAYIT

### Ö1 — Antibiyotik-es-serisi bulunamaz (tek-seri-bulunur) · güven: yüksek (%70) · doğrulama: Fig-kaydı
### Ö2 — Bailey-taslak çıkar (tam-metin-duvarsız) · güven: orta (%55) · doğrulama: taslak-kaydı
### Ö3 — Sezaryen-serisi bulunur ama ayrım-YOK · güven: yüksek (%70) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: kardeş-null · güven: orta-yüksek (%65) · doğrulama: K5 ≥1 Fig-kaydı
### En çok yanlış: Ö2-yönü — tam-metin-açılır (duvar-çıkar).
### Taban-oran: seri-sınıfı; Ö4 %65.
### FALSİFİKATÖR: Es-seri + tam-metin-doz-yanıt + ayrımlı-CS + kardeş-persist → KAPANIR; yokluk/taslak/sonme → SÜRER.

---

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Leong-sabit-etki, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1794+ takibi.
- **Bağımsız mı:** evet — 4 kayıt (ayrı yollar).
- **Yanlış varsayımlar:** (a) tek-seri=Z1 (eş-seri-tavanı); (b) abstract=kanıt (taslak-kuralı); (c) pop-yanıt=aile-dışı (kardeş-tavanı). Ucuz alternatif: seri-kapsamı + abstract-duvarı önce okundu.
- **Revizyon:** L3 dosya-D0-notu D9-olarak-alındı (1796). Plan revize edildi, swarm koşuldu.

---

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Klein-2018 DDD-serisi | seri-Fig |
| L2 | Bailey-2014 taslak | kohort-taslak |
| L3 | Betrán-2016 CS-serisi | seri-Fig |
| K5 | Leong-2020 kardeş-null | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L1: DDD-serisi VAR, eş-seri YOK → 1794.
- L2: abstract-only taslak → 1795 (iddia-üretmez).
- L3: CS-serisi VAR, ayrım YOK → 1796.
- K5: sabit-etkide sönme → 1797.

### 5.2 Falsifikatör
- Falsifikatör: ATEŞLENMEDİ. Killer-yok. → **VA-162 AÇIK + VA-163 AÇIK** (1798).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | es-seri-YOK |
| Ö2 | ✅ **TUTTU** | taslak-duvarı |
| Ö3 | ✅ **TUTTU** | seri-var-ayrım-YOK |
| Ö4 | ✅ **TUTTU** | kardeş-null |
| En çok yanlış | Ö2 | Doğru-tahmin — duvar-çıktı |
| Hatam | Ö2-iyimserdim | Tam-metin-açılır-sandım; taslak-kuralı-korundu |

## 7. YENİ İDDİALAR (1794-1798)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1794 | Klein-DDD-serisi | D9/E4 | korele (yokluk) | kanıtlı (tavanlı) |
| 1795 | Bailey-taslak | D9/E4 | korele (belirsiz) | belirsiz (taslak) |
| 1796 | Betrán-CS-serisi | D9/E4 | korele (kısmi) | kanıtlı (tavanlı) |
| 1797 | K5-kardeş-null | D3/E1 | korele (aleyhte) | kanıtlı |
| 1798 | T453 ara-hüküm | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-162/163'e betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1794+, ÖNCE) · `01_SORULAR/tur-453-*.md` · `02_LITERATUR/kayitlar/va162-*.md` + `va163-*.md` (4 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** DDD-satıiş-tavanı; taslak-iddia-riski (1795-üretilmedi); D0/D9-sınırı (1796-notlu).
