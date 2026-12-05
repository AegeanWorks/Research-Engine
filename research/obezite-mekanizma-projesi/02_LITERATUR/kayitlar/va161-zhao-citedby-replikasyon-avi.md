# VA-161 — Zhao 2019 cited-by / replikasyon avı (tek makale + atıf-alan taraması)

## KÜNYE
- **Başlık:** Stimulation of histamine H4 receptor participates in cold-induced browning of subcutaneous white adipose tissue.
- **Yazarlar / yıl / dergi:** Zhao YX, Pan JB, Wang YN, Zou Y, Guo L, Tang QQ, Qian SW / 2019 / Am J Physiol Endocrinol Metab 317(6):E1158–E1171
- **DOI / PMID:** 10.1152/ajpendo.00131.2019 / 31550180
- **Doğrulama:** Europe PMC REST `search?query=EXT_ID:31550180` ile doğrulandı (2026-11-04; hitCount=1, kayıt PMID ile birebir eşleşti). Europe PMC kaydı: citedByCount=12, isOpenAccess=N, inEPMC=N, inPMC=N.
- **Erişim-durumu:** kapalı erişim (tam metin PMC'de yok; kayıt abstract + atıf-metadata düzeyindedir; omurga yasağı gereği tam metin yeniden okunmadı).
- **Geri çekme notu:** Europe PMC/PubMed kaydında geri çekme (retraction) işareti yok; yayın türü "journal article" olarak duruyor; "Zhao 2019 H4 browning retraction" aramasında geri çekme bildirimi bulunamadı.
- **Önemli künye düzeltmesi (K12):** Europe PMC/PubMed abstract ve MeSH kaydına göre bu çalışmanın deney sistemi **fare + C3H10T1/2 adipositleri**dir (MeSH: Animals; C3H10T1/2 hücre satırı geçiyor). Kayıtlı abstractta insan primer adiposit/explant geçmiyor. Dolayısıyla "insan adiposit H4 aktivasyonu" önermesi bu künyenin doğrulanmış kapsamı dışındadır; iddia 957'ye taşınırken bu mesafe korunmalıdır.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-161 L3

## SINIFLANDIRMA
- **İş türü:** L3 atıf-alan (cited-by) taraması — replikasyon/çürütme avı; yeni iddia üretmez.
- **D/E kodu:** öneri yok — ana oturum atayacak.
- **İlgili katman/hipotez kartı:** belirtilmedi — ana oturum atayacak.
- **Kural çapası:** K12 (birincil kaynak), K8 (mutlak + baz), K10 (tekrarlanabilirlik odağı). Yokluk kaydı K5 kuralı gereği bulgudur.

## TASARIM (cited-by sorgusu + tarama-kapsamı)
- **Birincil sorgu:** Europe PMC REST `MED/31550180/citations?format=json&pageSize=100` (2026-11-04) → 12 atıf-alan kayıt döndü.
- **Tamamlayıcı tarama:** Google Scholar/Makale araması: `"Stimulation of histamine H4 receptor participates in cold-induced browning" citing` + `histamine H4 receptor human adipocyte lipolysis browning 4-methylhistamine selective agonist`; OpenAlex W2976362256 (cited-by=14, mertebe tutarlı).
- **Dahil etme üçlüsü (aday eşiği):** (1) insan primer adiposit/explant + (2) selektif H4 ligandı (4-metilhistamin / JNJ 7777120 / VUF 8430 / OUP-16 vb.) + (3) fonksiyonel ölçüm (UCP1/PGC-1α/browning belirteci ve/veya lipoliz: gliserol/FFA/p-HSL). Hücre-hattı (3T3-L1, C3H10T1/2) veya fare-çalışması sayılmaz.
- **Kapsam dışı:** tam metin yeniden okuma yapılmadı (omurga yasağı); aday eleme abstract/Mesh/atıf-bağlam düzeyindedir.

## VERİ (aday-tablosu / yokluk-kaydı)
Europe PMC atıf-alan listesi (12 kayıt; hepsi Fig/Tab düzeyinde elendi):

| # | Atıf-alan çalışma (PMID) | Tür | Neden aday değil |
|---|---|---|---|
| 1 | Hu 2025, kerevit histamin metabolizması (41266882) | özgün, ilgisiz tür | adiposit yok, H4-fonksiyon yok |
| 2 | Xu 2026, mikroglial Hrh4-Alzheimer (41134085) | özgün, fare mikroglia | adiposit yok |
| 3 | Mirabent-Casals 2025, balık solungaç transkriptomiği (39426511) | özgün, ilgisiz | adiposit/H4-ligand yok |
| 4 | Sarg 2024, p38-mперьabolizma derlemesi (38797269) | derleme | yeni deney yok, yalnızca atıf |
| 5 | Liu 2022, epikardiyal adiposit mekanotransdüksiyon derlemesi (36589802) | derleme | Zhao'ya ref-100 olarak atıf; yeni H4 deneyi yok |
| 6 | Salazar-Tortosa 2022, kahverengi-yağ aday genleri (35534514) | biyoinformatik | H4-ligand/fonksiyon yok |
| 7 | Colleluori 2022, adipoz organı derlemesi (35044536) | derleme/kitap bölümü | yeni deney yok |
| 8 | Zhao 2021, retinoik asit-kas (34419449) | özgün, kas | adiposit H4 yok |
| 9 | Zhang 2021, IRX3-Ucp1 (33776928) | özgün, fare | H4-ligand yok |
| 10 | Leiva 2020, p38-ailesi derlemesi (33424765) | derleme | Zhao'ya ref-135 olarak atıf; yeni deney yok |
| 11 | Zou 2020, SCD1-lipid mobilizasyonu (32978274; aynı laboratuvar Qian/Tang) | özgün, fare scWAT | mekanizma SCD1; selektif H4 ligandı + insan primer koşulu yok |
| 12 | Ferreira 2020, antipsikotik-adipoz derlemesi (31672575) | derleme | yeni deney yok |

**En yakın tematik komşular (atıf-alan listesi dışı, üçlüyü bozan):**
- Finlin 2017 (PMID 28250021; Zhao-öncesi, cited-by değil): insan SC WAT mevsimsel bejleşme + mast-hücresi histamini → UCP1/lipoliz. Ancak ligand kolu mast-hücresi koşullu ortamı + H1 antagonisti klorfeniramin; selektif-H4 agonist/antagonist yok; in-vitro kol 3T3-L1 (fare hattı). Üçlünün (2) ve (1)-insan-primer bacakları tutmaz.
- Finlin 2019 (PMID 31209239): insan SC WAT soğuk-bejleşmesi + mast-hücresi degranülasyonu; H-reseptör alt-tipi ayrımı ve selektif-H4 fonksiyonel deneyi yok. Üçlü tutmaz.
- KSK-94 çalışması 2024 (dual H3/sigma ligand, sıçan obezite modeli): tür sıçan, ligand H4-selektif değil. Üçlü tutmaz.

**Yokluk kaydı (K5):** Yukarıdaki taramada, Zhao 2019'u **replike eden** (insan primer adiposit/explant + selektif-H4-ligandı + fonksiyonel browning/lipoliz ölçümü) veya **çürüten** bağımsız bir çalışma **bulunamadı**. Bu yokluk, yokluk-kuralı gereği bulgudur.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — K6 + K7 + çeviri)
- **Ne gösteriyor:** Zhao 2019'un atıf-alan literatürü derleme-anasitasyon ve ilgisiz-tür/alan çalışmalarından ibarettir; bağımsız H4-adiposit replikasyon hattı üretmemiştir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Atıf sayısı (12–14) tekrar kanıtı değildir; derlemelerin pasif atıfı fonksiyonel doğrulama sayılmaz. Finlin mast-hücresi çalışmaları "histamin-bejleşme"yi destekler ama H4-selektif mekanizmayı doğrulamaz; H4'e genelleme yapılamaz.
- **Nedensellik etiketi (K6):** atanmadı (bu kayıt replikasyon avıdır; nedensellik hükmü ana oturumundur) · **Gerekçe:** aday deney yokluğu — etiketlenecek yeni veri yok.
- **Ters nedensellik (K7):** uygulanabilir değil (deneysel replikasyon taraması; gözlemsel maruziyet-sonuç yönü yok).
- **İnsana çeviri mesafesi:** maksimum mesafe — kaynak çalışmanın kendisi fare + fare-hücre hattıdır; insan primer düzeyinde H4-fonksiyon verisi bu taramada da yoktur. İddia 957 insan-bağlamında kullanılacaksa çeviri boşluğu açık tutulmalıdır.
- **Mutlak + baz (K8) notu:** yokluk-kaydı olduğundan mutlak/baz sayısı üretilemez; bu, K8'in ihlali değil, veri-yokluğu beyanıdır.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Zhao 2019 abstract iddiası: H4R adipositlerde diğer üç reseptörden yüksek eksprese; soğuk-yanıtlı termogenez/lipoliz; scWAT H4R knockdown soğuk-etkisini kaldırır; selektif agonist 4MH scWAT esmerleşmesi, metabolik hız artışı, hipotermi toleransı ve C3H10T1/2 adipositlerinde esmerleşme/lipoliz yapar; aracı p38/ERK MAPK.
- Bu kayıt, iddianın doğruluğu hakkında hüküm vermez; yalnızca bağımsız insan-adiposit replikasyonunun bulunamadığını raporlar.

## ZAYIFLIKLAR VE UYARILAR
- Kapalı erişim (Europe PMC: inEPMC=N, hasPDF=N) → tam-metin Fig/Tab doğrulaması bu kayıtta yapılmadı; eleme abstract/metadata düzeyindedir.
- Europe PMC cited-by (12) ile OpenAlex cited-by (14) arasında 2 kayıt farkı vardır; fark Google-Scholar-tez/derleme kayıtlarından kaynaklanabilir — mertebe değişmez, sonuç değişmez.
- Finlin 2017/2019 ve KSK-94 değerlendirmeleri abstract/Mesh düzeyindedir; tam-metin taraması yapılmamıştır (görev kapsamı dışı).
- Geri-çekme taraması metadata + anahtar-kelime aramasıyla sınırlıdır; yayıncı sayfası düzeltme (corrigendum) kontrolü yapılmamıştır.

## BAĞLANTILAR (957'ye bağ + veri açığı)
- **957'ye bağ:** 957'nin dayandığı T244 omurgası (Zhao 2019) fare+hat verisidir ve bu taramada insan-primer düzeyinde bağımsız H4 replikasyonu bulunamamıştır → 957 insan-H4 önermesi desteksiz kalır; omurga-yasağı gereği 957'nin kendisi bu kayıtta yeniden puanlanmamıştır.
- **Veri açığı (kapatma reçetesi):** insan subkutan primer adiposit/explant + selektif-H4 agonisti (4MH) ± selektif antagonist (JNJ 7777120) + UCP1/PGC-1α ve gliserol/FFA lipoliz ölçümü içeren tek bir bağımsız çalışma; soğuk-öncesi/sonrası H4R ekspresyonu baz değeriyle birlikte raporlanmalıdır (K8).
