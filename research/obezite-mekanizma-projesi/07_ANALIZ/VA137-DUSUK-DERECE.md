# VA137 — Düşük-derece düğüm denetimi; FGF21 artık iştaha bağlı; matris v73

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; derece düşüklüğü önem derecesi değil.

## 1. Denetim

Grafikteki en az bağlantılı mekanizma düğümleri tarandı: `mek:NOX4` (1), `mek:FGF21` (2), `mek:SREBP-1c` (2), `mek:ACC` (3). Bunlara yönelik EPMC taraması **5 yeni derleme** doğruladı.

## 2. FGF21 boşluğu

**PMID 42570698** (2026) tam özeti:

> "`Diets low in protein and high in carbohydrates, particularly simple sugars, strongly stimulate the production of FGF21… once secreted, FGF21 acts on the brain, stimulating protein intake and suppressing the preference for sugars.`"

Yani FGF21 yalnızca karaciğer metabolizması değil, **beyin aracılı şeker tercihi** düğümü. `mek:FGF21 → mek:istah_davranis` ve `→ mek:fruktoz` köprüleri eklendi; FGF21 derecesi **2 → 6** çıktı.

⚠ Bu ifadeler ağırlıklı olarak **kemirgen deneylerinden** aktarılmış derleme bulguları; `EVIDENCE_LINK`, insan kanıtı değil.

Diğer kayıtlar: 42883860 (SREBP-1c, ChREBP, AMPK, FGF21, leptin bir arada), 42934234 (AMPK'nın ATP:AMP/ADP oranını algılaması → purinerjik ATP ipliğine bağlantı), 42564630 (adipokin beyin–karaciğer çapraz konuşması), 42114333 (AGE/RAGE, redoks dengesizliği).

## 3. Graf ve matris v73

| Ölçü | VA136 | VA137 |
|---|---|---|
| Kenar | 673 | **687** (+14) |
| Düğüm | 351 | **356** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 30668.0 > hipotalamus 12876.2 > leptin 12833.1 > POMC-AgRP 9503.4 > iştah 8154.7 > iddia2263 6258.7.

## 4. Dürüst kısıt

- 5 kaydın tamamı derleme; birincil deney bu turda yok.
- Düşük derece, düğümün önemsiz olduğu anlamına gelmez; yalnızca **hangi kaynak hattının henüz açılmadığını** gösterir. NOX4 hâlâ derece 1 — o kaynak hattı bulunamadı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Bir düğümün derecesi, literatürdeki önemi değil **projenin o düğümü hangi terimlerle aradığı** hakkında bilgi taşıyor. FGF21'i "karaciğer FGF21" olarak aradığımız sürece 2 kenarda kaldı; "FGF21 şeker tercihi" olarak arayınca 6'ya çıktı. Düşük-derece düğümler, kör noktaların haritadaki izleri.

## 6. VA44 → VA137 zinciri

VA44–VA136 → **VA137: düşük-derece denetimi FGF21'i iştah/şeker tercihine bağladı (2→6), AMPK'yı purinerjik ipliğe bağladı; 687 kenar/356 düğüm; matris v73**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va137_dusuk_derece.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
