# VA697 - bagirsak_beyin_ekseni kaynakca cesitlendi (387. tur); matris v633

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-55 alt-ajan raporu yeniden dogrulandi; FMT null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA696-kanonik-v621.csv'den sifirdan hesaplandi. bagirsak_beyin_ekseni 99-kaynak katmanindaydi. K13: scratch/k13-va697.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40456821 (2025, Sci Rep)** | Vagus taVNS | Orexin devresi, yeme **azaldi**. |
| **41817170 (2026, J Neurochem)** | FMT | Kilo ve koku **null**. |
| **43061587 (2026, Front Nutr)** | Hericium | Bariyer ve bellek **kismen** düzeldi. |

Sonuç: farklı kaynak **99 → 102**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3f273ddffeVKrl1Y5XSU0X32) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Hipotalamus ve iltihap koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; GLP-1 dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA696 | VA697 |
|---|---|---|
| Kenar | 6781 | **6789** (+8) |
| Düğüm | 2070 | **2073** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
531 uygulamanin ardindan rule 7, bagirsak-beyin eksenini 'mikrobiyota transferi yeterli' anlatisindan cikariyor: vagus uyariyi orexin devresine tasiyor, sadece disbilyoz yetmiyor ve polisakkarit kismi onarim sagliyor.

## 9. VA44 → VA697 zinciri
VA44-VA696 -> VA697: bagirsak_beyin_ekseni kaynaga cikarildi; 99-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va697.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
