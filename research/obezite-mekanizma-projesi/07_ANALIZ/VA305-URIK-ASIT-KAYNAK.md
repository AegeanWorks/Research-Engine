# VA305 — Ürik asit kaynakça çeşitlendi (7. tur); matris v241

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; diyet-null'u, hedef–sonlanım-null'u ve tedavi karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA304-kanonik-v229.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanının **son düğümü ürik_asit** (42 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA292'de 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va305.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42743064** (2026, Diabetes Care) | n=102 erkek, diyet RCT | Üç kalori kısıtlı diyet ~%9.3 kilo kaybettirdi **ama** serum urat düşüşleri diyetler arasında fark etmedi (P=0.48); hafta 1 urat yükselmesi/gut atığı. |
| **42232530** (2026, J Endocr Soc) | n=49 CKD, çift kör RCT | Allopurinol urati **%43 düşürdü** ama CKD-MBD biyobelirteçlerinin **hiçbiri** değişmedi. |
| **42740985** (2026, Front Endocrinol) | n=2906 eşleştirilmiş kohort | Ürat düşürücü tedavi kardiyometabolik riski **artırdı** (HR 1.18) ve ölümü (HR 1.52). |

Sonuç: farklı kaynak **28 → 31**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `uric acid+obesity+randomized`, `urate+metabolic syndrome+not associated`, `hyperuricemia+kidney+allopurinol+trial`.
- **42743064** diyetler arası urat farkı olmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **42232530** urat düşmesine karşın CKD-MBD belirteçlerinin değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **42740985** ürat düşürücü tedavinin riski artırdığını gösterdi → karşı-yön.
- 43016920, 42688589, 42930531, 42834140 zaten grafikte; derlemeler/baskı öncesi kayıtlar elendi.

## 4. Kopru ve sınırlar

- **Diyet null'u:** 42743064 üç diyetin benzer kilo kaybı ve benzer urat düşüşü verdiğini gösterdi → diyet tipi iddiası desteklenmedi; erken urat instabilitesi ayrı kayıt.
- **Hedef–sonlanım ayrışması:** 42232530 güçlü ürat düşüşüne karşın mineral metabolizması belirteçlerinin değişmediğini kaydetti → 'üratı düşürünce downstream düzelir' anlatısı kırıldı.
- **Karşı-yön:** 42740985 ürat düşürücü tedaviyi daha yüksek kardiyometabolik risk/ölümle ilişkilendirdi → ürik asidin erken metabolik durumlarda bağlama bağlı fizyolojik rolü.
- **Beşli açık:** insan böbrek/kardiyovasküler/diyet kohortları; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e). Bu turda yeni köprü eklenmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (diyet null'u, CKD-MBD null'u, tedavi karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — böbrek/kardiyovasküler/klinik | **Tuttu** (üçü de insan klinik çalışma) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 4'ü zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan RCT ve retrospektif kohort; §A.4 korundu. 42740985 gözlemseldir, nedensellik kurmaz; yazarlar bağlama bağlı fizyolojik rolü açıkça belirtir. Ledger'a yazılmadı.

## 7. Graf ve matris v241

| Ölçü | VA304 | VA305 |
|---|---|---|
| Kenar | 1869 | **1877** (+8) |
| Düğüm | 894 | **897** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 155675.1 > iştah 93338.8 > hipotalamus 73328.5 > leptin 43619.1 > inflamasyon 31112.5 > POMC-AgRP 27440.6.

## 8. AIKit iç-işleyiş bulgusu

138 uygulamanın ardından rule 7, ürik asidi tek bir 'fruktoz atığı/kardiyovasküler risk faktörü' anlatısından çıkarıyor: diyet tipi uratı farklı düşürmüyor, urat düşüşü downstream belirteçleri değiştirmiyor ve üratı düşürmek gözlemsel olarak daha kötü sonlanımlarla ilişkili. Bu turdan sonra 28-kaynak katmanı da bitti.

## 9. VA44 → VA305 zinciri

VA44–VA304 → **VA305: ürik_asit 28→31 kaynağa çıkarıldı (diyet null'u, CKD-MBD null'u, tedavi karşı-yönü); 1877 kenar/897 düğüm; matris v241; 28-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va305_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
