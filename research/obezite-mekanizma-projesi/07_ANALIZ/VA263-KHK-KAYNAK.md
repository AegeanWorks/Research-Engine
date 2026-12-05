# VA263 — KHK kaynakça çeşitlendi (6. tur); matris v199

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; doz eşiği, ER stresinin lipogenezden bağımsızlığı ve izoform zıtlığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA262-kanonik-v187.csv dosyasından sıfırdan hesaplandı. 22 kaynaklı mek grubunda **KHK** (30 kenar) vardı; hedef KHK seçildi (son doğrudan hedef VA249). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va263.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **35590219** (2021, Med) | İnsan n=53 faz 2a RCT | PF-06835919 **300 mg** tüm karaciğer yağını %18.7 azalttı (p=0.04); **75 mg etkisiz**; iltihap belirteçleri iyileşti. Sonlanım karaciğer, CNS yok. |
| **37230214** (2023, Metabolism) | Fare + 241 insan | KHK-C, lipogenezden **bağımsız** çözülmemiş ER stresi yarattı; karaciğer-spesifik knockdown NAFLD skorunu iyileştirdi. İnsan karaciğer Khk 'erken' NAFLD'de yüksek, geç dönemde değil. |
| **29604362** (2018, Metabolism) | Fare, STZ diyabet | KHK-A kaybı böbrek hasarını **artırdı**; KHK-A/C çift KO korudu. Poliyol yolu metabolitleri ve NAD ölçüldü. |

Sonuç: farklı kaynak **22 → 25**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `KHK inhibitor+phase 2+liver fat`, `KHK-A+protective+renal`, `KHK-C+ER stress+independent`, `ketohexokinase+dispensable`.
- `KHK-A+protective` havuzunda **29604362** çıktı: izoformlar zıt yönde etkili → `PARTIAL_MEASUREMENT`.
- `phase 2` sorgusu boş döndü ama genel taramada **35590219** bulundu; 75 mg kolunda etki yok → `PARTIAL_MEASUREMENT`.
- 42910225, 42844400 ve 43094694 zaten grafikteydi; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Doz eşiği:** 35590219 yalnızca yüksek dozda etki gösterdi → 'KHK inhibitörü yağı azaltır' cümlesi doza bağlı (`PARTIAL_MEASUREMENT`). İnsan RCT olması nadir güçlü kanıt ama karaciğer dışı sonlanım yok.
- **Mekanizma ayrımı:** 37230214 ER stresini lipogenezden bağımsız gösterdi; aynı kaynakta insan hastalık evresi (`TEMPORAL_CONTEXT`) katmanı var.
- **İzoform zıtlığı:** 29604362 KHK-A'nın koruyucu, KHK-C'nin zararlı olabileceğini gösterdi → poliyol yolu köprüsü (`mek:poliyol_yolu`).
- **Beşli açık:** insan karaciğer kanıtı var ama hipotalamus, fruktoz maruziyeti ve iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (75 mg null; KHK-A kaybı zararlı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/böbrek kompartmanı | **Tuttu** (merkeze aktarım yapılmadı) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

İnsan RCT n=53 ve karaciğer; hayvan izoform modellerinde fruktoz maruziyeti bağlama özel. §A.4 korundu; inhibitör dozları kaynakta uygulandı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v199

| Ölçü | VA262 | VA263 |
|---|---|---|
| Kenar | 1442 | **1450** (+8) |
| Düğüm | 768 | **771** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 128585.4 > iştah 63392.4 > hipotalamus 54034.7 > leptin 35871.9 > POMC-AgRP 23620.7 > inflamasyon 20753.1.

## 8. AIKit iç-işleyiş bulgusu

96 uygulamanın ardından rule 7, KHK'yi üç eksende ayırıyor: doz (75 vs 300 mg), mekanizma (ER stresi vs lipogenez) ve izoform (A koruyucu, C zararlı). Tek bir 'KHK'yı bloke etmek iyidir' hükmü bu üç eksende dağılıyor.

## 9. VA44 → VA263 zinciri

VA44–VA262 → **VA263: KHK 22→25 kaynağa çıkarıldı (insan faz 2 doz eşiği, KHK-C ER stresi/evre özgüllüğü, KHK-A koruyucu izoform); 1450 kenar/771 düğüm; matris v199**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va263_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
