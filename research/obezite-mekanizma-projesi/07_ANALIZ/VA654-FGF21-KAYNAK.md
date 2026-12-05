# VA654 - FGF21 kaynakca cesitlendi (345. tur); matris v590

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-47 alt-ajan raporu yeniden dogrulandi; kismi nötralizasyon ve DNL null'u ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA653-kanonik-v578.csv'den sifirdan hesaplandi. FGF21 92-kaynak katmanindaydi. K13: scratch/k13-va654.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38750219 (2024, Hypertens Res)** | Fruktoz + su | FGF21 artti, su **baskiladi**. |
| **35363898 (2023, Hepatology)** | SBK1 | Nur77/FGF21 steatozu azaltti. |
| **39542224 (2025, BBA Mol Basis)** | G12 | Antikor kismi, DNL **null**. |

Sonuç: farklı kaynak **92 → 95**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd512d45cffe5j6u3Lxvt8EIXa) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki fruktoz, iki DNL koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Diyet ve genetik müdahale deneyseldir, oneri degildir; fruktoz yuku akut olcumdur. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA653 | VA654 |
|---|---|---|
| Kenar | 6286 | **6298** (+12) |
| Düğüm | 1941 | **1944** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
488 uygulamanin ardindan rule 7, FGF21'i 'tek koruyucu araci' anlatisindan cikariyor: fruktoz onu yükseltiyor ama su baskiliyor, SBK1 onu indükliyor ve G12 faydasi antikora kismen direniyor.

## 9. VA44 → VA654 zinciri
VA44-VA653 -> VA654: FGF21 kaynaga cikarildi; 92-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va654.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
