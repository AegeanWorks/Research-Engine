# VA272 — NG2-glia kaynakça çeşitlendi (6. tur); matris v208

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; NG2 null'u, gelişimsel GABA-A geçişi ve ferroptoz direnci ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA271-kanonik-v196.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **NG2_glia** (30 kenar) vardı; hedef NG2_glia seçildi (son doğrudan hedef VA259). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va272.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **25100858** (2016, Cereb Cortex) | Sıçan NG2 KO | Nöron–NG2 sinapsları NG2 olmadan normal oluştu; AMPAR kinetiği/bağlantı yoğunluğu etkilenmedi. |
| **37686294** (2023, IJMS) | Sıçan, hipokampus P10–P60 | NG2 glia innervasyonu azaldı; erişkinde sinaptikten ekstrasinaptik GABA-A'ya geçiş (γ2↓, α5↑). |
| **42493478** (2026, Adv Sci) | Fare, OL-soy RLIM KO | RLIM–SLC7A11–GSH ekseni OPC ferroptoz direncini sağlıyor; GSH takviyesi miyelini kurtardı. |

Sonuç: farklı kaynak **23 → 26**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `NG2 knockout+synaptic+not`, `NG2+developmental+GABA+hippocampus`, `RLIM+SLC7A11+OL`, `NG2-glia+fructose`.
- `NG2 knockout+synaptic+not` havuzunda **25100858** çıktı: NG2 proteini sinaps oluşumu için gerekli değil → `MEASUREMENT_ABSENT`.
- `NG2+fructose` **0 hit**: merkezi fruktoz iddiasının NG2 katmanına aktarılamayacağının arama kanıtı.
- 27166944 ve 42782771 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Null:** 25100858 NG2'nin varlığının nöron–glia sinyali için gerekli olmadığını gösterdi → 'NG2 sinaps kurar' hükmü bu modelde desteklenmiyor.
- **Gelişim:** 37686294 postnatal P10–60 penceresinde reseptör altbirim değişimi kaydetti → `TEMPORAL_CONTEXT`; iki kaynak da hipokampal NG2 hücrelerini ölçtü → `mek:hipokampus` köprüleri.
- **Ferroptoz:** 42493478 yeni bir koruyucu katman (RLIM–SLC7A11–GSH) ekledi; gelişimsel bozukluk modeli, `PARTIAL_MEASUREMENT`.
- **Beşli açık:** NG2+fruktoz 0 hit; insan + hipotalamus + NG2 + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — koruyucu/karşı-yön | **Tuttu** (25100858 NG2 gerekli değil; 42493478 koruyucu GSH yolu) |
| Ö3 — beşli açık | **Tuttu** (NG2+fructose 0 hit) |
| Ö4 — MS/tümör/hipokampus | **Tuttu** (hipokampus ve OL-gelişim kompartmanı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Hayvan sinaps/gelişim modelleri; fruktoz maruziyeti yok. §A.4 korundu; GSH takviyesi deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v208

| Ölçü | VA271 | VA272 |
|---|---|---|
| Kenar | 1519 | **1528** (+9) |
| Düğüm | 795 | **798** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 134729.8 > iştah 67942.3 > hipotalamus 57228.7 > leptin 37000.6 > POMC-AgRP 24664.3 > inflamasyon 22929.7.

## 8. AIKit iç-işleyiş bulgusu

105 uygulamanın ardından rule 7, NG2-glia'nın tek bir 'metabolik hücre' anlatısını üç katmanda ayırıyor: NG2 proteini sinaps için gerekli değil, GABA-A altbirimleri gelişimle değişiyor ve ferroptoz direnci ayrı bir koruyucu yol. Merkezi fruktoz iddiası bu katmanlara aktarılmıyor.

## 9. VA44 → VA272 zinciri

VA44–VA271 → **VA272: NG2-glia 23→26 kaynağa çıkarıldı (NG2 null'u, P10–60 GABA-A geçişi, RLIM–SLC7A11 ferroptoz direnci); 1528 kenar/798 düğüm; matris v208**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va272_ng2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
