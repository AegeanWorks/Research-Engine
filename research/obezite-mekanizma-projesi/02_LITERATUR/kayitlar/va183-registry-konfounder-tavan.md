# VA-183 — Registry / Panel + Konfounder / Tavan (tek tarama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-183 registry
- Arama dizesi: ClinicalTrials.gov: (bisphenol OR BPA OR BPS) AND (weight OR BMI OR obesity)
- Erişim tarihi: 2026-11-04
- Kapsam: Yalnızca bu kayıt; defter/ledger/Z-skoru/senteze dokunulmadı
- Kurallar: K1 (her satır kaynaklı: NCT/PMID/CDC-belge no); K8 (tavan her satırda)

## SINIFLANDIRMA
- Tür: registry/panel doğrulaması + konfounder/tavan taraması
- Kol-1: Registry (ClinicalTrials.gov kilo-ilişkili) + NHANES kimyasal paneli (BPA/BPS analit dönem + LOD)
- Kol-2: Konfounder/tavan (BPS-ikame tavanı + tek-spot ölçüm + konserve-gıda konfounderı)
- Kanıt düzeyi: kayıt + yöntem dokümanı + gözlemsel (nedensellik yok)

## TASARIM (iki-kol)
- Kol-1 yöntemi: ClinicalTrials.gov üzerinde yukarıdaki arama dizesi ile NCT kaydı tarandı; birincil sonlanımı kilo olan kayıt arandı. CDC NHANES EPH/EPHPP dokümanları ve 2013–2014 panel makalesi ile analit dönemi ve LOD doğrulandı. — Tavan: arama yalnızca ClinicalTrials.gov web/API kaydı ile sınırlı; sonuç yayını taraması PubMed ile sınırlı.
- Kol-2 yöntemi: BPS-ikame, tek-spot idrar değişkenliği ve konserve-gıda konfounderı için PMID'li kaynaklar tarandı; her bulgu için geri çekme notu PubMed'de arandı. — Tavan: tam sistematik derleme değil, tek-dize hedefli tarama.
- Doğrulama: PMID/NCT numaraları PubMed/ClinicalTrials.gov kaydından doğrulandı; erişilemeyen bulgu TASLAK + K12f olarak işaretlendi. — Tavan: tam-metne erişilemeyen sonuç yoruma alınmadı.

## VERİ

### Tablo 1 — KOL-1: Registry / NHANES paneli
| # | Bulgu | Tavan (bu satırda geçerli) | Kaynak |
|---|-------|-----------------------------|--------|
| 1.1 | NCT03440307 (Intervention to Reduce BPA Exposure in Women): obez kadınlar (BMI >29.9, n=30), primer sonlanım 3-hafta açlık idrar BPA değişimi; kilo yalnızca sekonder (Change from Baseline Weight); BPS/BPF sekonder. Kilo-birincil kayıt DEĞİL. — Tavan: pilot fizibilite, n=30, 3 hafta, tek açlık spot idrar. | Tavan: n=30 pilot; kilo sekonder; genellenemez. | NCT03440307; PMID: 33436090 |
| 1.2 | NCT03771066 (BPA and Muscle Insulin Sensitivity): normal kilolu (BMI 18.5–24.9), 2×2 gün run-in + 4 gün diyet+BPA 50 µg/kg vs diyet+plasebo; sonlanım kas insülin duyarlılığı/karaciğer glukoz baskılanması. Kilo sonlanım değil, yalnızca dahil etme kriteri. — Tavan: 6 gün süpervizörlü yatılı ortam, kısa maruziyet. | Tavan: kısa süreli mekanistik deneme; kilo sonucu vermez. | NCT03771066 |
| 1.3 | NCT01573429 (BPA Controlled Exposure Study): sağlıklı non-obez 25–45 yaş, d-BPA 100 µg/kg oral/dermal PK çalışması; obezite/kilo sonlanımı yok (BMI ≤19 ve ≥35 dışlama). — Tavan: farmakokinetik amaçlı, obezite sorusuna cevap vermez. | Tavan: PK tasarımı; kilo-ilişkisi kurulamaz. | NCT01573429 |
| 1.4 | SONUÇ Kol-1: Taranan kayıtlarda kilo-birincil (bisphenol × weight/BMI/obesity) registry kaydı YOK; NCT03440307 en yakın kayıt ancak kilo sekonder. — Tavan: arama dizesi ve ClinicalTrials.gov kapsamı ile sınırlı sonuç. | Tavan: negatif bulgu yalnızca bu dize/kapsam için geçerli. | NCT03440307; NCT03771066 (doğrulama: 2026-11-04) |
| 1.5 | NHANES BPA paneli: 2003–2004 döngüsünden beri idrar BPA; LOD 2003–2012 döneminde 0.4 µg/L (ng/mL), 2013–2014 sonrası 0.2 µg/L; 6+ yaş 1/3 alt-örneklem spot idrar; <LOD değerine LOD/√2 ataması. — Tavan: kesitsel spot idrar, bireysel uzun-dönem maruziyetini vermez. | Tavan: kesitsel + spot; LOD döneme göre değişir. | CDC EPH_G (2011–2012) / EPA Biomonitoring Methods BPA 2021; PMID: 24316527 (yöntem) |
| 1.6 | NHANES BPS/BPF paneli: ilk kez 2013–2014 EPHPP_H döngüsünde (Environmental Phenols + Parabens + PP birleşimi); LOD: BPA 0.2, BPF 0.2, BPS 0.1 µg/L; saptanma 2013–2014: BPA %95.7, BPS %89.4, BPF %66.5. — Tavan: öncesi döngülerde BPS/BPF ulusal temsilî veri yok. | Tavan: 2013 öncesi BPS/BPF trendi kurulamaz. | CDC EPHPP_H (2013–2014) dokümantasyonu; PMC6028148 (NHANES 2013–2014) |

### Tablo 2 — KOL-2: Konfounder / tavan
| # | Bulgu | Tavan (bu satırda geçerli) | Kaynak |
|---|-------|-----------------------------|--------|
| 2.1 | BPS-ikame tavanı: Üreticiler BPA yerine BPS/BPF'ye geçti; BPS yapısal benzerlik nedeniyle benzer endokrin/obezojenik şüphe taşır; convenience örneklerde (2000–2014) BPA GM düşüş eğilimi + BPS saptanma sıklığı artışı gözlendi. — Tavan: BPA-azaltma müdahalesi BPS maruziyetini artırabilir (ikame kayması). | Tavan: gözlenen kayma nedensellik kurmaz; BPA-free daha güvenli demek değildir. | PMC7948051 (Ye ve ark., 2000–2014); PMC6028148; PMID: 24316527 |
| 2.2 | Tek-spot ölçüm tavanı: BPA gün-içi varyansı %70 (birey-arası %9, günler-arası %21); tek spot bireysel maruziyeti yanlış sınıflayabilir, ancak yemek/mesane zamanına rastgele büyük örneklemde popülasyon ortalamasını yansıtır. — Tavan: tek spot ile bireysel uzun-dönem çıkarımı yapılamaz. | Tavan: NHANES tipi tek spot yalnızca popülasyon düzeyi yoruma uygun. | PMC3223007 (Ye ve ark. 2011); PMID: 25575039 (ICC/TASLAK detayı K12f) |
| 2.3 | Konserve-gıda konfounderı: NHANES 2003–2008 (n=7669) 24-sa diyet hatırlatma: 1 konserve vs hiç → idrar BPA +%24 (%95 GA 1.11–1.38); 2+ konserve → +%54 (1.27–1.88); konserve içecek ilişkisiz; çorba/makarna/sebze-meyve alt-tipleri daha yüksek. — Tavan: kesitsel; konserve tüketimi hem BPA kaynağı hem diyet-kalite göstergesi (karıştırıcı). | Tavan: kesitsel ilişki nedensellik kurmaz; diyet düzeltmesi gerekir. | PMID: 27362993; PMCID: PMC5003675 |
| 2.4 | Konserve müdahale dinamiği: randomize çapraz (n=20) konserve vs taze: 2/4/6. saatte BPA farkı (p=0.001/<0.001/<0.001), pik 4. saatte (+%206), 24. saatte bazale dönüş; 2-günlük duplike-diyet çalışmasında konserve-diyet idrar atılımı 7.02 vs kontrol 1.89 µg/gün. — Tavan: kısa yarı-ömür; örnekleme saati sonucu değiştirir. | Tavan: hızlı klirens; zamanlama kontrolsüz spot sonuç yanıltır. | PMID: 31352597; PMID: 32371307 |
| 2.5 | Geri çekme taraması: Bu kayıttaki PMID/NCT seti (27362993, 31352597, 32371307, 33436090, 35169665, 24316527; NCT03440307/03771066/01573429) için 2026-11-04 PubMed sorgusunda geri çekme/retraction notice bulunamadı; bulunan geri çekmeler (örn. PMID 42486745, 33765099, 37739055) bu setle ilişkisiz farklı BPA makaleleridir. — Tavan: sorgu tarihiyle sınırlı negatif bulgu. | Tavan: negatif geri-çekme sonucu yalnızca sorgu tarihi/kapsamı için geçerli. | PubMed doğrulama 2026-11-04 (TASLAK + K12f: NCT03771066 sonuç yayını bu taramada tam-metin doğrulanamadı) |

## VERİDEN ÇIKARDIĞIMIZ
- Kilo-birincil bisphenol registry kaydı bu dizeyle bulunamadı; en yakın kayıt NCT03440307 ancak kilo sekonder — Tavan: yalnızca bu arama dizesi/kapsam için geçerli negatif bulgu.
- NHANES'te BPA 2003'ten beri izleniyor, BPS/BPF ulusal panelde yalnızca 2013–2014'ten itibaren var; öncesi ikame-trendi kurulamaz — Tavan: dönem-kısıtlı panel, LOD döneme göre değişir.
- Tek spot + konserve + ikame üçlüsü birlikte ele alınmadan BPA/BPS–kilo ilişkisi yorumlanamaz — Tavan: bu kayıt nedensellik iddiası taşımaz.

## YAZAR İDDİASI
- Hagobian ve ark. (PMID 33436090): 3-haftalık davranışsal müdahale obez kadınlarda fizibil bulundu; BPS'de tedavi×zaman etkisiyle düşüş sinyali görüldü, ancak küçük pilot olduğu için temkinli yorum gerekir — Tavan: n=30 pilot, etkinlik değil fizibilite iddiası.
- Hartle/Carwile ve ark. (PMID 27362993): konserve tüketimi idrar BPA ile ilişkili — Tavan: yazarlar kesitsel nedensellik iddiasında bulunmuyor.
- Ye ve ark. (PMC3223007/PMC7948051): tek spot popülasyon ortalaması için yeterli olabilir; BPA düşüş/BPS artış eğilimi convenience örneklemde gözlendi — Tavan: yazarlar temsiliyet ve nedensellik tavanını açıkça koyuyor.

## ZAYIFLIKLAR
- Registry kolu yalnızca ClinicalTrials.gov ile sınırlı; WHO ICTRP/EU-CTR taranmadı — Tavan: kapsama-tavanı, kayıt atlanmış olabilir.
- NHANES verisi kesitsel spot idrar; kreatinin düzeltmesi, seyreltme ve örnekleme saati değişkenliği taşır — Tavan: bireysel maruziyet çıkarımı yapılamaz.
- BPS/BPF için 2013 öncesi ulusal temsilî veri yok; ikame-tavanı öncesi-sonrası karşılaştırmayı kısıtlar — Tavan: trend iddiası convenience örnekleme dayanır.
- NCT03771066 sonuç yayını bu tek-dize taramada tam-metin doğrulanamadı (TASLAK + K12f) — Tavan: doğrulanamayan sonuç bu kayda alınmadı.

## BAĞLANTILAR
- https://clinicaltrials.gov/study/NCT03440307 — Tavan: kayıt bilgisi, sonuç yorumu yerine geçmez.
- https://clinicaltrials.gov/study/NCT03771066 — Tavan: protokol kaydı, etkinlik kanıtı değildir.
- https://clinicaltrials.gov/study/NCT01573429 — Tavan: PK çalışması, kilo sorusuna uygulanamaz.
- https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/EPHPP_H.htm — Tavan: dokümantasyon, yorum içermez.
- https://pubmed.ncbi.nlm.nih.gov/33436090/ — Tavan: pilot fizibilite makalesi.
- https://pubmed.ncbi.nlm.nih.gov/27362993/ — Tavan: kesitsel konserve-BPA ilişkisi.
- https://pubmed.ncbi.nlm.nih.gov/31352597/ — Tavan: kısa-dönem çapraz müdahale.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3223007/ — Tavan: değişkenlik/metodoloji makalesi.
