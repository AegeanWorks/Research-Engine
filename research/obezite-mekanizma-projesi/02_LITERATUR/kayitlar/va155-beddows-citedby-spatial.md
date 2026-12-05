# VA-155 — Beddows 2024 cited-by / SPATIAL-C4S takibi (tek makale + atıf-alan taraması)

## KÜNYE
- **Başlık:** Pathogenic hypothalamic extracellular matrix promotes metabolic disease.
- **Yazarlar / yıl / dergi:** Beddows CA, Shi F, Horton AL, Dalal S, Zhang P, Ling CC, Yong VW, Loh K, Cho E, Karagiannis C, Rose AJ, Montgomery MK, Gregorevic P, Watt MJ, Packer NH, Parker BL, Brown RM, Moh ESX, Dodd GT / 2024 / Nature 633(8031):914–922
- **DOI / PMID / PMCID:** 10.1038/s41586-024-07922-y / 39294371 / PMC11424483
- **Doğrulama:** Europe PMC REST `search?query=EXT_ID:39294371 AND SRC:MED&format=json&resultType=core` ile doğrulandı (2026-11-04; hitCount=1, PMID/DOI/başlık birebir eşleşti). Europe PMC kaydı: citedByCount=55, isOpenAccess=Y, inEPMC=Y, inPMC=Y, pubType=research-article. OpenAlex W4402585759: cited_by_count=65, is_retracted=false, type=article.
- **Erişim-durumu:** açık erişim (PMC11424483 mevcut) ancak omurga yasağı gereği tam metin yeniden okunmadı; bu kayıt yalnızca künye + atıf-metadata + aday-özet düzeyindedir.
- **Geri çekme notu:** Europe PMC/PubMed kaydında geri çekme işareti yok; publicationStatus=ppublish. Tek ilişkili kayıtlar: `Comment in` Nat Rev Drug Discov 2024;23(11):813 (PMID 39322721) ve News-and-Views Nat Rev Neurosci 2024;25(11):707 (PMID 39327492). OpenAlex `is_retracted=false`. "Beddows 39294371 retraction" aramasında geri çekme bildirimi bulunamadı.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-155 L3

## SINIFLANDIRMA
- **İş türü:** L3 atıf-alan (cited-by) taraması — SPATIAL-C4S yönünde bağımsız takip avı; yeni iddia üretmez.
- **D/E kodu:** öneri yok — ana oturum atayacak.
- **İlgili katman/hipotez kartı:** belirtilmedi — ana oturum atayacak.
- **Kural çapası:** K12 (birincil kaynak), K8 (mutlak + baz), K10 (tekrar odağı). Yokluk kaydı bulgudur.

## TASARIM (cited-by sorgusu + kapsam)
- **Birincil sorgu:** Europe PMC REST `MED/39294371/citations?format=json&pageSize=100` (2026-11-04) → 54 atıf-alan kayıt döndü (citationList; 5 preprint PPR + 49 MED).
- **Tamamlayıcı tarama:** OpenAlex `W4402585759` cited_by_count=65 (mertebe tutarlı; +11 fark indeks-kapsam/preprint farkıdır, sonucu değiştirmez). Europe PMC `search CITES` sözdizimi denemesi hitCount=0 döndü; geçerli iz `citations` endpointidir.
- **Dahil etme üçlüsü (SPATIAL-C4S aday eşiği):** (1) WFA-ötesi C4S-spesifik yöntem — anti-C4S antikoru (örn. 2B6/LY111/MAB2030 türevi) veya GAG-MS/glikomik + (2) karşılaştırıcı — lean vs DIO/db-db veya enzim/küçük-molekül müdahalesi + (3) ARC/AgRP düzeyinde kantitasyon — AgRP-kolokalizasyonlu IF veya AgRP-spesifik manipülasyonun istatistikli Fig/Tab karşılığı.
- **Bağımsızlık koşulu:** Beddows/Dodd/Loh ortak yazarlı çalışmalar bağımsız sayılmaz (aynı-lab kontrolü olarak notlanır).
- **Kapsam dışı:** Beddows tam-metni yeniden okunmadı (omurga yasağı); aday eleme Europe PMC core-özet/MeSH/DOI-özet + atıf-bağlam düzeyindedir.

## VERİ (aday-tablosu / yokluk-kaydı)
Europe PMC atıf-alan listesi (54/54 tarandı; 0/54 üçlüyü tutan bağımsız çalışma):

**En yakın tematik komşular (üçlüyü bozan — Fig/Tab eşiğinde elendi):**

| # | Atıf-alan çalışma | Tür / bağımsızlık | Üçlü neden tutmaz |
|---|---|---|---|
| 1 | Johansen vd. 2025 bioRxiv PPR1119115 `10.1101/2025.11.12.688143` — "Genetic and preclinical evidence implicating chondroitin sulfate as matritherapeutic target for T2D" | preprint, bağımsız (Clemmensen grubu) | (1) yok: sistemik CS farmakolojisi + 12 CS-geni genetiği; ARC/AgRP C4S-antikor veya MS-glkomik Fig/Tab yok. Etki: db/db kan-glukozu + DIO glukoz-toleransı/kardiyak klirens + GSIS/insülin-etkisi; hipotalamik-spatial kol yok |
| 2 | Li vd. 2026 Neuron 114(1):122–141.e5 (PMID 41125083) — FSTL1 | özgün, bağımsız | AgRP-spesifik (AgRP-neuron Fstl1 KO/overekspresyon) var ama (1) yok: mekanizma FSTL1-Akt-FoxO1; C4S-antikor/MS Fig/Tab yok. Europe PMC core ile doğrulandı |
| 3 | Onda vd. 2026 Nat Commun 17(1):8432 (PMID 42230648, PMC13478199) — SIK3 | özgün, **bağımsız değil** (Beddows CA + Dodd GT + Loh K ortak yazar) | NPY-neuron SIK3-KO + GLPG3970; (1) yok: C4S/WFA/AgRP-kolok Fig/Tab yok (özet/MeSH: SIK3-CRTC1/HDAC5-leptin/insülin). Aynı-lab devamı olarak notlandı |
| 4 | Aalling vd. 2026 Mol Metab 103:102300 (PMID 41371441) — FGF1 AgRP-subpopülasyon | özgün, bağımsız | (1) yok: transkripsiyonel AgRP-alt-tipleri; ECM/C4S-antikor/MS Fig/Tab yok |
| 5 | Buller vd. 2026 Mol Metab 112:102428 (PMID 42562142) — hipotalamik bariyer/oligodendrogenez | özgün, bağımsız | ARC/barrier var ama (1)+(3) yok: C4S-spesifik + AgRP-kolok kantitasyon yok |

**Kalan 49/54 kaydın grup-elemesi (mutlak + baz, K8):**
- Derleme/görüş/yorum: 24/54 (örn. Mendes 42663892, Kwok 42020548, Totaro 40728680, Sakata 41224655, Zhu 40254145, Blouet 41212988, Garcia-Caceres 39672886, Metz 41506241, Lewis 39327492, Crunkhorn 39322721) — yeni C4S-spatial deney yok, yalnızca pasif atıf.
- AgRP/hipotalamus-metabolizma ilgili ama ECM-spatial yok: 6/54 (örn. Li-yukarıda, Aalling, Onda, Buller, Li-Zhao Selenoprotein-F 42450566, Wu tiroid-atlası 40302247).
- PNN/ECM genel (korteks/hipokampus/kalp dışı-hipotalamus): 8/54 (örn. Reichelt 41571987 hipokampal-PNN, Chaunsali 41122803 CA2-PNN, Statoulla 41698927 organoid-ECM, Jin 41155465 Tenascin-C derlemesi) — ARC-AgRP-C4S üçlüsü yok.
- İlgisiz tür/alan (DRG-nöropati, overactive-bladder, kitosan, HOMA-IR epidemiyolojisi vb.): 11/54 — adiposit/hipotalamus-C4S yok.
- Toplam: 5 yakın + 49 grup = 54/54 elendi; bağımsız SPATIAL-C4S takipçisi 0/54.

**Aday PMID doğrulaması (Europe PMC REST):** 41125083 hitCount=1 (Neuron, FSTL1/AgRP); 42230648 hitCount=1 (Nat Commun, SIK3/NPY); Johansen PPR1119115 Europe PMC preprint-koleksiyonunda + bioRxiv DOI ile eşleşti; üçünde de geri-çekme işareti yok.

**Yokluk kaydı:** Yukarıdaki 54-kayıt taramada, Beddows'u SPATIAL-C4S yönünde takip eden (WFA-ötesi C4S-antikor/MS + karşılaştırıcı + AgRP-kolokalizasyonlu kantitasyon üçlüsünü tutan) bağımsız bir çalışma **bulunamadı**. Tarama-iz yukarıdadır.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Beddows atıf-alanı (55 Europe PMC / 65 OpenAlex mertebesi) derleme-anasitasyon + komşu-hipotalamus (FSTL1/SIK3/FGF1) + sistemik-CS (Johansen) çalışmalarından ibarettir; WFA-ötesi C4S-spatial hatta bağımsız replikasyon üretmemiştir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Atıf sayısı tekrar kanıtı değildir; derlemelerin pasif atfı + AgRP-geçen ama ECM-içermeyen çalışmalar C4S-spatial doğrulama sayılmaz. Johansen sistemik-CS glisemik etkisi ARC-C4S-spatial etkisi demek değildir; Li-FSTL1 AgRP-spesifitesi C4S-kolokalizasyonu demek değildir.
- **Nedensellik etiketi:** atanmadı (bu kayıt cited-by avıdır; hüküm ana oturumundur) · **Gerekçe:** üçlüyü tutan aday veri yok.
- **Ters nedensellik:** uygulanabilir değil (deneysel-takip taraması).
- **İnsana çeviri mesafesi:** değerlendirilemedi (aday spatial veri yok; mesafe hükmü ana oturumundur).
- **Mutlak + baz (K8) notu:** 0/54 bağımsız SPATIAL-C4S takipçisi (Europe PMC citations endpoint, 2026-11-04); OpenAlex 65 mertebesi sonucu değiştirmez. Yokluk beyanı K8 ihlali değildir.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Beddows 2024 abstract iddiası: ARC perinöral-net metabolik hastalıkta artar/yeniden-şekillenir; PNN bozulması (enzimatik/küçük-molekül) insülin-erişimini artırır, nöronal insülin-direncini tersine çevirir, metabolik sağlığı iyileştirir; ARC-ECM-yeniden-şekillenmesi temel mekanizmadır.
- Bu kayıt, iddianın doğruluğu hakkında hüküm vermez; yalnızca SPATIAL-C4S yönünde bağımsız takipçinin bulunamadığını raporlar.

## ZAYIFLIKLAR VE UYARILAR
- Eleme Europe PMC core-özet/MeSH/başlık + DOI-özet düzeyindedir; kapalı-erişim adaylarda (örn. Li 41125083: inEPMC=N) tam-metin Fig/Tab doğrulanmadı.
- Europe PMC cited-by (54 liste / 55 sayaç) ile OpenAlex (65) farkı indeks-kapsam + preprint sayımındandır; mertebe değişmez, 0-sonucu değişmez.
- Johansen değerlendirmesi bioRxiv özet + preprint-metadata düzeyindedir; hakemli-sürüm takibi yapılmamıştır.
- Geri-çekme taraması metadata + anahtar-kelime ile sınırlıdır; yayıncı corrigendum sayfası ayrıca kontrol edilmedi.

## BAĞLANTILAR (omurga-no'ya bağ + veri açığı)
- **Omurgaya bağ:** VA-155 omurgası (Beddows 2024, PMID 39294371) için SPATIAL-C4S yönünde bağımsız takipçi 0/54 → WFA-ötesi C4S-spatial katman desteksiz kalır; omurga-yasağı gereği omurganın kendisi bu kayıtta yeniden puanlanmamıştır.
- **Veri açığı (kapatma reçetesi):** ARC kesitinde anti-C4S (2B6/LY111 eşdeğeri) veya GAG-MS + lean-kontrole karşı DIO/db-db (veya arylsülfataz/müdahale) karşılaştırıcısı + AgRP-kolokalizasyonlu kantitasyon (hücre-başına yoğunluk + grup-istatistiği) içeren tek bağımsız çalışma; antikor-klon/sülfasyon-tipi + baz-değeri Fig/Tab'da raporlanmalıdır (K8, K10).
