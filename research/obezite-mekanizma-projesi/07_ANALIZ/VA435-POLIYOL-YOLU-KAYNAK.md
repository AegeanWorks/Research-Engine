# VA435 — poliyol_yolu kaynakça çeşitlendi (124. tur); matris v371

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-10 alt-ajan raporu yeniden doğrulandı;AR karşı-manipülasyonu ve biyokimya/histoloji ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA434-kanonik-v359.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **poliyol_yolu** vardı (son doğrudan VA416, 47→50). K13: scratch/k13-va435.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38283757** (2024, JHEP Rep) | İnsan/fare MASLD-HCC, AKR1B1 | Yüksek fruktozla metabolik yeniden programlama. |
| **42822613** (2027, J Ethnopharmacol) | Diyabetik fare böbreği | AR aşırı ifadesi korumayı **geri döndürdü**. |
| **41358325** (2025, J Diabetes Metab Disord) | Fruktoz/STZ sıçan, AR inhibitörleri | Biyokimya düzeldi AMA histoloji **değişmedi**. |

Sonuç: farklı kaynak **50 → 53**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7f8bc85ffeiDi94Z33aJSTeO) EPMC core taraması; üç PMID yeniden doğrulandı. Böbrek yineleme/in-vitro/docking/derleme adaylar elendi.

## 4. Kopru ve sınırlar
**fruktoz**, **DNL**, **endojen_fruktoz_yolu** ve **iltihap** köprüleri; poliyol akışı hiçbir kayıtta ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-manipülasyon), Ö3 TUTTU (akış yok), Ö4 TUTTU (insan/fare/sıçan).

## 6. Dürüst kısıt
Bitkisel preparat/AR inhibitörleri deneyseldir, öneri değil; periferik ölçüm merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA434 | VA435 |
|---|---|---|
| Kenar | 3475 | **3491** (+16) |
| Düğüm | 1284 | **1287** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
268 uygulamanın ardından rule 7, poliyol_yolu'yu 'sorbitol birikimiyle tanımlanan yol' anlatısından çıkarıyor: AKR1B1 tümör metabolizmasını yeniden programlıyor, AR'nin geri eklenmesi korumayı bozuyor ve inhibitör biyokimyası doku iyileşmesine dönüşmeyebiliyor.

## 9. VA44 → VA435 zinciri
VA44–VA434 → **VA435: poliyol_yolu 50→53 kaynağa çıkarıldı; 50-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va435_poliyol_yolu_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
