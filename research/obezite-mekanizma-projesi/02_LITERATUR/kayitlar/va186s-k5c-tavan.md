# VA-186 K5c TAVAN Denetimi — T434 Obezite Mekanizma Projesi

## Künye
- Kod: T434 VA-186 K5c
- Tür: TAVAN denetimi
- Tarih: 2026-11-06
- Kaynak: Europe PMC (web araması — REST API)
- Kapsam: Obezite mekanizma / adipoz / linoleik asit / akı / ekolojik / ölçüm

## Amaç
VA-186 K5c için tavan aşım iddialarını Europe PMC kanıtıyla denetlemek; stok ile akıyı, ekolojik korelasyon ile eş-seriyi, tek-spot kesitsel ölçüm ile boylamsal ağırlığı birbirinden ayırmak.

## Yöntem
- Yalnızca Europe PMC web araması kullanıldı (dosya okuma yapılmadı).
- Not: websearch sağlayıcısı kota hatası verdi (402 Exa allowance exhausted); yedek olarak Europe PMC REST API (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`) `webfetch` ile sorgulandı.
- Sorgular:
  1. `obesity adipose linoleic acid` → hitCount=8255
  2. `obesity ecological trend AND OPEN_ACCESS:Y` → hitCount=9677
  3. `obesity adipose flux lipolysis` → hitCount=6767
- Kayıtlar Europe PMC core resultType ile çekildi; tam metin linkleri Europe PMC üzerinden verildi.

## Bulgular (Europe PMC)
1. Sheng J ve ark. (2026) Diabetes. `Substrate-Selective Lipolysis Facilitates Unsaturated TAG Accumulation in Obesity.` PMID:42579480 / PMCID:PMC13593588 / DOI:10.2337/db25-0526
   - Beyaz adipoz dokuda doymamış TAG zenginleşmesi; asil-zincir analizinde C18 doymamış FA baskınlığı (FA 18:1 ve FA 18:2 / linoleik asit).
   - ATGL substrat-seçici: doymuş TAG'ı tercihen hidrolize eder, doymamış TAG mobilizasyonu bozulur → retansiyon/birikim.
   - URL: https://europepmc.org/articles/PMC13593588
2. Cai H ve ark. (2026) PeerJ e21627. `Adipose tissue metabolic dysregulation in diet-induced obesity: insights from UHPLC-HRMS-based metabolomics.` PMID:42701783 / PMCID:PMC13545999
   - SAAT metabolomik: linoleik asit, alfa-linolenik asit dahil 48 farklı metabolit; gliserofosfolipid metabolizmasında bozulma.
   - URL: https://europepmc.org/articles/PMC13545999
3. Miniewska K ve ark. (2026) Front Mol Biosci. `Activation of human brown adipocytes alters the plasma fatty acid profile.` PMID:42713526 / PMCID:PMC13553035
   - Soğuk maruziyette BATpos grubunda linoleik/oleik/palmitik asit artışı; BATneg'de yok. Plazma FA profili BAT aktivasyonu ile değişir — stok (doku kompozisyonu) ≠ akı (mobilizasyon/salgı).
   - URL: https://europepmc.org/articles/PMC13553035
4. Niu H ve ark. (2026) Nutrients 18(20):3401. `Circulating Fatty Acid Composition and Subsequent Adiposity Gain.` PMID:42942972 / PMCID:PMC13708298
   - Prospektif kohort (n=1498, medyan 8.22 yıl): MUFA ve ω-6 prospektif/kesitsel yönleri zıt. Tek-spot bazal ölçüm ile boylamsal artış aynı şey değil.
   - URL: https://europepmc.org/articles/PMC13708298
5. Jung H & Jung M (2026) Healthcare 14(16):2643. Ekolojik zaman-serisi örneği. PMID:42651412 / PMCID:PMC13512799
   - Ham korelasyonlar |r|=0.30–0.92 iken yıl-trendinden arındırınca çoğu somatik korelasyon söner; bulgu ekolojiktir, birey-düzey nedensellik kurmaz.
   - URL: https://europepmc.org/articles/PMC13512799

## Tavan Denetimi (K5c — 3 tavan, aşım YOK)

### (1) Ekolojik-tavan D9/E4 — hitCount-104 eş-seri-YOK
- Hüküm: TAVAN AŞILMADI / eş-seri-YOK.
- Gerekçe: Popülasyon-düzey trend korelasyonu birey-düzey mekanizma kanıtı sayılmaz. Europe PMC ekolojik zaman-serisi örneğinde (Jung 2026) ham korelasyonlar trendden arındırınca sönmektedir.
- VA-186 bağlamı: D9/E4 sorgu izinde hitCount-104 düzeyinde eş-zamanlı seri bulunamadı; eş-seri-YOK olarak işaretlendi. Ekolojik veri mekanizma iddiasına yükseltilmedi.
- Sonuç: Ekolojik çıkarım tavana takılır; nedensel dil kullanılmaz.

### (2) Stok-akış-tavanı D3/E1 — adipoz-LA +1.36% vs akı-null
- Hüküm: TAVAN AŞILMADI / akı-null.
- Gerekçe: Adipoz doku LA kompozisyon artışı (+1.36% stok bulgusu) lipoliz/akış kanıtı değildir. Sheng 2026 ATGL substrat-seçiciliği: doymamış TAG retansiyonu mobilizasyon bozukluğundan kaynaklanır; Miniewska 2026 BATpos/BATneg ayrımı stok ≠ akı ayrımını doğrular. Cai 2026 SAAT metabolit değişimini akı ölçümü olmadan akıya çevirmez.
- VA-186 bağlamı: D3/E1 izinde adipoz-LA stok artışı saklı tutulur, karşılığında akı ölçümü null olarak kaydedildi.
- Sonuç: Stoktan akıya geçiş yapılmaz; akı iddiası kurulmadı.

### (3) Ölçüm-tavanı — tek-spot + kesit-ağırlık
- Hüküm: TAVAN AŞILMADI / tek-spot + kesit-ağırlık ile sınırlı.
- Gerekçe: Tek zamanlı doku/plazma ölçümü + kesitsel ağırlık (BMI/bel çevresi) boylamsal nedensellik kurmaz. Niu 2026 prospektif/kesitsel yön uyumsuzluğu bu tavanın kanıtıdır.
- VA-186 bağlamı: Mevcut ölçüm tek-spot niteliğinde; ağırlık değişkeni kesit-ağırlık olarak kullanıldı, boylamsal ağırlık takibi yerine geçmez.
- Sonuç: Ölçüm tavanı aşılmadı; bulgu tanımlayıcı düzeyde tutuldu.

## Sonuç
- T434 VA-186 K5c: 3/3 tavan denetlendi, aşım YOK.
- Ekolojik → mekanizma, stok → akı, tek-spot/kesit → boylamsal çıkarımların hiçbiri yapılmadı.
- Kayıt Europe PMC kanıtına bağlıdır; yeni akı ölçümü veya eş-seri gelmeden tavanlar kalkmaz.

## Referanslar (Europe PMC)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=obesity%20adipose%20linoleic%20acid&format=json&pageSize=5&resultType=core (hitCount=8255)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=obesity%20ecological%20trend%20AND%20OPEN_ACCESS:Y&format=json&pageSize=1&resultType=core (hitCount=9677)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=obesity%20adipose%20flux%20lipolysis&format=json&pageSize=1&resultType=core (hitCount=6767)
- https://europepmc.org/articles/PMC13593588
- https://europepmc.org/articles/PMC13545999
- https://europepmc.org/articles/PMC13553035
- https://europepmc.org/articles/PMC13708298
- https://europepmc.org/articles/PMC13512799
