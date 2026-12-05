# VA247 — Poliyol yolu kaynakça çeşitlendi (5. tur); matris v183

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; insan BOS kanıtı, inhibitörde lipit null sonucu ve surrogate biyomarker sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA246-kanonik-v171.csv dosyasından sıfırdan hesaplandı. 19 kaynaklı kalan mek grubunda **poliyol_yolu** (24 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA223). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va247.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **35380232** (2022, Diabetologia) | İnsan BOS n=30 | Major nörolojik hastalığı olmayan hastalarda yüksek BOS glukozu ve T2D, **BOS fruktoz/sorbitol düzeylerini artırdı**; serebral poliyol yolunun ilk göstergesi. |
| **42480131** (2026, Mol Genet Metab) | İnsan HFI n=14 + Aldob⁻/⁻ fare | OGTT'de serum fruktoz arttı; ¹³C₆-glukoz F1P'ye girdi; aldose redüktaz inhibitörü hepatik fruktozu düşürdü (p=0.002) **ama intrahepatik lipidi düşürmedi** (p=0.71). |
| **38879006** (2024, J Biol Chem) | İnsan T2D serumu + AR-KO Schwann hücresi | Fruktoz kaynaklı AGE olan glukozelizin serumda poliyol yolu aktivitesini yansıttı; T2D'de yüksek, vasküler komplikasyonlarda daha yüksek; çeşitli ilaçlara rağmen stabil. |

Sonuç: farklı kaynak **19 → 22**; 7 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `AR inhibitor+did not`, `inhibition+no effect`, `SORD deficiency+protective`, `CSF+fructose+polyol`.
- `AR inhibitor+did not` sorgusu **42480131'i** getirdi: fruktoz düşüyor ama lipit sonlanımı değişmiyor → aynı kaynaktan `EVIDENCE_LINK` + `MEASUREMENT_ABSENT`.
- `CSF+fructose+polyol` sorgusu **35380232'yi** getirdi; 26035307 (gestasyonel BOS fruktozu) zaten grafikte (VA126), tekrar sayılmadı.
- `SORD deficiency+protective` 0 hit verdi; bu, VA223'teki yön sorununun bu turda yeni bir karşı örnekle genişlemediğini gösteren arama kaydı.

## 4. Kopru ve sınırlar

- **Merkezi kompartman:** 35380232 BOS'ta poliyol aktivitesini ölçtü → `mek:endojen_fruktoz_yolu` düğümüne de `EVIDENCE_LINK`. BOS, hipotalamus değil; `PARTIAL_MEASUREMENT` ile sınırlandı.
- **Mekanizma≠sonlanım:** 42480131 inhibitörle fruktozu başarıyla düşürdü ama steatozu iyileştirmedi. 'Poliyol yolunu bloke etmek metabolik hasarı önler' cümlesi bu kohorta göre desteklenmiyor.
- **Surrogate:** 38879006 serum glukozelizin dolaylı biyomarker; doğru akış ölçümü değil (`PARTIAL_MEASUREMENT`).
- **Beşli açık:** insan BOS ve insan serum verisi var ama hipotalamus + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — karşı-yön/null | **Tuttu** (42480131 IHL null; 35380232 beklenmeyen BOS aktivasyonu) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — periferik adaylar | **Tuttu** (karaciğer, serum; BOS kısmi merkezi) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 4'ü zaten grafikte → üyelik kontrolü yine kritikti |

## 6. Dürüst kısıt

Üçü de insan verisi içeriyor ama hipotalamus ve iştah ölçülmedi; 42480131'deki inhibitör kaynakta uygulandı, proje önerisi değil (§A.4). Ledger'a yazılmadı.

## 7. Graf ve matris v183

| Ölçü | VA246 | VA247 |
|---|---|---|
| Kenar | 1323 | **1330** (+7) |
| Düğüm | 720 | **723** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 117212.8 > iştah 55170.1 > hipotalamus 45812.1 > leptin 32013.8 > POMC-AgRP 20980.4 > inflamasyon 19448.7.

## 8. AIKit iç-işleyiş bulgusu

81 uygulamanın ardından rule 7, 'molekülü düşürdük ama hastalığı değiştirmedik' sonucunu açıkça kaydediyor. Fruktoz ve lipit aynı çalışmada ölçülmesine rağmen ayrı sonlanımlar; birinin değişmesi diğerinin kanıtı değil.

## 9. VA44 → VA247 zinciri

VA44–VA246 → **VA247: poliyol yolu 19→22 kaynağa çıkarıldı (insan BOS poliol artışı, AR inhibitörde frukto↓/lipit değişmez, serum glukozelizin surrogate sınırı); 1330 kenar/723 düğüm; matris v183**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va247_poliyol_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
