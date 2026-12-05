# VA346 — poliyol_yolu kaynakça çeşitlendi (35. tur); matris v282

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; SORD kası, retinal sorbitol ağı ve AR inhibitörü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA345-kanonik-v270.csv dosyasından sıfırdan hesaplandı. 35-kaynak katmanında yalnızca **poliyol_yolu** (62 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA328'de 32→35 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va346.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42616755** (2026, J Neuropathol Exp Neurol) | 4 SORD-CMT2 hasta kas biyopsisi | Sorbitol dehidrojenaz eksikliği mitokondri/SR/IP bozukluğu; **GDF-15/FGF-21 belirteç olamadı**. |
| **40937330** (2025, Biochem Biophys Rep) | STZ erken DR, serum+retina omik | Glukoz/**sorbitol**/mannitol değişti; AKR1B1 hiperglisemi+**hiperfruktozemi** ağında. |
| **40724989** (2025, IJMS) | İnsan MIO-M1 Müller hücresi | AKR1B1/sorbitol↑, NF-κB/COX-2↑; Sorbinil azalttı AMA hücre canlılığı değişmedi. |

Sonuç: farklı kaynak **35 → 38**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `aldose reductase+sorbitol+diabetic+knockout+mice`, `polyol pathway+fructose+liver+mice`, `aldose reductase inhibitor+not+neuropathy+clinical trial`; SORD/Sorbinil/AKR1B1 aramaları.
- **40724989** Sorbinil'in NF-κB/COX-2 yanıtını azalttığını verdi → karşı-yön.
- **42616755** GDF-15/FGF-21'ın belirteç olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **40937330** sorbitol ve mannitolün birlikte değiştiğini gösterdi → fruktoz köprüsü.
- 40837338, 41154825, 41089670, 41380895, 42644122, 42353810, 42910225 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **SORD:** 42616755 sorbitol metabolizmasının kası da etkilediğini gösterdi → `MEASUREMENT_ABSENT` + `mek:inflamasyon` köprüsü.
- **Retina:** 40937330 poliyol yolunu hiperglisemi/hiperfruktozemi ve iltihaba bağladı → `mek:fruktoz`, `mek:inflamasyon` köprüleri.
- **Müller:** 40724989 akut glukozun AKR1B1 bağımlı glial yanıtı tetiklediğini verdi → `MEASUREMENT_ABSENT` (canlılık) + iltihap köprüsü.
- **Beşli açık:** hasta kası, insan glial hücre ve fare diyabet; hipotalamus + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (belirteç null'u; canlılık null'u; Sorbinil karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — böbrek/sinir/lens/karaciğer | **Kısmen tuttu** (kas, retina, glial; böbrek/lens bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan doku/hücre ve fare modelleri; §A.4 korundu. Sorbinil ve STZ deneysel uygulamalardır, öneri değil; 42616755 genetik nöropati çalışmasıdır, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v282

| Ölçü | VA345 | VA346 |
|---|---|---|
| Kenar | 2326 | **2339** (+13) |
| Düğüm | 1017 | **1020** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 192871.8 > iştah 120908.3 > hipotalamus 93398.3 > leptin 49718.3 > inflamasyon 45064.6 > CBF 33518.9.

## 8. AIKit iç-işleyiş bulgusu

179 uygulamanın ardından rule 7, poliyol_yolu'yu tek bir 'sorbitol birikimi = hasar' anlatısından çıkarıyor: SORD eksikliği kası yeniden yapılandırıyor ama serum belirteci bırakmıyor, retina sorbitolü fruktoz/iltihap ağına bağlıyor ve AR inhibisyonu glial sinyali kesiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA346 zinciri

VA44–VA345 → **VA346: poliyol_yolu 35→38 kaynağa çıkarıldı (SORD kası, retinal sorbitol, Sorbinil karşı-yönü; fruktoz/iltihap köprüleri); 2339 kenar/1020 düğüm; matris v282**. 35-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va346_poliyol_yolu_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
