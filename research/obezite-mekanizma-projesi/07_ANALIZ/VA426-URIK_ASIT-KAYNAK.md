# VA426 — ürik_asit kaynakça çeşitlendi (115. tur); matris v362

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-9 alt-ajan raporu yeniden doğrulandı; KHK null'u ve sitokin/ürat karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA425-kanonik-v350.csv'den sıfırdan hesaplandı. 49-kaynak katmanında **ürik_asit** kaldı (son doğrudan VA408, 46→49). K13: scratch/k13-va426.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40442934 (2025, Mol Nutr Food Res)** | Sıçan %30 fruktoz 17 hafta | Ürat arttı AMA **KHK aktiflenmedi**; PPP/pürin yolu. |
| **36777082 (2023, J Clin Biochem Nutr)** | 10 insan, fruktoz/sükroz | Ürat arttı AMA sitokin mRNA değişmedi. |
| **38774922 (2024, Gen Physiol Biophys)** | Sıçan %10 fruktoz | Ürat yükselmedi, araçla birlikte **düştü**. |

Sonuç: farklı kaynak **49 → 52**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8058c49ffe7759ZrEekVlRoi) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/kesitsel biyobelirteç/zaten grafikteki adaylar elendi.

## 4. Kopru ve sınırlar
**fruktoz** ve **endojen_fruktoz_yolu** köprüleri; KHK ve **iltihap** null kontrolleri; merkezi ölçüm yok.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (KHK null'u, ürat karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (sıçan/insan).

## 6. Dürüst kısıt
Fruktoz yüklemesi deneyseldir, öneri değil; ürat sindirim/merkezi iştah iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA425 | VA426 |
|---|---|---|
| Kenar | 3361 | **3375** (+14) |
| Düğüm | 1257 | **1260** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
259 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun KHK üzerinden ürettiği atık' anlatısından çıkarıyor: uzun fruktoz pürin sentezini KHK olmadan açıyor, akut doz üratı artırıp sitokinleri değiştirmiyor ve kronik modelde ürat beklenenin tersine düşüyor.

## 9. VA44 → VA426 zinciri
VA44–VA425 → **VA426: ürik_asit 49→52 kaynağa çıkarıldı; 49-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va426_urik_asit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
