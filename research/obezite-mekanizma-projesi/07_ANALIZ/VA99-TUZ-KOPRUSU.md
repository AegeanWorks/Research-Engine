# VA99 — Merkezi köprü tam metinle doğrulandı; matris v35

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. PMID 29507217 (ledger iddia 2090) — tam metin

Ledger'ın "yüksek tuz → AR/fruktokinaz → endojen fruktoz → leptin direnci + hiperfaji → obezite" köprü iddiası tam metinle doğrulandı:

- Farelerde %1 tuzlu su 30 hafta → portal osmolalite ↑ → **TonEBP/AR poliyol yolu** → karaciğer **ve hipotalamusta** sorbitol/fruktoz ↑.
- **Hiperleptinemi**: plazma leptin **24.3 ± 5.8 vs 6.3 ± 2.3 ng/mL**; adipoz leptin mRNA ↑.
- **Hipotalamik leptin direnci**: leptin enjeksiyonu kontrol/KHK-KO farelerde yemi azalttı, **tuzlu WT farelerde azaltmadı**; hipotalamik **pSTAT3 ↓**; etki kilo artışından önce (12. hafta) başlıyor.
- **KHK-A/C KO fareler korumalı** — nedensellik kanıtı.
- İnsan kolu: 13,070 Japon erişkinde >11 g/gün tuz, diyabet **OR 1.33** ve NAFLD insidansı ↑ — **gözlemsel**, CNS/leptin ölçümü yok.

Bu, projenin merkezi mekanizmasının **farelerde nedensel, insanlarda yalnızca ilişkisel** olduğunu netleştiriyor; K12e gereği insana aktarım yapılmadı.

## 2. PMID 14532332 — tam metin, ledger'da YOK

Hipotalamik **malonyl-CoA**, yem alımının negatif mediatörü: açlıkta düşük, refeeding'de ~5 kat, C75 ile 4–8 kat ↑ ve yem↓; ACC inhibitörü TOFA hem malonyl-CoA artışını hem yem baskılanmasını bloke etti; NPY/AgRP↓, POMC↑. VA97–VA98'deki kavşağın deneysel temelini sağlıyor.

## 3. Graf ve matris v35

| Ölçü | VA98 | VA99 |
|---|---|---|
| Kenar | 229 | **235** (+6) |
| Düğüm | 178 | **180** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **4518.1** > leptin 3881.2 > POMC-AgRP 3658.5 > iddia 2263 2755.7 > hipotalamus 2467.6. Sıralama korundu.

## 4. Dürüst kısıt

- 29507217'nin insan kohortu retrospektif, tek merkezli; nedensel değil.
- 14532332 fare i.c.v.; farmakolojik inhibitörler mekanizma kanıtı, insan verisi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA99 zinciri

VA44–VA98 → **VA99: merkezi tuz→endojen fruktoz→leptin direnci köprüsü tam metinle doğrulandı (KHK KO korumalı, insan kohortu ilişkisel); malonyl-CoA mediatörü eklendi; 235 kenar/180 düğüm; matris v35 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va99_tuz_koprusu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
