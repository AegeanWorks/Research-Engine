# TRIAD_EVIDENCE; rule 7 application 573: ürik_asit 108 -> 111 sources; 23872500 urate rose without fructose specific hepatic fat; 16234313 fructose specific urate - VA747 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA747 - ürik_asit kaynakca cesitlendi (419. tur); matris v683

## 1. Denetim ve hedef seçimi
Denetim VA746-kanonik-v671.csv'den sifirdan hesaplandi. ürik_asit 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va747.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **16234313 (2006, AJP Renal)** | Allopurinol | Fruktoz özgü **urat**. |
| **26639394 (2016, J Hepatol)** | Fare + HepG2/L02 | NLRP3 baskılanmasıyla yağ birikimi ve insülin sinyalindeki düzelme **hücre hatlarında**; allopurinol NLRP3 aktivasyonunu YHYD fare modelinde baskıladı (özet). |
| **23872500 (2013, Gastroenterology)** | RCT | Hiper­kalorik dönemde karaciğer TAG için gruplar arası fark **istatistiksel olarak anlamlı değil** (p=0,73); eşdeğerlik kanıtlanmış değil. |

Sonuç: farklı kaynak **108 → 111**; düzeltme sonrası 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32b2081ffebr48PqiI9i512L) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki fruktoz, bir iltihap koprusu; DNL/KHK koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan ve RCT deneyseldir, öneri değildir; 16234313 grafiğe yeni eklendi. 23872500 serum ürik asidi ölçtü: ürik asit düğümüne yanlış bağlanan MEASUREMENT_ABSENT kenarı kaldırıldı. Özet leptin veya hipotalamus ölçümü bildirmiyor; bu, tam metinde ölçülmediğinin tek başına kanıtı değildir. İnsan sonucu karaciğer TAG açısından eşdeğerlik göstermez.

## 7. Graf ve matris
| Ölçü | VA746 | VA747 |
|---|---|---|
| Kenar | 7325 | **7333** (+8) |
| Düğüm | 2220 | **2223** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 16234313/23872500 -> fructose; 26639394 -> inflammation

## 9. VA44 → VA747 zinciri
VA44-VA746 -> VA747: ürik_asit kaynaga cikarildi; 108-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va747-duzeltilmis.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).

## 11. Düzeltme — kaynak ve kenar anlamı

[PMID 23872500](https://pubmed.ncbi.nlm.nih.gov/23872500/): 32 merkezi fazla kilolu erkek; izokalorik dönemde serum ürik asit değişimi fruktozda +22 ± 52, glukozda −23 ± 25 µmol/L (p<0,01). Hiperkalorik dönemde karaciğer TAG farkı anlamlı değildi (p=0,73); bu, eşdeğerlik testi değildir. Kaynağın ürik asit ölçümü bulunduğundan, o düğümdeki `MEASUREMENT_ABSENT` kenarı kaldırıldı; `PARTIAL_MEASUREMENT` korundu. Önceki sürüm Git geçmişindedir.

[PMID 16234313](https://pubmed.ncbi.nlm.nih.gov/16234313/): özet allopurinol ile kilo artışının **önlenmesini** bildirir; kilo artışının geri çevrildiği iddiası özete dayanarak kurulamaz.
