# VA313 — Beyin PET kaynakça çeşitlendi (5. tur); matris v249

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; FDR null'u, bölge/zaman bağımlılığı ve tatlı gida tutumu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA312-kanonik-v237.csv dosyasından sıfırdan hesaplandı. 30-kaynak katmanında **PET_beyin_metabolizma** (44 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA296'da 27→30 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va313.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43076930** (2026, Eur J Nucl Med) | n=29 T2D + n=46 kontrol, tam vücut FDG-PET/MR | Beyin içi korelasyonlar ve beyin-çevre eşleşmesi **FDR sonrası anlamlı değil**; aracılık kaniti yok. |
| **42889396** (2026, Front Radiol) | Fare+insan metformin FDG-PET | Farede akut hipokampus/talamus hiper-metabolizma, kronik sadece korteks; hastalarda temporal lob artışı. |
| **41334957** (2025, Hum Brain Mapp) | n=35, glukoz yüklemesi PET | Striatal DAT kullanılabilirliği arttı ve tatlı gida tutumu ile ilişkili. |

Sonuç: farklı kaynak **30 → 33**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `FDG-PET+brain+obesity+insulin`, `PET+brain glucose metabolism+not+difference`, `FDG PET+hypothalamus+human`.
- **43076930** nominal farkların FDR'yi geçmediğini ve aracılık kaniti olmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **41334957** glukoz sonrası DAT değişimini tatlı gida tutumuyla ilişkilendirdi → iştah köprüsü.
- 43041367, 42978998, 41882925, 42762879, 42816435, 42271173 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **FDR null'u:** 43076930 tam vücut metabolik ağ farklarının düzeltme sonrası kaybolduğunu gösterdi → `MEASUREMENT_ABSENT` güçlü biyobelirteç iddialarına karşı kayıt.
- **Bölge/zaman:** 42889396 metforminin FDG alımını bölge ve süreye göre farklı değiştirdiğini kaydetti → `mek:hipokampus` köprüsü.
- **Tatlı gida:** 41334957 glukoz yüklemesi sonrası striatal DAT'ı gerçek yeme tutumu ölçeğiyle ilişkilendirdi → `mek:istah_davranis` köprüsü. Glukoz ölçüldü, fruktoz değil.
- **Beşli açık:** insan PET kohortları; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (FDR sonrası fark yok; aracılık kaniti yok) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — kortikal/tümör/klinik | **Kısmen tuttu** (klinik kohort/fare; tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan PET kohortları ve fare çalışması; §A.4 korundu. Metformin/glukoz yüklemesi deneysel protokoldür, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v249

| Ölçü | VA312 | VA313 |
|---|---|---|
| Kenar | 1956 | **1965** (+9) |
| Düğüm | 918 | **921** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 162448.6 > iştah 96849.5 > hipotalamus 74943.7 > leptin 44615.9 > inflamasyon 34124.8 > POMC-AgRP 28059.7.

## 8. AIKit iç-işleyiş bulgusu

146 uygulamanın ardından rule 7, beyin PET'i tek bir 'glukoz metabolizması haritası' anlatısından çıkarıyor: ağ farkları düzeltme sonrası kaybolabiliyor, ilaç etkisi bölgeye/süreye bağlı ve glukoz sonrası ödül devresi gerçek yeme tutumuyla ilişkileniyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA313 zinciri

VA44–VA312 → **VA313: PET_beyin_metabolizma 30→33 kaynağa çıkarıldı (FDR null'u, metformin bölge/zaman etkisi, glukoz→DAT→tatlı gida; hipokampus/iştah köprüleri); 1965 kenar/921 düğüm; matris v249**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va313_pet_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
