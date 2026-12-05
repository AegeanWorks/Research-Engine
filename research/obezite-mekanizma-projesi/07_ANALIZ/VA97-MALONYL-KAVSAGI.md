# VA97 — Fruktoz ve leptin aynı hipotalamik düğümde kavuşuyor; matris v33

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Üç doğrulama

| PMID | Düzey | Bulgular | Ledger |
|---|---|---|---|
| **26035307** | tam metin (PMC4452737) | 25 gebede BOS fruktozu plazmanın **~20 katı**, sorbitol **~9 katı**; BOS fruktozu ~ BOS glukozu (ρ0.45) ve sorbitol (ρ0.75) | **var** |
| **18971329** | tam metin (PMC2579345) | fare i.c.v. fruktoz → hipotalamik **ATP↓, AMPK↑, ACC↑, malonyl-CoA↓, POMC mRNA↓, yem↑**; glukoz tersi | **YOK** |
| **18032600** | core abstract | **leptin hipotalamik malonyl-CoA'yı artırıyor**, glukozla **additif**; ob/ob'da glukoz etkisi normal → leptin bu etki için gerekli değil | **YOK** |

## 2. Kavşak bulgusu

Bu üç kayıt birlikte, fruktoz ile leptinin **aynı hipotalamik düğümde** zıt yönde çalıştığını gösteriyor:

- **Fruktoz** malonyl-CoA'yı **düşürüyor** (18971329) → POMC↓ → yem↑.
- **Leptin** malonyl-CoA'yı **artırıyor** (18032600) → yem↓.
- İnsan BOS'unda endojen fruktoz yüksek (26035307) → bu düğümün insanda da erişilebilir olduğuna dair dolaylı kanıt.

Yeni mekanizma düğümü **mek:malonyl-CoA** grafe eklendi. 18971329 ve 18032600 ledger'da bulunmayan iki yeni kayıt — eksik kayıt listesi büyüyor.

⚠ K12e: ilk iki mekanizma çalışması fare; insan verisi yalnızca BOS ölçümü. **İnsanda aynı protokolde fruktoz+CNS+leptin hâlâ yok** — üçlü hücresi DOLU kalmıyor/değişmiyor, PMID 25941364 tek örnek.

## 3. Graf ve matris v33

| Ölçü | VA96 | VA97 |
|---|---|---|
| Kenar | 215 | **225** (+10) |
| Düğüm | 172 | **176** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **4371.2** > leptin 3644.4 > POMC-AgRP 3527.7 > iddia 2263 **2689.3** > hipotalamus 2274.3. ⚠ iddia 2263 4. sıraya geriledi — yeni kenarlar mekanizma düğümlerine yoğunlaştı; bu, boşluk kaydının öneminin azaldığı anlamına **gelmez**, graf yoğunluğu değişti.

## 4. Dürüst kısıt

- 18032600 yalnızca core abstract ile doğrulandı (tam metin erişilebilir olsa da okunmadı).
- BOS, beyin interstisyel/intraselüler konsantrasyonları için surrogate.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA97 zinciri

VA44–VA96 → **VA97: fruktozun malonyl-CoA'yı düşürdüğü, leptinin ise artırdığı tam metin/core kanıtıyla gösterildi; 2 yeni ledger-eksik kayıt; 225 kenar/176 düğüm; matris v33 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va97_malonyl_kavsagi.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
