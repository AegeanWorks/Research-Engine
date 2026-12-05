# Tur 559 — Fruktoz → hipotalamik MCH/galanin/QRFP ve TRH-HPT: iki boşluk (İddia 2168–2171)

`#MCH` `#TRH` `#tiroid` `#BAT` `#bosluk`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t559.md`](../scratch/k13-t559.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — reviewer önerisiyle **MCH/galanin/QRFP** ve **TRH-HPT ekseni** denetlendi; ikisi de ledger'da boş/sınırlı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (resmetirom yalnızca kaynak künyesinde geçer).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2168–2171 (4) | 0 | 0 — **iki kanal da test edilmemiş; insan köprüsü açık** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | MCH/galanin/QRFP fruktozla etkileşir | **Doğru (boşluk):** `fructose + hypothalamus + (MCH/galanin/QRFP/26RFa)` → **0 hit**; MCH-reward kanıtı farklı sonlanım (27195455) | ✅ **Tuttu (boşluk)** |
| **Ö2** | TRH/HPT etkilenir | **Doğru (boşluk):** `fructose + hypothalamus + (TRH/DIO2/DIO3/TH)` → **0 hit**; komşu kanıt **periferik** (tiroid/BAT) | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan kanıtı yok | **Doğru:** insan RKÇ'de bu sonlanımlar + iştah/kilo yok | ✅ **Tuttu** |

## §2 — MCH/galanin/QRFP kanalı boş

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(MCH OR galanin OR QRFP OR 26RFa OR "melanin-concentrating hormone")` → **0 hit**; `BODY:"fructose" AND BODY:"MCH neurons"` → 23 hit ama derleme/görüntüleme/içecek çalışmaları, fruktoz→hipotalamik MCH nedensel kanıtı yok.
- **PMID 27195455 (2016):** MCH reseptör 1 KO ve WT fareler **%8 glukoz**ı sukraloz+sakarin karışımına tercih etti; **her iki grup da %8 fruktozu S+S'e tercih etmedi** → fruktozun **zayıf post-oral pekiştirici** etkisi; MCH reseptör delesyonu glukozla koşullanan tat tercihini bozmadı. ⚠ MCH sinyali şeker ödülüyle ilişkili ama **fruktoz→hipotalamik oreksijenik nöropeptit** kanıtı değil; sonlanım **tat tercihi**.
- ⚠ Galanin ve QRFP/26RFa ledger'da zaten 0; fruktozla kesişim de yok → **《fruktoz bu nöropeptitler üzerinden iştah artırır》 hükmü yazılamaz** (K12f).

## §3 — TRH/HPT kanalı boş; komşu kanıt periferik

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(TRH OR "thyrotropin-releasing" OR DIO2 OR DIO3 OR "thyroid hormone" OR "type 2 deiodinase")` → **0 hit**; `BODY:"fructose" AND BODY:"hypothalamic TRH"` → 4 hit ama derleme/kümes/p_glukoz hücre çalışması.
- **PMID 36651452 (2023):** erkek Wistar, %10 fruktoz 3 hafta → glisemi/TG ↑, **tiroid kütlesi ↑**, tiroidde **Tpo/Dio1 ↑** (serum TH değişmedi); **BAT'ta Dio2/Thra/Thrb ↑**, BAT kütlesi ↑, **Adrb3/Pparg/Srebf1c/Fasn/Ppara/Ucp1 ↑** → artan T3 biyoyararlanımı/termogenez sinyali. ⚠ **Tiroid + BAT**, hipotalamus değil; kısa süreli. T551'deki insan BAT null'u ile aynı eksen, farklı tür/kompartman — birleştirilmedi (K12g).
- **PMID 42237874 (2026):** fare kahverengi preadipositleri fruktozlu ortamda farklılaştırıldı → lipid damlacığı ↓, PPARγ/FABP4 ↓, **UCP-1 kaybı**; **T3 ve THRβ agonisti resmetirom fruktoz ortamında UCP-1'i geri getirmedi** → **tiroid hormon direnci**; mekanizma: fruktoz **THR'ı ubikitin aracılı degradasyonla** downregüle etti (RXR değil). ⚠ **Hücre/BAT**, hipotalamus değil.

⚠ Ö2 «TRH/HPT etkilenir» tahmini hipotalamik düzeyde doğrulanamadı; tiroid/BAT değişimleri **periferik kompartmanda** kaldı (K12e).

## §4 — Hüküm ve kalibrasyon

- **İki boşluk netleşti:** fruktoz→hipotalamik MCH/galanin/QRFP (2168) ve fruktoz→hipotalamik TRH/HPT (2169) birincil çalışması yok — her ikisi de **boşluk kaydı**, olumsuz sonuç değil (K12f).
- **Komşu kanıt periferik:** tiroid/BAT moleküler adaptasyonları ve THR direnci (36651452/42237874) hipotalamusa aktarılmadı; T551 BAT null'uyla karıştırılmadı.
- **MCH tat tercihi sonlanımı:** fruktozun zayıf post-oral pekiştirmesi (27195455) iştah/obezite kanıtı değil.
- **İnsan köprüsü yok:** insan fruktoz + bu sonlanımlar + iştah/kilo RKÇ'si çıkmadı (2171); CNS+leptin+iştah üçlüsü borcu (2106/2112/2118) değişmedi.
- K12e/K12f/K12g; H03/Z4 korundu. Diğer borçlar değişmedi. §A.4: öneri YOK.

## §5 — Ders

Ön-kayıt Ö1 ve Ö2 için «var olabilir» tahminleri **0 hit** ile karşılandı → mekanizma iddiası üretilmedi, boşluk kaydedildi. Ö2'nin yanlış yönde zenginleşen kısmı önemli: fruktoz tiroid/BAT eksenini **periferik olarak** değiştiriyor ama **hipotalamik TRH düzeyinde kanıt yok** — «tiroid sinyali değişti» ile «hipotalamik TRH nöronları aracı oldu» ayrı hükümler. Aynı desen T551'de görülmüştü: periferik BAT yanıtı ile merkezi/iştah sonlanımı birbirinin yerine geçemez.
