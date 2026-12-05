# VA91 — Bağırsak leptini/GLUT5 geri besleme döngüsü; matris v27

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Doğrulanan kemirgen mekanizmaları (core abstract)

| PMID | Model | Bulgular | Eksik |
|---|---|---|---|
| **19956534** | Wistar sıçan + AMPKα2−/− fare, izole jejunum | **Fruktoz mide suyuna leptin salgılıyor** (plazma leptin değişmiyor) → lüminal leptin GLUT2/GLUT5'i artırıyor → fruktoz taşıması ve karaciğer lipogenezi artıyor: **pozitif geri besleme döngüsü** | insan yok, CNS yok |
| 20005540 | Wistar sıçan, 6 ay sukroz diyeti | Adiposit leptin salınımı azaldı, deposu arttı; balık yağı normallestirdi | saf fruktoz değil, insan yok, CNS yok |

İkisi de ledger/register'da **0 hit** — eksik kayıt listesi büyüyor. 19956534 özellikle önemli: fruktoz→leptin ilişkisini **periferik bir geri besleme döngüsü** olarak gösteriyor; bu, insan çalışmalarındaki plazma leptin null sonuçlarının neden beyin kolu olmadan yorumlanamayacağına dair mekanistik bir açıklama sunuyor (K12e: yalnızca kemirgen, insana aktarım yok).

## 2. Graf ve matris v27

| Ölçü | VA90 | VA91 |
|---|---|---|
| Kenar | 186 | **192** (+6) |
| Düğüm | 162 | **164** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3567.8** > iddia 2263 3371.1 > POMC-AgRP 3179.2 > leptin 3008.5 > hipotalamus 1975.7. Sıralama korundu; leptin yeni mekanizma kenarlarıyla yükseldi.

Matris **v27** — üçlü satırı iki kemirgen mekanizmasını not ediyor.

## 3. Dürüst kısıt

- İki çalışma da core abstract ile doğrulandı (tam metin okunmadı).
- 19956534'te "leptin" mide suyu/lüminal; plazma leptin değişmedi — bunu sistemik leptin ölçümüyle karıştırmadık.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA91 zinciri

VA44–VA90 → **VA91: bağırsak leptini↔GLUT5 pozitif geri besleme döngüsü ve sukroz-adiposit leptini kemirgen çalışmaları grafe eklendi; 192 kenar/164 düğüm; matris v27 üçlü hücresi DOLU**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va91_bagirsak_leptin.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
