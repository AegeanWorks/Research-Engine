# TUR 455: VA-164-L3 REVIVAL (EPOCH-NULL + PMID-DÜZELTME) + VA-165 (SERİ-VAR + GENETİK-SÖNME); VA-164-KAPANDI-YÖNÜ + VA-165-AÇIK

`#VA-164` `#VA-165` `#EPOCH` `#maternal` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-164-L3 borcunu kapat (formül-protein revival) + VA-165 maternal/GDM/genetik üçgeni; VA-164-L3 tamamlanır, VA-165 açık-sürer.
**Tanımlar:** §0 (revival-kriteri + seri-köprü + genetik-üçgenleme).
**Kapsam kilidi:** Yeni VA açılmayacak. Kural: EPOCH-null + PMID-doğrulama → L3-borcu-kapanır; maternal-seri-var + ayar-sönmesi + genetik-pay → VA-165-sürer. H-kartı YALNIZ Z-değişirse. Omurga yeniden okunmaz. Peer kayıtlarına dokunulmadı.
**İddialar:** 1803-1807 (disk-doğrulamalı: 1800 tekil → 1805 tekil, max 1807; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T455-satırı K0-birleştirme-kuralıyla.

---

## 0. TANIMLAR (okuma öncesi)

### Revival-kriteri-1
- **Operasyonel tanım:** Borçlu L3, HTML-tam-metin + Fig-sayısı + PMID-doğrulamasıyla kapanır; abstract-only kol taslak kalır.
- **Ölçüm:** EPOCH BMI-z + CHOP-taslak-ayrımı + PMID-hitCount.

### Genetik-üçgenleme-kuralı-2
- **Operasyonel tanım:** maternal≈paternal + poligenik-pay-%79/94 + doğum-ağırlığı-istisnası aynı-kohortta aynı-yöndeyse sinyal intrauterin-değildir.
- **Ölçüm:** paternal-NC + MCoTS-pay + doğum-BMI-ayrışması.

---

## 1. K13 ÖN-KAYIT

### Ö1 — EPOCH-null çıkar (sönümlü) · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö2 — Maternal-seri bulunur (kısa-pencere) · güven: yüksek (%75) · doğrulama: Fig-kaydı
### Ö3 — GDM-metasında ayar-sönmesi görülür · güven: orta (%60) · doğrulama: Fig-kaydı
### Ö4 — Aleyhte BULUNACAK: genetik-üçgenleme · güven: orta-yüksek (%65) · doğrulama: K5 ≥1 Fig-kaydı
### En çok yanlış: Ö1-yönü — EPOCH-koruma-bulunur (sönmez).
### Taban-oran: revival-sınıfı; Ö4 %65.
### FALSİFİKATÖR: EPOCH-koruma + uzun-seri + GDM-ayar-dayanımı + intrauterin-persist → KAPANIR; null/sönüm/borç → SÜRER.

---

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Bond-2026, bağımsız).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1803+ takibi.
- **Bağımsız mı:** evet — 4 kayıt (ayrı yollar).
- **Yanlış varsayımlar:** (a) görev-PMID-doğrudur (yanlış-çıktı-19386747); (b) davranış-paketi=BMI-koruması (sönüm-tavanı); (c) GDM-havuzu=maternal-etki (ayar-tavanı). Ucuz alternatif: PMID-hitCount önce doğrulandı.
- **Revizyon:** Görev-PMID-hatası düzeltildi (1803); EPOCH-null ile L3 kapatıldı. Plan revize edildi, swarm koşuldu.

---

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L3 | Seidler-2022 EPOCH + CHOP-taslak + PMID-düzeltme | revival-Fig |
| L1 | Driscoll-2020 maternal-seri | seri-Fig |
| L2 | Kawasaki-2018 GDM-meta | meta-Fig |
| K5 | Bond-2026 genetik-üçgenleme | aleyhte |

## 5. SONUCU

### 5.1 Kayıt
- L3: EPOCH-null (3.5y −0.04ns → 5y +0.03ns) + CHOP-taslak + PMID-düzeltmesi → 1803 (L3-borcu-kapandı).
- L1: 26.1→29.0 monoton seri → 1804.
- L2: OR-1.35/BMI-z-+0.14 ama BMI-ayarlı-ns → 1805.
- K5: %79/%94 genetik + maternal-yakınsama → 1806.

### 5.2 Falsifikatör
- Kısmi-ateş: L3-revival kapandı; VA-165-kapanışı ateşlenmedi. → **VA-164-L3 KAPANDI + VA-165 AÇIK** (1807).

## 6. K13 SONCU

| Ö1 | ✅ **TUTTU** | sönüm |
| Ö2 | ✅ **TUTTU** | kısa-seri |
| Ö3 | ✅ **TUTTU** | ayar-sönmesi |
| Ö4 | ✅ **TUTTU** | üçgenleme |
| En çok yanlış | Ö1 | Korku-gerçekleşmedi — null-çıktı |
| Hatam | Görev-PMID'ine-güvendim | Villanueva-bladder-çıktı; hitCount-kurtardı |

## 7. YENİ İDDİALAR (1803-1807)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1803 | EPOCH-null + PMID-düzeltme | D1/E1 | katkılı (null) | kanıtlı (tavanlı) |
| 1804 | Maternal-seri | D9/E3 | korele (kısmi) | kanıtlı (tavanlı) |
| 1805 | GDM-meta | D3/E1 | katkılı (tavanlı) | kanıtlı (tavanlı) |
| 1806 | K5-genetik | D4/E1 | korele (aleyhte) | kanıtlı |
| 1807 | T455 ara-hüküm | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-164/165'e betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1803+, ÖNCE) · `01_SORULAR/tur-455-*.md` · `02_LITERATUR/kayitlar/va164-formul-protein-L3.md` + `va165-*.md` (4 yeni) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** PMID-görev-hatası (düzeltildi); XLSX-5MB-borcu; Vermont-ns; PROSPERO-YOK.
