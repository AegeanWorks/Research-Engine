# VA318 — ChREBP kaynakça çeşitlendi (7. tur); matris v254

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; kanser null'u, fibroz iltihabı ve insan genetiği karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA317-kanonik-v242.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında **ChREBP** (53 kenar) vardı; hedef ChREBP seçildi (son doğrudan hedef VA299'da 28→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va318.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41975073** (2026, Oncogene) | AOM/DSS fare, ChREBP KO | Kanser oluşumu azaldı, Wnt/β-catenin düştü **ama** DNA hasarı/kolit şiddeti değişmedi. |
| **40117836** (2025, Cytokine) | Bleomisin fare + MRC-5 | ChREBP fibrozda arttı, fibroblast çoğalmasını artırdı; TNF-α/TGF-β1 yüksek. |
| **38668731** (2024, Hepatol Commun) | UKB+Penn biyobank, MLXIPL Gln241His | Düşük trigliserit/ApoB **ama** yüksek SLD riski ve mortalite. |

Sonuç: farklı kaynak **31 → 34**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `ChREBP+knockout+fructose+liver`, `ChREBP+beta cell+not+proliferation`, `MLXIPL+polymorphism+human+metabolic`.
- **41975073** kanser azalmasına karşın DNA hasarı/kolit null'u kaydetti → `MEASUREMENT_ABSENT`.
- **38668731** düşük trigliserite karşın yüksek steatotik karaciğer riski gösterdi → karşı-yön.
- 42356398, 41973151, 41408829, 43024666, 42060612, 42653001, 42119922 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Kanser null'u:** 41975073 ChREBP kaybının etkisini Wnt yolu üzerinden gösterdi ama genotoksisite/iltihap şiddetini değiştirmedi → `MEASUREMENT_ABSENT`.
- **Fibroz:** 40117836 ChREBP'i TNF-α/TGF-β1 ile ilişkili fibroblast proliferasyonuna bağladı → `mek:inflamasyon` köprüsü.
- **İnsan genetiği:** 38668731 MLXIPL varyantının lipid belirteçlerini iyileştirip karaciğer sonlanımını kötüleştirdiğini gösterdi → `mek:DNL` köprüsü; gözlemsel, nedensellik kurmaz.
- **Beşli açık:** fare kanser/fibroz ve insan biyobank; hipotalamus + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (DNA/kolit null'u; düşük TG/yüksek SLD riski) |
| Ö3 — beşli açık | **Tuttu** (merkezi/iştah ölçümü yok) |
| Ö4 — karaciğer/adipoz | **Kısmen tuttu** (karaciğer genetiği, kanser/fibroz; adipoz bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare kanser/fibroz modelleri ve insan biyobank analizi; §A.4 korundu. AOM/DSS ve bleomisin deneysel protokollerdir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v254

| Ölçü | VA317 | VA318 |
|---|---|---|
| Kenar | 2005 | **2014** (+9) |
| Düğüm | 933 | **936** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 165715.8 > iştah 100207.3 > hipotalamus 78120.6 > leptin 44955.1 > inflamasyon 35309.4 > POMC-AgRP 28467.4.

## 8. AIKit iç-işleyiş bulgusu

151 uygulamanın ardından rule 7, ChREBP'i tek bir 'fruktoz-lipogenez transkripsiyon faktörü' anlatısından çıkarıyor: kanserde Wnt üzerinden etki ederken DNA hasarını değiştirmiyor, fibrozda iltihapla ilişkiliyor ve insan varyantı trigliseritleri düşürüp karaciğer riskini artırıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA318 zinciri

VA44–VA317 → **VA318: ChREBP 31→34 kaynağa çıkarıldı (kanser null'u, fibroz/iltihap, insan MLXIPL karşı-yönü; iltihap/DNL köprüleri); 2014 kenar/936 düğüm; matris v254**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va318_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
