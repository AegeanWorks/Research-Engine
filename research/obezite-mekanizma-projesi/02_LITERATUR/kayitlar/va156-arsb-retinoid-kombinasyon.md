# VA-156 — Retinoid × ARSB/sülfataz × kondroitin/PNN kombinasyon avı

## KÜNYE (2026-11-04 / VA-156 kombinasyon)
- Görev: tek arama-dizesi; ARSB-kombinasyon (H31-Eksen-2 sinerjisi).
- Sorgu (Europe PMC REST, `resultType=core/lite`, 2026-11-04):
  `TITLE_ABS:(retinoid OR "retinoic acid" OR isotretinoin) AND TITLE_ABS:(arylsulfatase OR ARSB OR "chondroitin" OR PNN)`
- Ham isabet: **71**. Daraltma `TITLE_ABS:(...retinoid...) AND TITLE_ABS:(arylsulfatase OR ARSB)`: **1**.
- Omurga kilidi: T239/T240 (VA-152-kombinasyon dahil) yeniden okunmadı.
- Kural: YIKIM≠RESTORASYON geçerli (kondroitinaz ile kesim ≠ ARSB ile C4S-restorasyonu).

## SINIFLANDIRMA
- Tür: kombinasyon-yokluk kaydı (negatif av).
- Kapsam: retinoid + ARSB/sülfataz + kondroitin/PNN kesişiminde C4S-gerilemesi + ağırlık/gıda sonlanımı taşıyan kombinasyon kolu.
- Sonuç sınıfı: **bulunamadı**.

## TASARIM
- Europe PMC `search` + `EXT_ID` doğrulama (REST, JSON).
- İlk 25 lite-kayıt başlık taraması (kombinasyon-kolu / in vivo ağırlık-gıda filtresi).
- Web: `intranasal ARSB / galsulfase beyin` program-kayıt durumu + ClinicalTrials.gov API `query.term=intranasal+ARSB`.
- PMID geri-çekme notu: Europe PMC `pubType` + `retract` dize taraması.

## VERİ
- Geniş küme (71) ilk-25 taraması: başlıklar kanser-nanotaşıyıcı (kondroitin-sülfat modifiye lipozom/prodrug/Golgi), kıkırdak-ECM derlemesi, duktus-derlemesi, NCCIT glikokonjugat, IPM-yüzey gerilimi, P19/Golgi/karaciğer-fibrozis eksenli işler; **hiçbirinde retinoid×ARSB kombinasyon kolu + C4S-gerilemesi + ağırlık/gıda sonlanımı yok**.
- En yakın in-vitro temas (aday DEĞİL): PMID **40551682** — Ghiasi ve ark., Curr Stem Cell Res Ther 2026; hiPSC + forskolin/retinoik-asit indüksiyon + kondroitin-4-sülfat + kondroitinaz; 7./14. gün nöral gen/protein artışı (NSE, MAP-2, β-tubulin III, Oligo-2, GFAP). İn-vivo yok; C4S-gerileme ölçümü yok; ağırlık/gıda yok.
- ARSB-daraltma tek isabeti: PMID **30026549** — Tang ve ark., Sci Rep 2018; ARSA-psödodeficiency varyantları + hipertansiyon/KBH GWAS (Aborijin Avustralyalı). ARSA (≠ARSB); retinoid müdahalesi yok; C4S/PNN yok; ağırlık/gıda yok. VA-156 ile ilgisiz.
- İntranazal-ARSB: ClinicalTrials.gov API `totalCount: 0`. Kayıtlı intranazal-ARSB programı/doz-yol bilgisi **yok**. Mevcut ARSB programları IV: NCT03173521 / EudraCT 2016-002328-10 (AAV2/8.TBG.hARSB tek IV infüzyon; düşük 6e11 / orta 2e12 / yüksek 6e12 gc/kg) ve haftalık IV galsulfase ERT. İntranazal kanıt yalnızca genel burun-beyin derlemeleri + US8609088B2 (2012, genel lizozomal-enzim intranazal patenti; ARSB'ye özgü doz-yol yok).
- PMID doğrulama: 40551682 ve 30026549 Europe PMC REST `EXT_ID` ile döndü (başlık/yazar/dergi eşleşti). Kayıtlarda `pubType: Journal Article / research-article`; `retract` dizesi yok, geri-çekme notu görülmedi.

## VERİDEN ÇIKARDIĞIMIZ (K6 + K7)
- K6 (ölçülen): 71'lik başlık-kümesinde VA-156 ölçütünü karşılayan Fig/Tab yok; ARSB-daraltması 1 ilgisiz kayda düşüyor; intranazal-ARSB kayıt sayısı 0.
- K7 (ölçülmeyen/çıkarım yasağı): bu yokluk, "retinoid+ARSB sinerjisi yoktur" kanıtı değildir; yalnızca bu tek dizede aday çıkmadığını söyler. Kondroitinaz-verisini ARSB-etkisi gibi okuma (YIKIM≠RESTORASYON ihlali olur).

## YAZAR İDDİASI
- Ghiasi ve ark. (40551682): C4S+kondroitinaz kombinasyonu izole kullanımlara göre nöral farklılaşmayı güçlendirir.
- Tang ve ark. (30026549): ARSA-PD varyantları T2D/hipertansiyon/renal kantitatif özelliklerle ilişkili (ARSA; ARSB değil).
- MeuSIX/AAV-ARSB yazarları: tek IV AAV2/8 ile karaciğerden sistemik ARSB; intranazal iddia yok.

## ZAYIFLIKLAR
- Başlık-özet (TITLE_ABS) avı; tam-metinde geçen kombinasyonlar yakalanamaz.
- İlk-25 tarama + daraltma mantığı; 71 kaydın tamamı Fig/Tab düzeyinde tek-tek açılmadı (görev tek-dize tavanı).
- İntranazal-web taraması kayıt/patent düzeyinde; doz-yol farmakokinetiği yok.
- T239/T240 kilit nedeniyle VA-152 kombinasyon literatürüyle çapraz okuma yapılmadı.

## BAĞLANTILAR
- Europe PMC sorgu izi: `TITLE_ABS:(retinoid OR "retinoic acid" OR isotretinoin) AND TITLE_ABS:(arylsulfatase OR ARSB OR "chondroitin" OR PNN)` → hitCount 71; ARSB-daraltma → hitCount 1 (PMID 30026549).
- PMID 40551682 DOI: 10.2174/011574888x365326250610113501. PMID 30026549 DOI: 10.1038/s41598-018-29279-9; PMCID PMC6053446.
- NCT03173521; EudraCT 2016-002328-10; US8609088B2.
- H31-Eksen-2 için çıkarım: intranazal-ARSB doz-yol dayanağı bu avda üretilemedi; kombinasyon kolu adayı yok → bulunamadı kaydı.
