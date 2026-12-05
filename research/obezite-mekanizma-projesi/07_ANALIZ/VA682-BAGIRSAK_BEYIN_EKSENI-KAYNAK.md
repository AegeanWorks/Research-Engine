# VA682 - bagirsak_beyin_ekseni kaynakca cesitlendi (371. tur); matris v618

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-52 alt-ajan raporu yeniden dogrulandi; HPA baskilanmasi karsi-yon olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA681-kanonik-v606.csv'den sifirdan hesaplandi. bagirsak_beyin_ekseni 96-kaynak katmanindaydi. K13: scratch/k13-va682.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41837300 (2026, J Agric Food Chem)** | Teasinensin | Akkermansia ve kreatin relesi. |
| **41517237 (2026, Foods)** | HSHFHFD | Mikrobiyota ve beyin iltihabi. |
| **42627161 (2026, Microbiol Spectr)** | HPA | CRH **baskilandi**, iltihap artti. |

Sonuç: farklı kaynak **96 → 99**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd462324fffeWPLFIFCADkSorW) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki fruktoz/iltihap, bir hipotalamus/iltihap koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/sican).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; GLP-1 dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA681 | VA682 |
|---|---|---|
| Kenar | 6602 | **6617** (+15) |
| Düğüm | 2025 | **2028** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
516 uygulamanin ardindan rule 7, bagirsak-beyin eksenini 'stres eksenini uyaran yol' anlatisindan cikariyor: disbilyoz HPA'yı baskiliyor ve hasari artiriyor, diger kayitlarda metabolit relesi ve fruktozlu diyet iltihabi birlestiriyor.

## 9. VA44 → VA682 zinciri
VA44-VA681 -> VA682: bagirsak_beyin_ekseni kaynaga cikarildi; 96-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va682.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
