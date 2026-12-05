# VA90 — Bir insan fruktoz+leptin çalışması daha; matris v26

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Doğrulanan adaylar (core abstract)

| PMID | Tasarım | Ölçülen | Eksik |
|---|---|---|---|
| **23746558** | 12 erkek, çift-kör crossover, %30 kalori fruktoz/glukoz öğün, 7 h | glukoz, insulin, **plazma leptin**, trigliserit, dolaylı kalorimetri — **leptin farkı yok** | CNS yok, iştah VAS yok |
| 27099245 | 27 kişi, fruktoz/sukroz/sukraloz muffin, 4 h | glukoz, insulin, trigliserit | leptin yok, CNS yok, iştah yok |

İkisi de ledger/register'da **0 hit**. 23746558, VA69/VA89'dan sonra **insan fruktoz+leptin ölçümü olan üçüncü bağımsız protokol** — ama yine beyin kolu yok.

## 2. Graf ve matris v26

| Ölçü | VA89 | VA90 |
|---|---|---|
| Kenar | 180 | **186** (+6) |
| Düğüm | 160 | **162** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3453.4** > iddia 2263 3369.7 > POMC-AgRP 3127.2 > leptin 2903.8 > hipotalamus 1901.6. Sıralama korundu.

Matris **v26** — üçlü satırı 23746558'i not ediyor.

## 3. Dürüst kısıt

- İki çalışma da core abstract ile doğrulandı (tam metin okunmadı).
- 23746558'de leptin ölçüldü ama null sonuç — pozitif kanıt değil.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA90 zinciri

VA44–VA89 → **VA90: üçüncü insan fruktoz+leptin protokolü (23746558) ve bir absence kaydı (27099245) eklendi; 186 kenar/162 düğüm; matris v26 üçlü hücresi DOLU ve tek çalışmaya dayanıyor**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va90_fruktoz_leptin2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
