# VA328 — poliyol_yolu kaynakça çeşitlendi (17. tur); matris v264

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; fibroz DNL ekseni, tek-hasta ilaç kanıtı ve çok hedefli inhibitör ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA327-kanonik-v252.csv dosyasından sıfırdan hesaplandı. 32-kaynak katmanında yalnızca **poliyol_yolu** (53 kenar) kaldı; hedef poliyol_yolu seçildi (son doğrudan hedef VA309'da 29→32 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va328.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41380895** (2026, Int J Biol Macromol) | İnsan IPF serumu + fare/sıçan bleomisin | AR aktivitesi fibroz skoruyla korele; AR knockdown M2/fibrozu azalttı; ERK-MYC→FASN/ACC1; epalrestat iyilestirdi. |
| **41089670** (2025, JIMD Rep) | Tek PMM2-CDG hastası, 36 ay govorestat | Sorbitol doz bağımlı normale döndü, transaminaz/klotting/NPCRS iyilesti; **tek hasta, kontrol yok**, birincil sonuç güvenlik. |
| **42644122** (2026, RSC Adv) | Sıçan STZ diyabet, çift inhibitör | Glisemi, kilo, lipid ve karaciğer belirteçleri iyilesti; çok hedefli bileşikler. |

Sonuç: farklı kaynak **32 → 35**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `aldose reductase+sorbitol+diabetic+knockout`, `polyol pathway+fructose+liver+mice`, `aldose reductase inhibitor+not+neuropathy+clinical`.
- **41089670** tek hasta, kontrolsuz ve birincil sonucu güvenlik olan bir expanded-access raporuydu → `MEASUREMENT_ABSENT`.
- **41380895** AR aktivitesi fibrozla koreleyip inhibisyonun koruyucu olduğunu gösterdi → mekanistik yön.
- **42644122** çok hedefli bileşiklerde mekanizmanın izole edilmediğini gösterdi → `PARTIAL_MEASUREMENT`.
- 40837338, 41154825, 41998215, 42480131, 43016920, 42910225, 42653001, 39891559 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Fibroz–DNL:** 41380895 aldoz redüktazı ERK-MYC üzerinden FASN/ACC1 de novo yağ asidi sentezine bağladı → `mek:DNL` köprüsü; epalrestat deneyseldir.
- **Tek hasta:** 41089670 sorbitol düşüşünü gösterdi ama kontrol grubu yok → `MEASUREMENT_ABSENT`; güvenlik birincil sonuç.
- **Çift inhibitör:** 42644122 glisemi/lipid iyileşmesi verdi ama hedef ayrımı yok → `PARTIAL_MEASUREMENT`.
- **Beşli açık:** akciğer serumu, tek CDG hastası ve sıçan diyabeti; hipotalamus + poliyol_yolu + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (tek hasta/kontrolsuz; çok hedefli belirsizlik) |
| Ö3 — beşli açık | **Tuttu** (merkezi/fruktoz ölçümü yok) |
| Ö4 — böbrek/sinir/lens/karaciğer | **Kısmen tuttu** (akciğer fibroz, CDG, sıçan diyabet; lens/böbrek bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan serum/tek vaka ve sıçan/fare modelleri; §A.4 korundu. Epalrestat, govorestat ve sentetik inhibitörler deneysel/expanded-access uygulamalardır, öneri değil; vaka raporu nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v264

| Ölçü | VA327 | VA328 |
|---|---|---|
| Kenar | 2114 | **2124** (+10) |
| Düğüm | 963 | **966** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 173674.2 > iştah 109493.5 > hipotalamus 82698.5 > leptin 47170.9 > inflamasyon 37527.6 > POMC-AgRP 29712.9.

## 8. AIKit iç-işleyiş bulgusu

161 uygulamanın ardından rule 7, poliyol_yolu'yu tek bir 'sorbitol birikimi = hasar' anlatısından çıkarıyor: aldoz redüktaz de novo lipogenezi sürükleyerek fibrozu yönlendiriyor, tek hastada sorbitol normalize olurken kontrol yok ve çift inhibitörler hedefi izole etmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA328 zinciri

VA44–VA327 → **VA328: poliyol_yolu 32→35 kaynağa çıkarıldı (fibroz ERK-MYC/DNL, tek-hasta AR inhibitörü, çift inhibitör; DNL köprüsü); 2124 kenar/966 düğüm; matris v264**. 32-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va328_poliyol_yolu_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
