# VA144 — Yeni keşif kuralı: çelişki çiftleri; MRS sinyali çözüldü; matris v80

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; çelişki, veri değil keşif sinyali.

## 1. Yeni kural

Düşük-derece kuralı VA143'te durdu (en seyrek düğüm derecesi 5). VA144'te **çelişki çifti** kuralı tanımlandı: hem pozitif kanıt (`FULLTEXT_VERIFIED`, `EVIDENCE_LINK`, `ANIMAL_MECHANISM`, `REVIEW_LINK`, `TRIAD_EVIDENCE`) hem de absans/hata tipi (`MEASUREMENT_ABSENT`, `NEAR_MISS_PROTOCOL`, `PARTIAL_MEASUREMENT`, `REGISTERED_NO_RESULTS`) taşıyan düğümler taranıyor.

Sonuç: **7 düğüm** — fruktoz (4+/4-), leptin (4+/3-), hipotalamus (4+/2-), iştah (4+/2-), POMC-AgRP (4+/1-), **MRS_BRAIN_FRUCTOZ (3+/1-)**, CBF (2+/1-). Hedef olarak MRS seçildi; çünkü çelişkisi doğrudan bir ölçüm sorunu: VA126'da `PARTIAL_MEASUREMENT` olarak işaretlenmişti.

## 2. Çelişkinin çözümü

**PMID 35385296** (2022): KHK fruktozu F1P'e fosforiliyor; `[2-¹³C]-fruktoz`'u D₂O içinde hiperpolarize ederek **F1P doğrudan algılanabiliyor**.

Bu, VA126'nın "beyin döteryum sinyali vücut metabolizmasından gelebilir" uyarısına bir yanıt: HOD sinyali belirsiz olsa da **KHK'ya özgü F1P sinyali** fruktoz metabolizmasını spesifik olarak gösteriyor. Çelişki kayboldu ama `PARTIAL_MEASUREMENT` kenarı silinmedi — eski uyarı hâlâ geçerli, sadece artık alternatif bir ölçüm yolu var.

Diğer doğrulamalar:
- **PMID 42712815** — anestezi, CO₂ asfiksiyası, perfüzyon ve dekapitasyon metabolomu belirgin değiştiriyor. Bu, serinin **altıncı gizli geçerlilik koşulu** (ROI, zaman, alt-örneklem, sinyal kaynağı, bariyer + numune işleme).
- 42071250 — hiperpolarize `[1-¹³C]` piruvat spektroskopisi ile nöroinflamasyonda erken metabolik değişim.
- 38721871 — karaciğer DMI (sıçan).

## 3. Graf ve matris v80

| Ölçü | VA143 | VA144 |
|---|---|---|
| Kenar | 756 | **764** (+8) |
| Düğüm | 386 | **390** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 36003.3 > leptin 14946.4 > hipotalamus 14414.5 > iştah 12419.3 > POMC-AgRP 10542.6 > iddia2263 6974.6.

## 4. Dürüst kısıt

- 35385296 karaciğer/HCC hücre ve fare modellerinde; **beyin F1P ölçümü bu turda doğrulanmadı** — çözüm bir yöntem önerisi, insan beyin kanıtı değil.
- 42712815 metodolojik uyarı; yeni sonuç üretmiyor, geçerlilik koşulu ekliyor.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Yeni kural verimliydi: düşük-derece kuralının seçemediği bir düğüm, çelişki kuralıyla anında seçildi ve tek bir kayıp çelişki giderildi. Daha da önemlisi, yeni bir gizli geçerlilik koşulu (numune işleme) ortaya çıktı. Yani **çelişkiler sadece giderilecek hatalar değil, yeni keşiflerin giriş noktaları**.

## 6. VA44 → VA144 zinciri

VA44–VA143 → **VA144: çelişki-çifti kuralı tanıtıldı; MRS sinyal kaynağı çözümü (F1P MRS) ve numune işleme geçerlilik koşulu eklendi; 764 kenar/390 düğüm; matris v80**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va144_celiski_kural.py
```

Ledger'a yazmaz; 6 çıktıyı deterministik olarak yeniden üretir.
