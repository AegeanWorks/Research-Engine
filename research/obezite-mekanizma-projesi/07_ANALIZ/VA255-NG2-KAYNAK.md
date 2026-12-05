# VA255 — NG2-glia kaynakça çeşitlendi (5. tur); matris v191

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; leptın koruyucu yönü, diyabet bağlamı ve yapısal heterojenlik ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA254-kanonik-v179.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan mek grubunda **NG2_glia** (22 kenar) vardı; hedef NG2_glia seçildi (son doğrudan hedef VA229). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va255.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **28091609** (2017, Sci Rep) | Fare, demiyelinasyon | Leptın ERK yoluyla OPC çoğalmasını artırdı; leptın nötralizasyonu veya OPC'ye özgü LepRb delesyonu çoğalma/remiyelinasyonu engelledi; intratekal leptın OPC'yi artırdı. |
| **35693337** (2022, Front Aging Neurosci) | Fare, STZ diyabet | 4 ve 8 haftada NG2+/MBP+ belirteçler azaldı, su labirenti/açık alan/yükseltilmiş artı labirenti/tail suspension bozuldu; yüksek glukoz kültürde OPC'yi etkiledi. |
| **41331284** (2026, Glia) | Fare korteks morfoloji atlası | NG2-glia katmana göre değişiyor: derin katmanlar büyük/karmaşık, katman 1 ve korpus kallozum kompakt; popülasyon içinde alt gruplar var. |

Sonuç: farklı kaynak **20 → 23**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `NG2+not+obesity`, `OPC+leptin+no effect`, `heterogeneity+layers`, `OPC+diabetes+behavior`.
- `heterogeneity+layers` havuzunda **41331284** çıktı: tek bir NG2-glia rolü hükmü yapısal olarak kırıldı → `PARTIAL_MEASUREMENT`.
- `NG2+not+obesity` havuzunda 27166944 (NG2 ablasyonunda leptın algısının bozulması) görüldü ama zaten grafikte; 28091609'un koruyucu yönüyle aynı kategori, tekrar üretilmedi.
- 39043444, 38802591 ve 41125938 zaten grafikteydi; üyelik kontrolü yine kritikti.

## 4. Kopru ve sınırlar

- **Leptın köprüsü:** 28091609 OPC'lerde LepRb'yı doğrudan manipüle etti → `mek:leptin` düğümüne `EVIDENCE_LINK`. NG2-glia bu kayıtta **koruyucu/bakım** rolünde; 'glia zararlıdır' anlatısı yine kırıldı.
- **Diyabet bağlamı:** 35693337 hiperglisemi/STZ kullandı, fruktoz yok → `PARTIAL_MEASUREMENT`; davranış sonlanımları açlık/iştah değil biliş ve duygulanım.
- **Yapısal heterojenlik:** 41331284 metabolik sonlanım ölçmedi; düğüme varlık/katman çeşitliliği olarak yazıldı.
- **Beşli açık:** insan + hipotalamus + NG2 + fruktoz + iştah/leptin hiçbir kayıtta bir arada değil.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — koruyucu/karşı-yön | **Tuttu** (28091609 leptın koruyucu; 41331284 tek rol hükmünü kırdı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — MS/tümör/hipokampus kompartmanı | **Tuttu** (demiyelinasyon, STZ diyabet, korteks atlası; merkeze aktarım sınırlı) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan çalışmaları; insan hipotalamik NG2 kanıtı yok. §A.4 korundu; intratekal leptın kaynakta uygulandı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v191

| Ölçü | VA254 | VA255 |
|---|---|---|
| Kenar | 1381 | **1388** (+7) |
| Düğüm | 744 | **747** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 122452.8 > iştah 59045.2 > hipotalamus 50661.5 > leptin 34268.3 > POMC-AgRP 21717.3 > inflamasyon 20221.3.

## 8. AIKit iç-işleyiş bulgusu

89 uygulamanın ardından rule 7, NG2-glia'nın tek bir 'obezitede kötü hücre' anlatısını üç katmanda dağıtıyor: leptınla bakım, hiperglisemide işlev kaybı ve katmana özgü yapı. Aynı düğüm artık birden çok rolü ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA255 zinciri

VA44–VA254 → **VA255: NG2-glia 20→23 kaynağa çıkarıldı (leptınla OPC bakımı, diyabetik OPC disfonksiyonu, katman heterojenliği); 1388 kenar/747 düğüm; matris v191**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va255_ng2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
