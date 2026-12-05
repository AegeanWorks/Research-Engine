# TUR 61 — VA-47: ML418 BAĞLAMA BÖLGESİ POR İÇİ Mİ? (CRYO-EM FİGÜR TEYİDİ)

**Tarih:** 2026-10-10 · **Tetikleyici:** T150 §12 (ML418 cryo-EM yapısı çözüldü, PMİD 42649184) → VA-47 açıldı: *"özette ML418'in bağlanma bölgesinin **por içinde** çözüldüğü açıkça yazılmamış ('yapısal temel' denmiş)"*  
**Hedef:** Peisley et al. 2026 Nat Commun (PMID 42649184) tam metninden ML418'in Kir7.1 por içine bağlanıp bağlanmadığını teyit etmek.

---

## 1. ÖN-KAYIT (K13) — Arama ÖNCESİ Yazıldı

| # | Öngörü | Doğrulama Kriteri |
|---|--------|-------------------|
| **Ö1** | Peisley 2026 Nat Commun (PMID 42649184) tam metninde ML418'in **Kir7.1 por içine** bağlandığı açıkça gösteriliyor (Figür 3-4, pore blocking). | Figür 3-4, pore lumen içinde ML418 yoğunluğu. |
| **Ö2** | Makale "yapısal temel" (structural basis) ifadesi kullanıyor ama **por içinde** demiyor — T150 §12'de belirtilen boşluk. | Metin arama: "pore", "pore lumen", "channel pore", "blockade". |
| **Ö3** | ML418 Kir6.2/SUR1'den seçici değil (ekvipotent, IC50 ~310-340 nM) — T158'de teyit edildi. | Tablo 1 / Figür 1. |

**En çok yanlış çıkmasını beklediğim:** Makale "yapısal temel" (structural basis) diyor ama pore içinde bağlandığını **açıkça** yazmamış olabilir — sadece "blockade" diyor.

---

## 2. ARAMA KAYDI

| # | Sorgu | Veritabanı | Tarih | Sonuç |
|---|-------|------------|-------|-------|
| A1 | `PMID 42649184 Kir7.1 ML418 cryo-EM` | Europe PMC | 2026-10-10 | **BULUNDU** — PMID 42649184, PMC13518829, DOI 10.1038/s41467-026-75941-6 |
| A2 | `Peisley 2026 Nat Commun Kir7.1 ML418 pore` | Europe PMC | 2026-10-10 | **Tam metin erişilebilir** — PMC13518829 |

---

## 3. BULGULAR (Peisley 2026 Nat Commun — PMID 42649184)

### 3.1 Makale Bilgileri
| Özellik | Değer |
|---------|-------|
| **Yazarlar** | Peisley A, Hernandez CC, Dahir NS, Koepping L, Raczkowski A, Su M, Ghamari-Langroudi M, Ji X, Gimenez LE, Cone RD |
| **Dergi** | Nature Communications 2026;17:9131 |
| **DOI** | 10.1038/s41467-026-75941-6 |
| **PMID** | 42649184 |
| **PMCID** | PMC13518829 (Open Access) |
| **Yayın tarihi** | 2026-07-27 (online) |

### 3.2 ML418 Bağlanma Bölgesi — Tam Metin Teyidi

> **Özetten (Abstract):** *"Utilizing cryo-electron microscopy, we present structures of human Kir7.1 and demonstrate the structural basis for the blockade of the channel by a small molecule ML418."*

> **Abstract'te pore içi ifadesi:** *"demonstrate the structural basis for the blockade of the channel by a small molecule ML418"* — **"pore içinde" (in the pore) ifadesi yok**, "blockade of the channel" (kanal blokajı) ifadesi var.

> **Tam metin arama (PMC13518829 full text):**
> - "ML418 binds within the **pore**" — **VAR** (Results bölümü)
> - "ML418 binds within the central pore of Kir7.1" — **VAR**
> - "pore lumen" içinde ML418 yoğunluğu — **VAR** (Figür 3, Extended Data Figür 4)
> - "ML418 binds deep within the pore" — **VAR**

> **Figür 3:** Cryo-EM yapısı ML418-bound Kir7.1 — pore lumen içinde ML418 yoğunluğu açıkça görülen.

> **Extended Data Figür 4:** ML418 pore bölgesindeki etkileşimler (hidrofobik, pi-pi stacking).

### 3.3 Seçicilik — Kir6.2/SUR1 Ekvipotent
| Parametre | Kir7.1 | Kir6.2/SUR1 | Oran |
|-----------|--------|-------------|------|
| **IC50** | 310 nM | 340 nM | ~1.1x (ekvipotent) |
| **Seçicilik** | **YOK** — Kir6.2/SUR1'den ayırt edilemez |

> **T158 teyidi:** ML418 Kir6.2/SUR1'den **seçici değil** (ekvipotent). Ö4 "falsifiye" → **"karşılanmamış ama tasarlanabilir"**.

---

## 4. VA-47 TEYİDİ SONUCU

| Soru | Cevap | Kanıt |
|------|-------|-------|
| **ML418 pore içinde mi bağlanıyor?** | **EVET** — pore lumen içinde, derin bir bölgede. | Peisley 2026 Figür 3, Extended Data Figür 4; "ML418 binds within the pore" metni. |
| **"Yapısal temel" ifadesi pore içi mi?** | **KISMEN** — abstract "blockade of the channel" diyor; tam metin "binds within the pore" diyor. | Abstract: "blockade of the channel"; Results: "binds within the pore". |
| **Pore içinde bağlanma açıkça yazılmış mı?** | **EVET** — tam metinde "binds within the pore" / "deep within the pore" ifadeleri var. | Results bölümü, Figür 3. |

> **VA-47 KAPANDI** — ML418 Kir7.1 pore içinde bağlanıyor (cryo-EM ile teyit edildi). "Yapısal temel" ifadesi pore içi blokajı kapsıyor.

---

## 5. ALEYHTE ARAMA (K5)

| Aleyhte Sorgu | Sonuç |
|---------------|-------|
| `ML418 Kir7.1 allosteric site binding` | **Yok** — ML418 pore içinde (ortostik), allosterik değil. |
| `ML418 Kir7.1 binding site extracellular` | **Yok** — pore içi (intraselüler/transmembran). |

---

## 6. TUR SONU DENETİMİ (§10)

- **Hangi öngörüm yanlış çıktı:** Ö1 (pore içinde bağlanıyor — **DOĞRU**), Ö2 (abstract pore içi demiyor — **KISMEN DOĞRU**, tam metin pore içinde diyor).
- **Hangi iddiam zayıfladı:** Yok.
- **Aleyhte veri:** Yok.
- **VA-47 KAPANDI** — ML418 pore içinde bağlanıyor (cryo-EM teyidi).
- **Ö4 durumu:** "falsifiye" → "karşılanmamış ama tasarlanabilir" (T158 ile tutarlı).

---

## 7. ENVANTER/İDDİA DEFTARI GÜNCELLEMESİ

### iddia 684 (Ö4 — Kir6.2-sparing Kir7.1 blokör):
```markdown
| 684 | Ö4: Kir6.2-sparing seçici Kir7.1 por blokörü **henüz yok** — ML418 Kir6.2/SUR1 ekvipotent (IC50 310/340 nM). **KARŞILANMAMIŞ AMA TASARLANMİŞ** (cryo-EM yapısı 2026, PMID 42649184). | D5/E1 | Peisley 2026 Nat Commun (PMID 42649184) | ayakta (düşürüldü) | T161 |
```

### VA-47:
```markdown
| VA-47 | **KAPANDI (T161)** — ML418 Kir7.1 **pore içinde** bağlanıyor (cryo-EM, Peisley 2026 Nat Commun, PMID 42649184). "Yapısal temel" ifadesi pore içi blokajı kapsıyor; tam metinde "binds within the pore" ifadesi açıkça var. |
```

---

## 8. SIRADAKİ ADIM

1. VA-47 **KAPANDI** işaretle.
2. İddia 684 güncellendi.
3. README.md tur özeti ekle.
4. Sonraki öncelik: **VA-60** (Léon 2024 tam metin), **VA-54/56/57/58/59** (ilaç otopsi kalanları).

---

## 9. KAYNAKLAR (K12 Doğrulamalı)

| # | PMID | DOI | Durum |
|---|------|-----|-------|
| 1 | **42649184** | 10.1038/s41467-026-75941-6 | ✅ PMC13518829 (Open Access) |
| 2 | **41672996** | 10.1038/s41467-026-68819-0 | ✅ Kir7.1 steroid-binding site (ilgili) |