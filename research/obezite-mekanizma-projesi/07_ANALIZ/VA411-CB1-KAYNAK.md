# VA411 — CB1 kaynakça çeşitlendi (100. tur); matris v347

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-6 alt-ajan raporu yeniden doğrulandı; kompartman ayrışması ve öğrenme null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA410-kanonik-v335.csv'den sıfırdan hesaplandı. 47-kaynak katmanında **CB1** vardı (son doğrudan VA397, 44→47). K13: scratch/k13-va411.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33138155** (2020, Medicina) | Fruktoz/tuz MetS sıçan | Periferik + merkezi CB1 antagonisti IR'yi azalttı. |
| **38401691** (2024, J Nutr Biochem, RCT) | Obezite, 12 hafta | DAGL-α arttı, AEA/2-AG değişmedi; CB1 ölçülmedi. |
| **18407342** (2008, Pharmacol Biochem Behav) | Fruktoz koşullu tercih | AM251 ifadeyi azalttı, **öğrenmeyi etkilemedi**. |

Sonuç: farklı kaynak **47 → 50**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd82e5076ffecSvvxiEO8wiq1D) EPMC core taraması; üç PMID yeniden doğrulandı. Çift ligand/CB2/mesane/spekülatif adaylar elendi.

## 4. Kopru ve sınırlar
33138155 **fruktoz** ve **iltihap**, 18407342 **iştah/fruktoz** köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (DAGL-α karşı-yönü, öğrenme null'u), Ö3 TUTTU, Ö4 TUTTU (sıçan/insan RCT).

## 6. Dürüst kısıt
Antagonistler deneyseldir, öneri değil; insan RCT'sinde CB1 doğrudan ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris v347
| Ölçü | VA410 | VA411 |
|---|---|---|
| Kenar | 3162 | **3175** (+13) |
| Düğüm | 1212 | **1215** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
244 uygulamanın ardından rule 7, CB1'i 'tek merkezi iştah reseptörü' anlatısından çıkarıyor: periferik ve merkezi blokaj benzer metabolik fayda veriyor, diyet kalitesi dolaşımdaki ligandları değiştirmeden doku enzimini artırıyor ve CB1 yalnızca öğrenilmiş tercihin ifadesini yönetiyor.

## 9. VA44 → VA411 zinciri
VA44–VA410 → **VA411: CB1 47→50 kaynağa çıkarıldı; 3175 kenar/1215 düğüm; matris v347**; 47-kaynak katmanında 5 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va411_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
