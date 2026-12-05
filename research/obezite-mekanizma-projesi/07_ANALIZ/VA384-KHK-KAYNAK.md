# VA384 — KHK kaynakça çeşitlendi (73. tur); matris v320

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; TMAO kromatin yolu, yapısal gereklilik ve Fst karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA383-kanonik-v308.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında **KHK** (82 kenar) vardı; hedef KHK seçildi (alfabetik ilk; son doğrudan hedef VA366'da 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va384.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42685873** (2026, Biochem Pharmacol) | TMAO fare kalp modeli | TMAO H3K27ac ile KHK'yı artırdı; Khk KD/osthol hipertrofiyi **azalttı**. |
| **38971308** (2024, J Biol Chem) | İnsan KHK-A kristali/mutajenez | Fruktoz bağlama kalıntıları aktivite için **gerekli** (yapısal). |
| **41276502** (2025, Nat Commun) | Karaciğer IR + fruktoz, Fst | Fst inaktivasyonu MASLD'yi **önledi**; insan FST ilişkisi var. |

Sonuç: farklı kaynak **42 → 45**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `KHK inhibitor+human+clinical+fructose`, `KHK+fructose+cancer+cells`, `KHK+kidney+mice+knockout`; K5 no-effect/not-required/no-difference sorguları.
- **42685873** KHK susturmasının kardiyak koruma sağladığını verdi → karşı-yön.
- **41276502** Fst inaktivasyonunun fruktozlu MASLD'yi önlediğini kaydetti → karşı-yön.
- **38971308** KHK-A kalıntılarının kataliz için gerekli olduğunu gösterdi → yöntemsel kapsam.
- 42178306, 42664326, 41555787, 41214144, 41138206 zaten grafikte; derlemeler/önbaskılar elendi.

## 4. Kopru ve sınırlar

- **Kromatin:** 42685873 bağırsak kaynaklı TMAO'yu KHK enhanser aktivasyonuna bağladı → bağırsak-beyin köprüsü.
- **Yapı:** 38971308 fruktoz bağlama ceplerini tanımladı → fruktoz köprüsü; fizyolojik etki iddiası değil.
- **MASLD:** 41276502 fruktozun re-esterifikasyonu ve Fst'nin koruyucu yönünü verdi → fruktoz/DNL köprüleri.
- **Beşli açık:** insan+hipotalamus+KHK+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (iki KHK/Fst kaybı koruma; yapısal gereklilik) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/böbrek/bağırsak/tümör | **Kısmen tuttu** (kalp/karaciğer/yapı; böbrek bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare kalp/karaciğer modelleri, insan KHK-A proteini ve kohort verisi; §A.4 korundu. Osthol/DMB ve genetik manipülasyonlar deneysel uygulamalardır, öneri değil; yapısal kalıntı sonucu fizyolojik aktivite kanıtı olarak sunulmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v320

| Ölçü | VA383 | VA384 |
|---|---|---|
| Kenar | 2803 | **2815** (+12) |
| Düğüm | 1131 | **1134** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 234508.9 > iştah 154545.3 > hipotalamus 109440.9 > inflamasyon 57236.3 > leptin 54179.8 > CBF 42237.9.

## 8. AIKit iç-işleyiş bulgusu

217 uygulamanın ardından rule 7, KHK'i tek bir 'fruktozu yakıp hasar veren enzim' anlatısından çıkarıyor: bağırsak TMAO'su kromatin yoluyla KHK'yı açıyor, yapısal çalışma katalitik cepleri tanımlıyor ve Fst kaybı fruktozlu karaciğer hasarını önlüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA384 zinciri

VA44–VA383 → **VA384: KHK 42→45 kaynağa çıkarıldı (TMAO-kromatin yolu, yapısal gereklilik, Fst karşı-yönü; bağırsak/fruktoz/DNL köprüleri); 2815 kenar/1134 düğüm; matris v320**. 42-kaynak katmanında 6 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va384_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
