# VA422 — CVO kaynakça çeşitlendi (111. tur); matris v358

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-8 alt-ajan raporu yeniden doğrulandı; NPY'nin karşı-yön elektriksel etkisi ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA421-kanonik-v346.csv'den sıfırdan hesaplandı. 49-kaynak katmanında **CVO** vardı (son köprü VA413, 47→49). K13: scratch/k13-va422.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40731077 (2025, Hypertens Res)** | 5/6 nefrektomi + SFO | SFO Anjiyotensin II tuz iştahını artırdı, blokaj azalttı. |
| **40308261 (2025, Curr Res Neurobiol)** | SFO NPY patch-clamp | NPY hücrelerin %26'sını hiperpolarize, %16'sını depolarize etti. |
| **39893636 (2025, Cell Rep)** | OVLT glutamaterjik + PVN | Susamlik koklamasını sürdü, PVN terminali manipüle edildi. |

Sonuç: farklı kaynak **49 → 52**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd815cfc1ffeKRZZu5D1ackbZ0) EPMC core taraması; üç PMID yeniden doğrulandı. Zayıf uç noktalı/derleme adaylar elendi.

## 4. Kopru ve sınırlar
**iştah/susamlik** ve **hipotalamus** (PVN terminali) köprüleri; CVO'lar BBB dışında, leptin/tanycit ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (NPY karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare CVO).

## 6. Dürüst kısıt
ICV antagonist ve optogenetik deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA421 | VA422 |
|---|---|---|
| Kenar | 3303 | **3315** (+12) |
| Düğüm | 1245 | **1248** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
255 uygulamanın ardından rule 7, CVO'yu 'tek bir iştah kapısı' anlatısından çıkarıyor: aynı SFO'da NPY zıt yönlerde çalışıyor, tuz iştahı Anjiyotensin II'ye bağlı ve OVLT susamlik devresi hipotalamik PVN terminallerine dayanıyor.

## 9. VA44 → VA422 zinciri
VA44–VA421 → **VA422: CVO 49→52 kaynağa çıkarıldı; 49-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va422_cvo_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
