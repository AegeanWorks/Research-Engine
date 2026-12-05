# VA393 — hipotalamik_gliosis kaynakça çeşitlendi (82. tur); matris v329

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; sükroz-astrogliosis ayrışması karşı-yön tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA392-kanonik-v317.csv'den sıfırdan hesaplandı. 43-kaynak katmanında **hipotalamik_gliosis** vardı; hedef bu düğüm (son doğrudan VA357, 37→40). K13: scratch/k13-va393.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **32659044** (2021, Glia) | HFD 1/3/6 saat, DREADD/PLX5622 | GFAP ve Iba1 hızla arttı, iki glial tip sorumlu. |
| **23671260** (2013, Endocrinology) | Sükroz + neonatal aşırı beslenme | IL-6/TNFα ve mikroglia arttı **AMA astrogliosis yok**, GFAP azaldı. |
| **42986751** (2026, Cell Reports) | ME ApoE mikroglia, sHDL-LXR | Lipid işleme, leptin duyarlılığı ve yeme değişti. |

Sonuç: farklı kaynak **43 → 46**; 21 kenar eklendi.

## 3. K5 — aleyhte arama

Alt-ajan (ses_dd886f861fferGUNxptSRdbRP1) EPMC core taraması; üç PMID ana oturumda EXT_ID ile yeniden doğrulandı. 31255176 hipokampal, 42709289 ilgisiz, 41082168 derleme; 30979678/37534400 yedekte.

## 4. Kopru ve sınırlar

- Hipotalamus/iltihap/astrosit/mikroglia/CVO köprüleri kuruldu.

- Beşli açık: insan+hipotalamus+gliosis+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

Ö1 TUTTU, Ö2 TUTTU (astrogliosis null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan ARC/ME).

## 6. Dürüst kısıt

Hayvan hipotalamus/ME modelleri; DREADD, PLX5622 ve sHDL-LXR deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v329

| Ölçü | VA392 | VA393 |
|---|---|---|
| Kenar | 2912 | **2933** (+21) |
| Düğüm | 1158 | **1161** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu

226 uygulamanın ardından rule 7, gliosis'u 'obezitede her zaman astrosit aktivasyonu' varsayımından çıkarıyor: HFD gliaları saatler içinde harekete geçiriyor, sükroz obeziteyi astrogliosis olmadan yaratıyor ve ME mikrogliaları lipid işlemeyle leptin yanıtını yönetiyor.

## 9. VA44 → VA393 zinciri

VA44–VA392 → **VA393: hipotalamik_gliosis 43→46 kaynağa çıkarıldı; 2933 kenar/1161 düğüm; matris v329**; 43-kaynak katmanında yalnızca ürik_asit kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va393_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
