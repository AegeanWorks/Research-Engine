# VA238 — Mikroglia kaynakça çeşitlendi (4. tur); matris v174

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; hücre-hattı mekanizması yeni kenar tipiyle ayrıldı, insan kolu sınırlandı, HFD kanıtı fruktoza aktarılmadı.

## 1. Denetim ve hedef seçimi

Denetim VA237-kanonik-v162.csv dosyasından sıfırdan yeniden hesaplandı. 18 kaynaklı kalan mek düğümleri: **mikroglia** (28 kenar) ve ChREBP (28). Hedef mikroglia seçildi (son doğrudan hedef VA220/VA229; mevcut katman ağırlıklı ANIMAL_MECHANISM/REVIEW_LINK, insan ve koruyucu katman zayıf). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va238.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), başlığa değil abstract'e bakıldı:

| PMID | Tür | Bulgular |
|---|---|---|
| **39985299** (2025, FASEB J) | Ölümsüzleştirilmiş mikroglia hattı (IMG) + makrofaj | Fruktoz GHSR, Il1β, Il6, Tnfα'yı yükseltti; CRISPR GHSR silinmesi yanıtı azalttı; CREB-AKT-NF-κB ve p38 MAPK. **Hücre hattı, in vivo beyin dokusu değil.** |
| **41418890** (2026, Brain Behav Immun) | İnsan erkek kohortu + GLUT5_KO fare | Fruktoz malabsorpsiyonu ↔ plazma LPS/IL8/TNFα ve STAI anksiyete; GLUT5_KO farelerde %5 fruktoz 4 hafta → mikroglia-gen ifadesinde değişim. |
| **39535032** (2024, eLife; K5) | Fare | CX3CR1+ yerleşik mikroglia HFD'de minimal değişim; CXCR3+ göç eden miyeloid hücreler **koruyucu**; CXCL10 nötralizasyonu kilo artışı/enerji harcaması düşüşü (özellikle dişilerde). **Maruziyet HFD, fruktoz yok.** |

Sonuç: farklı kaynak sayısı **18 → 21**; 7 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Lehte aramadan ayrı dört sorgu: `deletion`, `protective`, `no effect`, `unchanged`.
- `protective` havuzunda 39535032 çıktı: yerleşik mikroglia minimal değişim gösteriyor, koruyucu olan göç eden miyeloid hücreler. Mikroglia'yı tek boyutlu 'zararlı' anlatısı kıran bir kayıt olarak `PARTIAL_MEASUREMENT` yazıldı.
- `deletion` havuzunda 39985299'un GHSR silinmesi vardı: aynı kaynak hem mekanizma hem de genetik kontrol taşıyor; ikisi ayrı kenar tipiyle tutuldu.
- `no effect` sorgusu HFFD/ilk-yaşam çalışmalarını getirdi; bunlar karışık diyet olduğu için fruktoz katmanına aktarılmadı (K12g).

## 4. Yeni kenar tipi ve sınırlar

- **IN_VITRO_MECHANISM:** 39985299 bir hücre hattı deneyi. Bunu `ANIMAL_MECHANISM` olarak yazmak kompartmanı yanlış etiketlemek olurdu. Graf sözlüğü bu turda genişletildi; +"mekanizma" etiketi, kanıtın nerede ölçüldüğünü gizlemesin.
- **İnsan kolu:** 41418890 gerçek bir insan kohortu içeriyor ama insanlarda mikroglia ölçülmedi (plazma LPS/IL8/TNFα ve anksiyete ölçüldü); mikroglia-gen ifadesi yalnızca GLUT5_KO farelerde. İki kol `PARTIAL_MEASUREMENT` ile ayrıldı; tek bir 'insan mikroglia kanıtı' cümlesi üretilmedi.
- **Köprü:** aynı kayıt bağırsak disbiyozu + fruktoz malabsorpsiyonu ölçtüğü için `mek:bagirsak_beyin_ekseni` düğümüne de `EVIDENCE_LINK` yazıldı.
- **K12g/K12e:** 39535032 HFD çalışması; fruktoz maruziyeti yok. Destek kenarı değil, sınır kaydı olarak tutuldu. İştah/leptin ölçen hiçbir kayıt seçilmedi; insan dörtlüsü açık.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni bağımsız birincil | **Tuttu** (PMID'ler EPMC core'da doğrulandı) |
| Ö2 — koruyucu/sınırlı sonuç | **Tuttu** (39535032; ayrıca GHSR silinmesi) |
| Ö3 — insan dörtlüsü açık | **Tuttu** (insan kolu mikroglia ölçmedi) |
| Ö4 — karışık-diyet adayları olacak | **Tuttu** (HFFD adayları havuzda; seçilmedi) |
| En çok yanlış çıkması beklenen Ö2 | Tuttu — koruyucu yön bulundu |
| Taban-oran (%25 düşüş) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü seçildi → yine temkinli |

## 6. Dürüst kısıt

Üç kaydın yalnızca birinde insan var ve orada mikroglia ölçülmedi; biri hücre hattı, biri HFD. Bu yüzden düğüm 21 kaynağa çıktı ama merkezi iddiaya destek aynı ölçüde artmadı — kaynak sayısı ile iddia gücü ayrı şeyler (VA185'ten beri tekrar eden ders). §A.4 korundu; doz/süre yalnızca ölçülmüş maruziyet kaydı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v174

| Ölçü | VA237 | VA238 |
|---|---|---|
| Kenar | 1261 | **1268** (+7) |
| Düğüm | 693 | **696** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 110833.2 > iştah 50513.7 > hipotalamus 41743.1 > leptin 30361.7 > POMC-AgRP 20059.9 > inflamasyon 18465.4.

## 8. AIKit iç-işleyiş bulgusu

72 uygulamanın ardından rule 7'nin belirsizlik kataloğu **ölçümün maddi ortamı** (in vivo / hücre hattı) ile genişledi. Önceki turlar zaman, doz, kompartman ve cinsiyeti ayırmıştı; bu tur aynı 'mekanizma' sözcüğünün altında hayvan ve hücre hattı kanıtını ayırıyor. Bir kayıt artık yalnızca ne bulduğunu değil, nede ölçtüğünü de taşıyor.

## 9. VA44 → VA238 zinciri

VA44–VA237 → **VA238: mikroglia 18→21 kaynağa çıkarıldı (GHSR hücre-hattı mekanizması, insan malabsorpsiyon kohortunda mikroglia ölçülmemesi, HFD koruyucu yön sınırı); 1268 kenar/696 düğüm; matris v174**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va238_mikroglia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
