# VA88 — İkinci bağımsız alıntı evreni; matris v24

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Yeni kanıt akışının alıntı mahallesi

VA87'de **leptin** çalışmasının ( PMID 15181085) ~500 alıntısı taranmıştı. Bu tur **insan beyni fruktoz üretimi** çalışmasının (PMID 28239653 / DOI 10.1172/jci.insight.90508) alıntı mahallesi tarandı — tamamen bağımsız bir evren:

- Semantic Scholar: **89 eser**, özet düzeyinde.
- Europe PMC: **82 eser** (ayrı sayım, bireysel okunmadı).
- Leptin geçen **3 kayıt**: 40186919 (fare), 37907746 (fare, ledger'da zaten var), 37846155 (hipotez derlemesi).
- **Yeni insan üçlüsü: 0.**

Yani iki bağımsız alıntı evreni de aynı sonucu veriyor: erişilebilir literatürde ikinci bir insan fruktoz+CNS+leptin protokolü yok. (OpenAlex 136 kaydı hâlâ NON_ANSWER.)

## 2. Eklenen düğümler

**PMID 40186919** (Yu et al., BBRC 2025) — ledger'da **yok**, core abstract ile doğrulandı:
- **LepR-Cre;Khk(fl/fl)** fare modeli: leptin reseptörü eksplayan nöronlarda KHK geni silindi.
- **Negatif sonuç:** vücut ağırlığı, kan glukozu, fruktoz tercihi ve enerji harcaması değişmedi → *KHK, LepR-nöronlarında fruktoz tercihi/enerji dengesi için gerekli değil*.
- Bu, hipotalamus×leptin×fruktoz mekanizmasının **doğrudan bir fare testi** ve sonucu null. `ANIMAL_MECHANISM` olarak `mek:leptin` ve `mek:fruktoz`'a bağlandı; insana aktarım yok (K12e).

**PMID 37846155** fruktoz hayatta kalma hipotezi derlemesi → `REVIEW_LINK`.

## 3. Graf ve matris v24

| Ölçü | VA87 | VA88 |
|---|---|---|
| Kenar | 171 | **174** (+3) |
| Düğüm | 156 | **158** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: **`mek:fruktoz` 3288.6 ilk sıraya çıktı**, iddia 2263 3221.6, POMC-AgRP 3023.2, leptin 2719.5. ⚠ Bu, fruktozun "kanıt olarak güçlendiği" anlamına gelmez — yeni negatif fare düğümünün iki kenarı doğrudan fruktoz ve leptine gidiyor; merkezîlik bağlantı yoğunluğundan doğuyor.

Matris **v24** — üçlü satırı iki bağımsız alıntı evreninin tarandığını not ediyor.

## 4. Dürüst kısıt

- EPMC'nin 82 kaydı bireysel okunmadı; SS'nin 89 kaydı özet düzeyinde.
- 40186919 core abstract ile doğrulandı (tam metin subscription); sonuç "null" olarak kaydedildi, pozitif mekanizma kanıtı değil.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA88 zinciri

VA44–VA87 → **VA88: insan beyni fruktoz çalışmasının bağımsız alıntı evreni tarandı (SS 89 / EPMC 82), üçlü yok; LepR-nöron KHK knockout fare çalışması negatif sonuçla eklendi; 174 kenar/158 düğüm, fruktoz 1. merkez; matris v24 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va88_beyin_komsu.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
