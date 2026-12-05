# Tur 571 — Fruktoz→F1P alt akışı: glikojen boş, SOAT1/astrosit insülin sinyali var (İddia 2227–2231)

`#glikojen` `#SOAT1` `#GSK3beta` `#astrosit` `#bosluk`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t571.md`](../scratch/k13-t571.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — T570 laktatı kaydetti; **F1P alt akışı (glikojen, PPP, metilglioksal, TKFC) hiç aranmamıştı**.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2227–2231 (5) | 0 | 0 — **insan iştah/kilo köprüsü açık** | 0 (Ö1 boşluk, Ö2 kısmen, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Glikojen | **Boşluk:** fruktoz+hipotalamus+glikojen 4 hit ama hepsi dolaylı; antagonistik ilaç çalışmasında **glikojen değişmemiş** | ✅ **Tuttu (boşluk)** |
| **Ö2** | PPP/metilglioksal/TKFC | **Kısmen:** PPP/TKFC/metilglioksal birincil kanal yok; **SOAT1-KO fruktoz-uyarılmış astrositlerde insülin sinyalini düzeltti** (GSK3β/AMPK) | ⚠ **Kısmen** |
| **Ö3** | İnsan kanıtı | **Doğru:** insan RKÇ yok | ✅ **Tuttu** |

## §2 — Glikojen kolu boş / null

`fructose + hypothalamus + (glycogen OR glycogen synthase OR glycogen phosphorylase)` → 4 hit: 34476698 (T561 EMF+fruktoz), 24516106 (T554 Ang-(1-7)), 29453986 (aşağıda) ve SARM1/NAFLD (29454967) — **fruktoz→hipotalamik glikojen birincil çalışması yok**. `BODY:"fructose" AND BODY:"hypothalamic glycogen"` → 2 hit: **32525610** (aşağıda) ve 20518706 (hipoglisemi/NO). `TITLE_ABS:fructose + hypothalamus + (PPP/NADPH/methylglyoxal/TKFC/triokinase)` → 2 hit, ikisi de alakasız/dolaylı (diyabetik testis NADPH oksidaz 20200810; VMH lezyon 6142867). ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f).

## §3 — SOAT1: fruktoz-uyarılmış astrositlerde insülin sinyali (PMID 29453986, 2018)

*«Sterol O-acyltransferase 1 deficiency improves defective insulin signaling in the brains of mice fed a high-fat diet.»*

WT ve **SOAT1-KO** C57BL/6 fare, yüksek-yağ diyet; hipotalamus.

- WT HFD → kilo ↑, glukoz/insülin intoleransı, karaciğer değişimi; SOAT1-KO'da metabolik sendrom hafifledi.
- Beyinde: SOAT1-KO HFD → biliş iyileşti, **TNF-α/IL-1β/IL-6 ↓**, hipotalamik **GFAP ve p-NF-κB ↑** değişimi tersine döndü.
- Hipotalamik insülin direnci düzeldi: **p-INSR, p-AKT ve p-GSK3β ↑**; **p-AMPKα ve p-ACCα ↓** (T568 AMPK/TXNIP ekseniyle karşı yön).
- **Aynı sonuçlar yüksek-fruktoz (HFR) ile uyarılmış WT/KO astrositlerinde de gözlendi** → SOAT1, fruktoz-uyarılmış astrosit insülin direncinde düzenleyici.

⚠ Karmaşık model: in vivo **HFD** tek fruktoz değil; fruktoz kanıtı **in vitro astrosit** düzeyinde; kemirici → insan aktarımı yok (K12e). GSK3β glikojen sentaz kinazı olsa da **glikojen düzeyi ölçülmedi**. T568 AMPK↓ yönüyle gerilim var — iki ayrı model, birleştirilmedi (K12g).

## §4 — Antipsikotik çalışması: laktat ↑, glikojen değişmemiş (PMID 32525610, 2020)

Erkek/dişi SD sıçan, 12 hafta **klozapin veya haloperidol** → hipotalamik D2R/D4R, **Glut1/Glut3**, MC4R, **glukoz/glikojen/laktat/pirüvat**, MDA.

- Klozapin → **Glut1 ↑ (dişi), Glut3 ↑ (her iki cinsiyet)**; yazarlar endotel/astrosit/nöronlarda **glukoz yoksunluğu** yorumu.
- **Hipotalamik glikojen değişmemiş**, MC4R değişmemiş; **laktat yalnızca dişi klozapin grubunda ↑**.

⚠ **Fruktoz değil, antipsikotik model** — T565 GLUT5/klozapin (2173) ve T570 laktat (2223) ile komşu ama aynı kanıt sınıfı değil; hipotalamik glikojen için **null** sonuç kaydı (K12f). §A.4: ilaç adları yalnızca kaynak künyesinde.

## §5 — Hüküm ve kalibrasyon

- **Ö1 boşluk + null:** fruktoz→hipotalamik glikojen birincil çalışması yok; antipsikotik modelde glikojen değişmemiş (2229) — boşluk ve null ayrı kaydedildi.
- **Ö2 kısmen:** PPP/TKFC/metilglioksal kolu boş; **SOAT1 fruktoz-uyarılmış astrositlerde insülin sinyalini düzenliyor** (2228) — F1P alt akışının bu düğümü dolaylı olarak destekleniyor, ama in vivo model HFD.
- **İnsan köprüsü yok:** insan fruktoz+hipotalamik glikojen/SOAT1+iştah RKÇ'si çıkmadı (2231); CNS+leptin+iştah üçlüsü borcu (2106/2112/2118) değişmedi.
- K12e/K12f/K12g; HFD/antipsikotik→fruktoz, astrosit→iştah aktarımı yapılmadı; T568 AMPK yön gerilimi ayrı kayıt. H03/Z4 korundu.
- Diğer borçlar değişmedi. §A.4: öneri YOK.

## §6 — Ders

Ön-kayıt Ö1/Ö3 doğru, Ö2 kısmen doğru çıktı. En güçlü yeni bulgu **fruktoz-uyarılmış astrositlerde SOAT1'in insülin sinyalini düzenlemesi** — yani fruktozun hipotalamik etkisinde astrositler yine merkezde (T552/T559/T568 ile aynı hücre tipi), ama düzenleyici molekül yeni. Glikojen kolu ise hem boş hem null: ne test edilmiş ne de değişmiş — bu iki durum birbirine karıştırılmadı.
