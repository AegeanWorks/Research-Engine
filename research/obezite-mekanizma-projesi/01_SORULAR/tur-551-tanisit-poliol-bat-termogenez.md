# Tur 551 — Tanisit-poliol boşluğu + fruktoz→sempatik/BAT efektör kolu (İddia 2129–2133)

`#tanisit` `#UCP1` `#BAT` `#FGF21` `#insan-RKC`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t551.md`](../scratch/k13-t551.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — ledger'da tanisit **164 kayıt** ama **tanisit+poliol 0**; UCP1/BAT/termogenez **21/43/12 kayıt** ama **fruktoz+UCP1 0, fruktoz+termogenez 0**. Bu tur iki boşluğu denetliyor.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2129–2133 (5) | 0 | 0 — **insanda fruktoz→BAT termogenez null** | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Tanisitlerde AR/SORD ifadesi | **Doğru (boşluk):** `tanycyte AND (AR/SORD/polyol)` başlıkta **0**, gövdede 4 hit — hepsi **kongre poster/abstract/proceedings**; tanisit→leptin taşınmasıyla bağlantı yok | ✅ **Tuttu** |
| **Ö2** | Fruktoz BAT termogenezini baskılıyor | **Kısmen/yanlış yönde:** insan RCT'lerinde **BAT aktivitesi/termogenez değişmedi**, sadece **BAT glukoz alımı ↓**; kemiricide maternal fruktoz→fetal BAT reprogramlaması var | ⚠ **Kısmen** |
| **Ö3** | İnsan BAT kanıtı yok | **Yanlış yönde zengin:** insan randomize crossover + 2 haftalık RCT **var** (38178259) ve yüksek-fruktoz diyet RCT'si **var** (36130480) — ama sonlanımlar **null/ayrışık** | ⚠ **KISMEN YANLIŞ** |

## §2 — Tanisit + poliol: gerçek bir boşluk

- `TITLE_ABS:tanycyte AND (aldose reductase OR AKR1B1 OR SORD OR polyol pathway OR sorbitol)` → **0 hit**.
- `BODY:"tanycyte" AND BODY:("aldose reductase" OR "polyol pathway" OR SORD)` → 4 hit: **PMC13421919 «Posters» (2026)**, **PMC8373421** Japon Anatomi Derneği kongre bildirileri (2021), **35393538** ESHG konferans e-posterleri (2022), **PMC8095910** plenary lectures (2003).
- ⚠ **Hiçbiri tam metin birincil araştırma makalesi değil** — kongre materyali. Dolayısıyla «tanisitlerde AR/SORD ifadesi var ve leptın geçişini düzenliyor» hükmü **yazılamaz**. Ledger'ın 164 tanisit kaydı (bariyer/leptin taşınması/GP130 vb.) ile poliol yolu **hiç kesişmiyor**.

## §3 — İnsan randomize çalışmalar: fruktoz FGF21'i artırıyor AMA BAT'ı aktive etmiyor

- **PMID 38178259 (2024):** *«Fructose-induced FGF21 secretion does not activate brown adipose tissue in Japanese young men: randomized cross-over and randomized controlled trials.»* Tek doz crossover (15 genç erkek; fruktoz solüsyonu vs su) + **2 haftalık RCT (22 erkek)**; BAT aktivitesi **soğuk maruziyeti + termografi** ile, plazma FGF21 ELISA ile. Sonuç: oral fruktoz 2 saatte plazma **FGF21 ↑** (p<0.01) — ama **BAT aktivitesinde fruktoz vs su farkı YOK**; 2 haftalık RCT'de de FGF21 yükselmesine rağmen BAT aktivasyonu yok. ⚠ **Doğrudan insan efektör null**: fruktoz→FGF21 var, FGF21→BAT termogenez **yok**.
- **PMID 36130480 (2022):** insan RCT (CT.gov **NCT03188835**), yüksek-glukoz vs yüksek-fruktoz diyet; birincil sonlanımlar **soğukla indüklenen BAT termogenezi** ve dışkı mikrobiyomu. Sonuç: yüksek-fruktoz diyet **BAT glukoz alımını (18F-FDG) baskıladı**, glukoz diyet yapmadı; **termogenez değişmedi**; mikrobiyom değişmedi. Yazar uyarısı: BAT glukoz metabolizmasındaki azalma termogenez değişiminden **önce** gelir → 18F-FDG'ye dayanan termogenez çalışmaları için **karıştırıcı faktör**.

⚠ **Ayrışık sonlanım:** «BAT glukoz alımı ↓» ile «BAT termojenik aktivasyonu ↓» aynı şey değil (K12f); iki insan çalışması birlikte **fruktozun insan BAT termogenezini aktive etmediği** hükmünü veriyor.

## §4 — Kemirici/hücre mekanizması

- **PMID 41408829 (2025):** kahverengi adipositler fruktozu glukozdan **daha az** kullanıyor; **ChREBP ve GLUT5 fruktoz alımı için gerekli değil**; yüksek fruktoz beslemesi BAT'ta ChREBP aktivitesi ve **de novo** lipogenezi **etkilemedi** (karaciğer/bağırsağın tersine); aşırı karbonhidrat yükü **heksosilseramid** birikimine yol açtı → fruktoz kullanımının glikoliz/PPP'den glikosphingolipid sentezine **reprogramlanması** hipotezi. ⚠ BAT metabolizması, hipotalamus değil.
- **PMID 35479745 (2022):** anne yüksek-fruktoz alımı (20% fruktoz suyu, gebelik) yavruyu **HFD ile obezite/yağlı karaciğer/insülin direncine** yatkınlaştırdı; fetal BAT'ta **miyojenik program ↑**, enerji harcaması ↓, diet-induced termogenez ↓; fetal BAT RNA-seq miyojenik yolun baskın olduğunu gösterdi; fruktoz gavajı fare BAT'ında miyojenik programı akut aktive etti. ⚠ **Kemirici, gelişimsel programlama** — insan aktarımı yok.
- **PMID 40349341 (2025):** farelerde hipotalamus/karaciğer/adipoz/ince bağırsak **çok dokulu scRNA-seq**: **hipotalamik nöronlar fruktoza duyarlı**, adipoz progenitor/makrofajlar HFHS'ye; her iki diyet de hipotalamusta **sinaptik yeniden modelleme** yarattı; **mt-Rnr2** MetS'i termogenezi uyararak iyileştirdi. ⚠ Kemirici; bu, T541 AgRP eksitasyonu (2080) ile aynı yönde ama yeni bir transkriptomik kanıt.

## §5 — Hüküm ve kalibrasyon

- **Tanisit-poliol köprüsü yok:** gerçek bir literatür boşluğu (2129) — tanisit bariyer/leptin literatürü ile poliol yolu hiç kesişmiyor.
- **Efektör kolu insanda null:** fruktoz FGF21'i yükseltiyor ama **BAT termogenezini aktive etmiyor** (38178259); yüksek fruktoz **BAT glukoz alımını** düşürüyor, **termogenezi değil** (36130480). «Fruktoz→hipotalamus→sempatik→BAT ısı üretimi→kilo» zincirinin **son halkası insanda test edildi ve null çıktı**.
- **Kemiricide gelişimsel/mekanistik kanıt var:** fetal BAT reprogramlama (35479745), BAT fruktoz metabolizması (41408829), hipotalamik nöron fruktoz duyarlılığı + mt-Rnr2 termogenez (40349341) — hepsi kemirici, K12e ile aktarılmaz.
- **K12f:** glukoz alımı ≠ termogenez; FGF21 ↑ ≠ BAT aktivasyonu; ifade ≠ fonksiyon.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, SINTER, VA-159, CNS+leptin+iştah üçlüsü 2106/2112/2118) değişmedi. §A.4: öneri YOK.

## §6 — Ne değişti / kalibrasyon

- **İddia 2129–2133** eklendi; türetilmiş dosyalar yenilendi.
- Ders: bu tur K13 Ö3 tahminini kısmen yanlış çıkardı — «insan BAT verisi yok» sandım ama **randomize çalışmalar vardı**; doğru olan kısım sonlanımın **null/ayrışık** olmasıydı. Ayrıca bir efektör halkayı test etmek, mekanizma plausibility'sini değil **sonlanımı** doğrular: fruktoz→FGF21 gerçek, FGF21→BAT termogenez insanlarda gerçekleşmiyor. Kayıt bu ayrımı yansıtıyor.
