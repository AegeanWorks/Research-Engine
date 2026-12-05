# VA175 — Resting-state fMRI düğümü kaynakça çeşitlendi; matris v111

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; olumsuz sonuç, olumlu kadar kayda değer.

## 1. Hedef

Yedinci kural sekizinci kez uygulandı: `mek:RS_fMRI` (10 kenar, **9 farklı kaynak**). Beş kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **41906407** | **İnsan, n=83 çocuk** | rsfMRI; anne pre-gestasyonel BMI ile çocuk frontostriatal (NAcc–frontal) bağlantı ilişkisi |
| **40893427** | **İnsan** | rsfMRI; bağırsak SCFA turnover'ı ile mezolimbik dinlenme bağlantısı **arasında ilişki yok** → olumsuz |
| **42104858** | **İnsan, n=83** | Eşzamanlı PET/MRI; bazal forebrain dinlenme FC'si + FDG glukoz metabolizması (PET düğümüne de bağlandı) |
| **42787490** | Sıçan, n=34 | Dinlenme fMRI interosepsiyon ağı; **tok/aç fazlarında dinamik** değişim, vagus'a bağımlı |
| **42762879** | Derleme | İnsan nörogörüntüleme; resting-state ve zaman dinamikleri (grafte zaten var, RS düğümüne kenar yoktu) |

Sonuç: farklı kaynak sayısı **9 → 14**; 7 kenar eklendi.

## 2. İnsan olumsuz sonucu

40893427, "SCFA → mezolimbik bağlantı" hipotezini **doğrulamadı**. Bu, bağırsak–beyin ekseni iddiası için doğrudan bir karşı kanıt. `EVIDENCE_LINK` olarak eklemek yanlış olurdu; `PARTIAL_MEASUREMENT` olarak kaydedildi (grafartık 27 böyle kenar taşıyor). Bir düğümün kaynak sayısını artırırken iddianın sınırını da çizmek bu serinin tekrar eden dürüst davranışı.

## 3. Tür çeşitliliği

Bu tur, VA174'ün aksine **üç insan birincil** veri ekledi (41906407, 40893427, 42104858) — önceki turun "hepsi hayvan" uyarısı kısmen giderildi. Ayrıca 42787490 ile tok/aç fazlarında dinamik değişim gösteren hayvan verisi, `TEMPORAL_CONTEXT` kenarı olarak eklendi.

## 4. Graf ve matris v111

| Ölçü | VA174 | VA175 |
|---|---|---|
| Kenar | 966 | **973** (+7) |
| Düğüm | 488 | **492** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 56195.3 > iştah 27389.9 > hipotalamus 20887.7 > leptin 19473.0 > POMC-AgRP 13894.4 > inflamasyon 10900.7.

## 5. Dürüst kısıt

- 41906407 anne BMI–çocuk bağlantısı; fruktoz maruziyeti ölçülmedi.
- 42104858 Alzheimer hastaları; metabolik sendrom değil.
- 42787490 anestezi altında sıçan; insan dinlenme ağıyla doğrudan karşılaştırılamaz.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Sekiz uygulamanın sonunda yedinci kuralın gerçek değeri netleşti: **derece ve tip sayısı aynı kalsa bile, bağımsız kaynakların eklenmesi düğümün ne kadar güvenilir olduğunu değiştirir**. Ama bu tur ayrıca gösterdi ki kaynak eklemek her zaman olumlu yönde değil — 40893427 tam tersini söylüyor ve onu da aynı özenle tutuyoruz. "Kaç kaynak?" sorusunun cevabı, "hangi kaynaklar ve ne diyorlar?" sorusunun yerine geçmez.

## 7. VA44 → VA175 zinciri

VA44–VA174 → **VA175: RS_fMRI 9→14 bağımsız kaynağa çıkarıldı (3 insan birincil, 1 insan olumsuz sonuç, 1 hayvan dinamik); 973 kenar/492 düğüm; matris v111**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va175_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
