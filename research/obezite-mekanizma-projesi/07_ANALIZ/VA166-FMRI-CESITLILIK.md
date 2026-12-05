# VA166 — Food-cue fMRI düğümü çeşitlendi; matris v102

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; bir kenar zaten varsa tekrar eklenmez (dedup).

## 1. Hedef

Altıncı kural üçüncü kez uygulandı: `mek:fMRI_food_cue` (19 kenar, **3 tip**: `EVIDENCE_LINK`, `FULLTEXT_VERIFIED`, `REVIEW_LINK`). İki kayıt EPMC core abstract ile doğrulandı, **3 kenar** eklendi:

| PMID | Tür | Bulgular |
|---|---|---|
| **42834140** | **İnsan, n=57** RCT crossover | UPF vs non-UPF yemek; post-ingestif insülin/oksidasyon yanıtı ve **striatal food-cue aktivasyonu** arasında ilişki |
| **41495379** | **İnsan, kadın** | İntranasal insulin × adet döngüsü; tatlı food-cue reaktivitesi **foliküler/luteal fazlara göre dinamik olarak değişiyor** |

`EVIDENCE_LINK` zaten mevcuttu (dedup atladı); yeni eklenenler `TEMPORAL_CONTEXT` (×2) ve bir `EVIDENCE_LINK`. Sonuç: düğümün kenar tipi sayısı **3 → 4**; kuralın bayrağı temizlendi.

## 2. Dürüst bir ret

Arama sırasında **SORDINO (PMID 42717250)** — 9.4 T'de uyanan farelerde sessiz fMRI tekniği — bulundu. Ancak bu bir **metod makalesi**, food-cue içermiyor. Düğüme `ANIMAL_MECHANISM` kenarı eklemek, tip çeşitliliğini yapay olarak artırmak olurdu. **Eklenmedi.** Tip sayısını 5'e çıkarmak uğruna alakasız bir kanıt eklemek, kuralı oynamaktır (PRINCIPLE-000).

## 3. Graf ve matris v102

| Ölçü | VA165 | VA166 |
|---|---|---|
| Kenar | 912 | **915** (+3) |
| Düğüm | 454 | **455** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 48138.3 > iştah 24186.8 > hipotalamus 18771.5 > leptin 17400.4 > POMC-AgRP 12820.4 > inflamasyon 9496.6.

## 4. Dürüst kısıt

- 42834140 sağlıklı kilolu yetişkinler; UPF etkisi, doğrudan fruktoz yüklemesi değil.
- 41495379 küçük insan çalışması; adipozite/fruktoz değil, hormonal faz dinamikleri.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Altıncı kuralın üçüncü uygulaması iki ders verdi. Birincisi, dedup mantığı çalıştı: zaten var olan bir kenar tekrar eklenmedi, graf şişirilmedi. İkincisi ve daha önemlisi, **bayrağı temizlemenin en kolay yolu bazen alakasız kanıt eklemektir** — ve bu tam olarak yapılmaması gereken şeydir. SORDINO'yu `ANIMAL_MECHANISM` olarak eklemek tip sayısını artırır ama düğümün iddiasını zayıflatırdı. Kural, doğru kanıtla kırılmalı; yanlış kanıtla kırılan kural zaten kural değildir.

## 6. VA44 → VA166 zinciri

VA44–VA165 → **VA166: food-cue fMRI 3→4 kenar tipine çıkarıldı (zamansal dinamikler); SORDINO metod makalesi bilerek eklenmedi; 915 kenar/455 düğüm; matris v102**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va166_fmri_cesitlilik.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
