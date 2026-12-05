# VA98 — Leptin→ACC→malonyl-CoA tam metin; matris v34

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin yükseltmesi: PMID 17956983 (PMC2077261)

**Ledger'da yok.** Tam metin doğruladı:

- ICV leptin → arkuate nucleus (Arc) ve PVN'de **pAMPK↓**, **Ser79 p-ACC↓** (yani ACC aktivasyonu); LHA/VMN/DMN'de etki yok → **bölge özgüllüğü**.
- Arc'ta konstitutif aktif AMPK ekspresyonu leptinin ACC aktivasyonunu **tamamen bloke etti** → AMPK, ACC'nin üstünde.
- **Arc malonyl-CoA leptin ile arttı**, ACC inhibitörü TOFA bunu önledi; TOFA ayrıca leptinin yem↓, kilo↓ ve NPY mRNA↓ etkilerini de bloke etti.
- PVN'de malonyl-CoA artmadı, yerine **palmitoyl-CoA arttı** → çekirdeğe özgü efektör.

## 2. Moleküler kavşak (VA97 + VA98)

Artık aynı eksende iki zıt kol tam metinle doğrulandı:

| | AMPK | ACC | malonyl-CoA | yem |
|---|---|---|---|---|
| **Fruktoz** (18971329) | ↑ | fosforile/inaktif | **↓** | ↑ |
| **Leptin** (17956983) | ↓ | defosforile/aktif | **↑** | ↓ |

Bu, VA69 üçlü kanıtının (aynı protokolde leptin AUC null + beyin/iştah fruktoz lehine) **mekanistik olarak neden beklenen bir sonuç olduğunu** açıklıyor: iki sinyal aynı düğümde zıt yönde çalışıyor; net plazma leptin ölçümü bu etkileşimi görmez.

Yeni düğüm **mek:AMPK** eklendi; fruktoz çalışmasına da geriye dönük `FULLTEXT_VERIFIED` AMPK kenarı verildi.

## 3. Graf ve matris v34

| Ölçü | VA97 | VA98 |
|---|---|---|
| Kenar | 225 | **229** (+4) |
| Düğüm | 176 | **178** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **4440.0** > leptin 3816.3 > POMC-AgRP 3583.5 > iddia 2263 2728.0 > hipotalamus 2313.2. Sıralama korundu.

## 4. Dürüst kısıt

- Sıçan, ICV uygulama; insan yok, fruktoz bu protokolde yok → K12e aktarım yok.
- TOFA farmakolojik inhibitör; sonuç "ACC gerekli" yönünde ama mekanizma hipotezi olarak kayıtlı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA98 zinciri

VA44–VA97 → **VA98: leptinin AMPK↓→ACC aktif→malonyl-CoA↑ zinciri tam metinle doğrulandı ve fruktoz koluyla aynı eksende zıt yönde kavuştu; 229 kenar/178 düğüm; matris v34 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va98_leptin_acc.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
