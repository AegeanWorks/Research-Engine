# VA379 — NG2_glia kaynakça çeşitlendi (68. tur); matris v315

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; miyelin destekleyici etkisi, prolifeasyon null'u ve mikroglia null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA378-kanonik-v303.csv dosyasından sıfırdan hesaplandı. 41-kaynak katmanında **NG2_glia** (79 kenar) vardı; hedef NG2_glia seçildi (alfabetik ilk; son doğrudan hedef VA362'de 38→41 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va379.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41496652** (2026, Glia) | Fare/zebrafish, miyelin içe alma | Miyelin OPC soy ilerlemesini **arttırdı**, kolesterol/yağ asidi sentezi ve lipid damlacıkları. |
| **42329180** (2026, CNS Neurosci Ther) | GDF11, OPC kültürü/cuprizone/EAE | Farklılaşmayı artırdı AMA proliferasyonu/aktif demiyelinasyonu **etkilemedi**. |
| **42426932** (2026, Acta Neuropathol Commun) | CSF1R inhibisyonu, PLP1c modeli | Mikroglia azaldı AMA lezyon iyileşmesi **değişmedi**. |

Sonuç: farklı kaynak **41 → 44**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `NG2 glia+obesity+myelin+hypothalamus`, `OPC+HFD+mice+gliosis`, `NG2 glia+remyelination+mice`; K5 no-effect/not-required/no-difference sorguları.
- **41496652** miyelin enkazının inhibitör değil destekleyici olduğunu verdi → karşı-yön.
- **42329180** proliferasyon ve aktif demiyelinasyon null'larını kaydetti → `MEASUREMENT_ABSENT`.
- **42426932** mikroglia azalmasına karşın iyileşmenin değişmediğini gösterdi → `MEASUREMENT_ABSENT`.
- 41957643, 42936164, 39325695, 40774956, 42522778, 42493540 zaten grafikte; derlemeler/önbaskılar elendi.

## 4. Kopru ve sınırlar

- **Lipid:** 41496652 miyelin alımını kolesterol/yağ asidi sentezi ve lipid damlacıklarına bağladı → DNL/mikroglia köprüleri.
- **GDF11:** 42329180 dolaşımdaki faktörün farklılaşmayı artırdığını, aktif hasarı etkilemediğini verdi → iltihap köprüsü.
- **Mikroglia:** 42426932 CSF1R inhibisyonunun iyileşmeyi değiştirmediğini kaydetti → mikroglia köprüsü + null.
- **Beşli açık:** insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (miyelin karşı-yönü; iki null) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — hayvan merkezi sinir/myelin | **Tuttu** (fare/zebrafish) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare ve zebrafish miyelin modelleri; §A.4 korundu. GDF11 ve CSF1R inhibisyonu deneysel uygulamalardır, öneri değil; miyelin enkazının destekleyici etkisi patolojik olmayan bağlamda gösterildi. Ledger'a yazılmadı.

## 7. Graf ve matris v315

| Ölçü | VA378 | VA379 |
|---|---|---|
| Kenar | 2745 | **2759** (+14) |
| Düğüm | 1116 | **1119** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 228906.1 > iştah 148748.0 > hipotalamus 108042.2 > inflamasyon 55929.5 > leptin 53745.0 > CBF 40017.9.

## 8. AIKit iç-işleyiş bulgusu

212 uygulamanın ardından rule 7, NG2_glia'yı tek bir 'miyelin onarım hücresi' anlatısından çıkarıyor: miyelin enkazı OPC'leri besliyor, GDF11 farklılaşmayı artırıp proliferasyonu etkilemiyor ve mikroglia azaltmak lezyon iyileşmesini değiştirmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA379 zinciri

VA44–VA378 → **VA379: NG2_glia 41→44 kaynağa çıkarıldı (miyelin karşı-yönü, GDF11 null'ları, mikroglia null'u; DNL/iltihap/mikroglia köprüleri); 2759 kenar/1119 düğüm; matris v315**. 41-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va379_ng2_glia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
