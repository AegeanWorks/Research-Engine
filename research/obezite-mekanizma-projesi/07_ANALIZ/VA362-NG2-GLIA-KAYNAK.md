# VA362 — NG2_glia kaynakça çeşitlendi (51. tur); matris v298

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; oligodendrosit sinyalinin faydası, KO koruması ve transkripsiyon null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA361-kanonik-v286.csv dosyasından sıfırdan hesaplandı. 38-kaynak katmanında **NG2_glia** (70 kenar) vardı; hedef NG2_glia seçildi (alfabetik ilk; son doğrudan hedef VA344'te 35→38 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va362.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40812310** (2025, Cell Metab) | Oligodendrosit GIPR KO fare | GIPR sinyali GLP-1R agonistinin beyin erişimini/kilo kaybını **artırdı**; PVH vazopressin nöronları gerekli. |
| **40110018** (2025, World J Psychiatry) | Diyabetik fare, mikroglia Hv1 KO | Oligodendrosit apoptozu/demiyelinasyon ve IL-1/TNF-α **azaldı**; biliş iyileşti. |
| **41639152** (2026, Sci Rep) | App AD fare, NCD vs HFD | Oligodendrosit gen ifadesi **değişmedi**; HFD öğrenmeyi iyileştirdi, astrosit aktivasyonu azaldi. |

Sonuç: farklı kaynak **38 → 41**; 16 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `NG2 glia+obesity+mice+hypothalamus`, `NG2 glia+food intake+leptin+mice`, `OPC+high fat diet+mice+inflammation`; ayrı K5 not-changed/no-effect/increased sorguları.
- **41639152** HFD'ye karşın oligodendrosit transkripsiyonunun değişmediğini ve HFD'nin kötüleştirmediğini verdi → `MEASUREMENT_ABSENT` + karşı-yön.
- **40110018** Hv1 kaybının koruyucu olduğunu gösterdi → karşı-yön.
- **40812310** oligodendrosit sinyalinin kilo kaybını desteklediğini verdi → karşı-yön.
- 39043444, 39325695, 38802591, 41508773, 40774956, 42562142, 42782771 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **GIPR/GLP-1R:** 40812310 oligodendrosit sinyalini PVH vazopressin nöronları üzerinden kilo kaybına bağladı → hipotalamus/iştah/BBB köprüleri.
- **Hv1:** 40110018 mikroglia proton kanalını oligodendrosit apoptozu ve iltihapla ilişkilendirdi → mikroglia/iltihap köprüleri.
- **HFD null:** 41639152 lipid profili ile gen ifadesi arasındaki uyumsuzluğu kaydetti → astrosit/iltihap köprüleri.
- **Beşli açık:** fare GIPR/KO/AD modelleri; fruktoz aynı protokolde yok, insan ölçümü yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (transkripsiyon null'u; KO koruması; sinyal faydası) |
| Ö3 — beşli açık | **Tuttu** (insan/fruktoz ölçümü yok) |
| Ö4 — hayvan merkezi sinir/myelin | **Tuttu** (fare oligodendrosit/myelin modelleri) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu derleme/zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare oligodendrosit/GIPR/Hv1/AD modelleri; §A.4 korundu. GIPR/GLP-1R agonistleri ve Hv1 silinmesi deneysel uygulamalardır, öneri değil; 41639152'nin HFD'de öğrenme iyileştirmesi bağlama özgüdür. Ledger'a yazılmadı.

## 7. Graf ve matris v298

| Ölçü | VA361 | VA362 |
|---|---|---|
| Kenar | 2525 | **2541** (+16) |
| Düğüm | 1065 | **1068** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 209684.5 > iştah 134476.7 > hipotalamus 101337.1 > leptin 51711.5 > inflamasyon 50859.1 > CBF 37212.5.

## 8. AIKit iç-işleyiş bulgusu

195 uygulamanın ardından rule 7, NG2_glia'yı tek bir 'hasarlı miyelin öncüsü' anlatısından çıkarıyor: oligodendrosit GIPR sinyali ilaç etkisini taşıyor, Hv1 kaybı miyelini koruyor ve HFD lipid profilini değiştirirken oligodendrosit transkripsiyonunu değiştirmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA362 zinciri

VA44–VA361 → **VA362: NG2_glia 38→41 kaynağa çıkarıldı (GIPR kilo kaybı, Hv1 KO koruması, HFD transkripsiyon null'u; hipotalamus/iştah/BBB/mikroglia/iltihap köprüleri); 2541 kenar/1068 düğüm; matris v298**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va362_ng2_glia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
