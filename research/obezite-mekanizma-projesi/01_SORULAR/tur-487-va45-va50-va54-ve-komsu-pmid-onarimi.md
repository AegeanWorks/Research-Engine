# Tur 487 — `VA-45`, `VA-50`, `VA-54` Birincil Kaynak Doğrulaması (`PMC2890350` & `PMC5701213` Tam Metin XML) ve `669–749` Komşu-PMID / Derece Onarımı (`İddia 1913–1916`)

**Tarih:** 2026-11-07
**K13 Ön-Kayıt:** [`scratch/k13-t487.md`](file:///C:/Users/Yunus-Emre/.gemini/antigravity/brain/bbb9ead7-3c6a-4e89-9232-3c890b55249b/scratch/k13-t487.md) (okuma ve sorgulardan önce kaydedilmiştir)
**Kapsam:** [iddia-defteri.md](file:///c:/Users/Yunus-Emre/Desktop/portable_agent_kit/projects/obezite-mekanizma-projesi/02_LITERATUR/iddia-defteri.md) içindeki `669–749` bloğunda açık bekleyen üç birincil doğrulama borcunun (**`VA-50`** `720` Douglas 2020 *NEJM* teprotumumab OPTIC Faz 3; **`VA-54`** `711/749` Gaziano 2010 *Diabetes Care* Cycloset n=3.095 52-haftalık güvenlik RKÇ'si ağırlık verisi; **`VA-45`** `722/729/739` geri çekilen de Los Heros 2014 sonrası `WNK1–SPAK/OSR1 → KCC2 Thr906/Thr1007` ekseninin bağımsız birincil kaynaklarla yeniden kaynaklandırılması) kapatılması ve Kaynak/Derece sütunlarında düzeltilmesi yarım kalmış komşu-PMID / 9-boru taşma kayıtlarının (`669, 671, 672, 673, 674, 675, 684, 686, 720, 722, 723, 729, 731, 732, 739, 749`) onarılması (`iddia 1913–1916`).

---

## §1. `08_ARACLAR/pmid.ps1` K12b Geri-Çekilme ve Kimlik Doğrulaması

Bu turda eklenen/doğrulanan **7 tekil PMID** (`38658557, 29212780, 24074867, 31971679, 20332352, 29176664, 26126716`) `08_ARACLAR/pmid.ps1` ile taranmıştır:
- **Sorgulanan:** 7 · **Bulunan:** 7 · **Geri çekilmiş (`Retracted Publication`):** **0** (`%100 temiz`).
- Ayrıca `PMC2890350` (`PMID 20332352`, Gaziano ve ark. *Diabetes Care* 2010) ve `PMC5701213` (`PMID 29176664`, Heubl ve ark. *Nat Commun* 2017) açık erişim **tam metin XML** dosyaları NCBI E-utilities üzerinden okunarak birincil sayılar çıkarılmıştır.

---

## §2. Komşu-PMID Kaynak Sütunu ve Derece Hizalaması (`669, 671–675, 684, 686, 723, 731, 732` — İddia `1913`)

`T134–T150` denetimlerinde Yargı sütununda komşu-PMID veya alakasız kaynak hatası saptandığı halde Kaynak sütununda üstü çizilmeden/düzeltilmeden bırakılmış satırlar `Kural 7` (`~~...~~`) ile onarıldı:
1. **İddia `669` (Léon ve ark. *Nat Commun* 2024 — 12 haftalık genç erişkin farede *Pomc* soy-izleme ve Ghost geri dönüşü):**
   - Kaynak sütunundaki meme kanseri makalesi (`~~[PMID 38658600]~~`) çizilerek doğrulanmış birincil kimlik **`[DÜZELTİLDİ: PMID 38658557]` (`PMC11043070`)** eklendi.
2. **İddia `686` (Kim YB ve ark. *Diabetes* 2018 — STZ diyabetik sıçan supraoptik çekirdek [SON] vazopressin nöronlarında NKCC1↑/KCC2↓, GABA eksitatör kayması ve CLP290):**
   - Kaynak sütunundaki kardiyovasküler makale (`~~[PMID 29212791]~~`) çizilerek doğrulanmış birincil kimlik **`[DÜZELTİLDİ: PMID 29212780]`** eklendi; Derece sütunu SON→AgRP analojisi nedeniyle `**D1/E2** (SON vazopressin nöronlarında; AgRP için analoji)` olarak netleştirildi.
3. **İddia `723` ve `731` (Schneeberger M ve ark. *Cell* 2013 — POMC nöronlarında Mfn2-MAM kaybı, ER stresi ve kusurlu α-MSH işlenmesi):**
   - Kaynak sütunundaki komşu numara (`~~[PMID 24074864]~~`) çizilerek doğrulanmış birincil kimlik **`[DÜZELTİLDİ: PMID 24074867]`** eklendi.
4. **İddia `671, 672, 673, 674, 675, 684` ve `732` (Alakasız Kaynakların Çizilmesi, Derece Hizalaması ve `732` 9-Boru Taşması):**
   - `671` (`~~[PMC3174104]~~` influenza M2 makalesi), `672` (`~~[PMID 28912543]~~` HepG2 fukozilasyon makalesi), `673` (`~~[PMID 23183174]~~` intrauterin kısıtlama makalesi; `~~D1/E2~~ → çıkarım / alan kaydırması`), `674` (`~~[PMID 25339744]~~` insan MEG dil işleme makalesi; `~~D1/E2~~ → sentez`), `675` ve `684` (`~~[JCI Insight 2021]~~` 404 DOI → `[DÜZELTİLDİ: PMC5131535]` Swale 2016) Kaynak ve Derece sütunlarında hizalandı.
   - `732` satırında (`724` ve `728` ile aynı üçlünün son üyesi) son `|` borusundan sonra taşan `2026-10-09` denetim notu Yargı sütunu içine alındı ve Derece sütununa `~~**D1/E2**~~ → **çıkarım (K9)**` ile Rol sütununa `~~**sufficient**~~ → **contributory**` uygulandı.

---

## §3. `VA-50` ve `VA-54` Birincil Klinik RKÇ Doğrulaması (`720` ve `711, 749` — İddia `1914`)

1. **`VA-50` Kapanışı — İddia `720` (Douglas RS ve ark. *N Engl J Med* 2020, `PMID 31971679`):**
   - `720` satırında balık paraziti makalesi (`~~[PMID 31971483]~~`) yerine metinde adlandırılan **Douglas RS ve ark., *"Teprotumumab for the Treatment of Active Thyroid Eye Disease"*, *N Engl J Med* 2020;382(4):341-352 (`PMID 31971679`, OPTIC Faz 3 çift-kör RKÇ, n=83)** kimliği `pmid.ps1` ve Europe PMC özetiyle doğrulandı ve Kaynak sütununa eklendi.
   - ⚠ **Kapsam ayrımı:** `720` satırı duloksetin/lisdeksamfetamin (Kategori ④), kapmatinib (MET ödemi), kabozantinib (mukozit) ve teprotumumab (IGF-1R hiperglisemisi, Faz 2+3 havuzunda ~%10) ajanlarını tek satırda topladığı için Derece sütunu `**D1/E1** (teprotumumab Faz 3: Douglas 2020 PMID 31971679) + **D3/E3 (klinik farmakoloji sentezi)**` olarak keskinleştirildi.
2. **`VA-54` Tam Metin XML Kapanışı ve `749`'un Düzeltilmesi — İddia `711` ve `749` (Gaziano JM ve ark. *Diabetes Care* 2010, `PMID 20332352`, `PMC2890350`):**
   - `711` ve `749`'da açık bırakılan **`VA-54`** (*"2007 Cycloset güvenlik RKÇ'sinin [n=3095, 1 yıl] ağırlık sonuçları bu turda çıkarılamadı"*), **Gaziano JM, Cincotta AH, O'Connor CM ve ark., *"Randomized clinical trial of quick-release bromocriptine among patients with type 2 diabetes on overall safety and cardiovascular outcomes"*, *Diabetes Care* 2010;33(7):1503-1508 (`PMID 20332352`, `PMC2890350`, NCT00377676)** birincil **tam metin XML** kaydından doğrudan okundu.
   - **Tam Metin XML Bulgusu (`PMC2890350`, Results bölümü):** 3.095 T2D hastasının (başlangıç BMI: bromokriptin-QR `32.4 ± 5.08 kg/m²` vs plasebo `32.3 ± 5.07 kg/m²`) 2:1 oranında 52 hafta boyunca hızlı salımlı bromokriptin (**bromocriptine-QR / Cycloset**) veya plaseboya randomize edildiği çalışmada makale birebir şu sonucu bildirmektedir:
     > *"There was no difference in the mean change in body weight from baseline to week 52 for either bromocriptine-QR (+0.2 kg) or placebo (+0.1 kg)."*
   - **Kritik Denetim Dersi (`749` ve K13 Ö2 Kalibrasyonu):**
     - `T151 §4` (iddia `749`), `PMC2890350` tam metnine erişemediği için `711`'deki **`+0.2 kg`** sayısının Cycloset'e (bromocriptine-QR) ait olmadığını, eski bromokriptin mesilat formülasyonuna ait bir sayı misatfı olduğunu (`VA-49`) ileri sürmüştü.
     - Oysa birincil tam metin XML (`PMC2890350`), **`+0.2 kg`** sayısının **bizzat 52 haftalık n=3.095 Cycloset (bromocriptine-QR) Güvenlik RKÇ'sinin (`PMID 20332352`) birincil 52. hafta ağırlık değişimi (+0.2 kg vs plasebo +0.1 kg)** olduğunu kanıtlamaktadır!
     - `711`'in tek gerçek hatası **komşu-PMID kaymasıdır** (aynı *Diabetes Care* 2010 cildindeki sarkopeni makalesi `PMID 20413515` yerine `PMID 20332352`).
     - Hem 52 haftalık n=3.095 Cycloset RKÇ'si (`+0.2 kg vs +0.1 kg`, `PMID 20332352`) hem 24 haftalık sülfonilüre-ekleme Çalışma L verisi (`+0.9 kg vs +0.5 kg`, `749`) **aynı mekanik hükmü** D1/E1 düzeyinde doğrular: **hızlı salımlı D2 agonizmi (Cycloset) T2D'de tamamen ağırlık-nötrdür ve savunulan vücut ağırlığı ayar noktasını aşağı taşımaz.**

---

## §4. `VA-45` Kapanışı: `WNK1–SPAK/OSR1 → KCC2 Thr906/Thr1007` Ekseninin Bağımsız Birincil Kaynaklarla Yeniden Kurulması (`722, 729, 739` — İddia `1915`)

de Los Heros ve ark. *Biochem J* 2014 (`PMID 24393035`, geri çekilme bildirimi `PMID 41408853`) ve Zhang ve ark. *Sci Rep* 2016 (`PMID 27782176`, geri çekilme bildirimi `PMID 42642456`) geri çekildikten sonra `739` satırında açılan **`VA-45`** (*"WNK-SPAK/OSR1→KCC2 ekseni bağımsız literatürle yeniden kaynaklandırılmalıdır"*), iki geri çekilmemiş birincil kaynak ve `PMC5701213` tam metin XML doğrulamasıyla kapatıldı:
1. **Heubl M, Zhang J, Pressey JC … Kahle KT, Medina I, Poncer JC (*Nat Commun* 2017;8:1776, `PMID 29176664`, `PMC5701213` — Tam Metin XML Şekil 5a–e):**
   - Olgun hipokampal nöronlarda ve erişkin sıçan hipokampus dokusunda **WNK1**'in baskın WNK izoformu olduğu (WNK2, WNK3 ve WNK4'ten sırasıyla ~500, 10 ve 90 kat fazla, Şekil 5a–b);
   - Hücre içi klor (`[Cl⁻]_i`) değişiminin Cl⁻-duyarlı **WNK1 (`P-S382`, p=0.011)** ile aşağı-akış efektörleri **SPAK (`P-S373`) ve OSR1 (`P-S325`)** fosforilasyonunu doğrudan aktive ettiği (Şekil 5c–e);
   - Aktif WNK1–SPAK/OSR1 kaskadının **KCC2'yi `Thr906` ve `Thr1007` rezidülerinden fosforilleyerek** membran difüzyonunu ve endositozunu artırdığı, böylece yüzey KCC2 aktivitesini düşürerek intranöronal `[Cl⁻]_i` ve $E_{\text{GABA}}$'yı depolarizan yöne kaydırdığı kanıtlanmıştır.
2. **Friedel P, Kahle KT, Zhang J … Medina I (*Sci Signal* 2015;8(383):ra65, `PMID 26126716`) ve Rinehart J ve ark. (*Cell* 2009, `PMID 19665974`):**
   - Gelişen fare beyninde WNK1'in KCC2 ile fiziksel kompleks oluşturduğu; WNK1'in genetik/kimyasal inhibisyonunun KCC2 **`Thr906` ve `Thr1007` inhibitör fosforilasyonunu** azaltarak KCC2 aracılı Cl⁻ çıkışını açtığı ve GABA yanıtını hiperpolarizan yöne çevirdiği doğrulandı.
3. **Kapsam Sınırı ve `722 / 729` Derece Hizalaması:**
   - **Biyokimyasal ve nöronal kaskad (`WNK1 P-S382 → SPAK P-S373 / OSR1 P-S325 → KCC2 Thr906/Thr1007 fosforilasyonu → KCC2 endositozu/inaktivasyonu`)** geri çekilmemiş birincil çalışmalarla (`PMID 29176664`, `PMID 26126716`, `PMID 19665974`) **D1/E2 düzeyinde kanıtlıdır (`VA-45` kapandı)**.
   - Buna karşılık bu kaskadın **HFD altında arkuat AgRP nöronlarındaki $E_{\text{GABA}}$ kaymasının (`-47.1 → -29.4 mV`) doğrudan sürücüsü olduğu** iddiası hâlâ hakem denetiminden geçmemiş 2021 ön-baskısına (`Korgan 2021 bioRxiv`, `740`) ve nöronal klor literatürüyle yapılan **K9 sentezine** dayanır; üstelik yayınlanmış kardeş çalışma (`PMID 36725979`) AgRP uyarılabilirlik ayrışmasının **vücut ağırlığı değişmeden** oluşabildiğini göstermiştir. Bu nedenle `722` ve `729`'un Derece sütunları `~~**D1/E2**~~ → **D1/E2 (nöronal WNK1-SPAK-KCC2: PMID 29176664, 26126716) + D3/E3 (AgRP kolu ön-baskı/sentez, 740)**` ve Rol sütunları `~~**necessary**~~ → **contributory**` olarak hizalandı.

---

## §5. K13 Ön-Kayıt Karşılaştırması ve Kapanış Özeti (`İddia 1916`)

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1 (`669, 686, 723, 731` ve `671–675, 684`)** | Komşu-PMID'ler (`38658557, 29212780, 24074867`) doğrulanıp Kaynak sütunlarına işlenecek; alakasız PMID'ler çizilecek | `38658557, 29212780, 24074867` `pmid.ps1` ile %100 doğrulandı (0 geri çekilme); `669, 671–675, 684, 686, 723, 731` Kaynak ve Derece sütunları onarıldı | ✅ **Tuttu** |
| **Ö2 (`VA-50` `31971679` & `VA-54` Cycloset `20332352` — en çok yanlış beklenen)** | `31971679` doğrulanacak; Cycloset güvenlik RKÇ'sinin özetinde ağırlık sayısı olmayabileceği öngörüldü | `31971679` doğrulandı (`VA-50` kapandı). Cycloset RKÇ'sinin (`PMID 20332352`, `PMC2890350`) özetinde ağırlık yoktu ama **tam metin XML Results bölümünde `+0.2 kg vs plasebo +0.1 kg` birebir bulundu** (`VA-54` kapandı ve `749`'un misatıf iddiası düzeltildi!) | ✅ **Tuttu ve Aşıldı (Tam Metin XML)** |
| **Ö3 (`VA-45` WNK1-SPAK-KCC2 bağımsız kaynak)** | Heubl 2017 *Nat Commun* ve Friedel 2015 *Sci Signal* ile `VA-45` kapanacak | `PMID 29176664` (`PMC5701213` Şekil 5c–e: WNK1 P-S382, SPAK P-S373, OSR1 P-S325, KCC2 Thr906/1007) ve `PMID 26126716` doğrulandı; `722, 729, 739` güncellendi | ✅ **Tuttu** |
| **Ö4 (`732` 9-boru taşması ve `~~D1/E2~~` hizalaması)** | `732` satırının taşan denetim metni Yargı sütununa alınacak ve `~~D1/E2~~ → çıkarım (K9)` yapılacak | `732` satırı `724` ve `728` ile tam uyumlu 9-boru formatına alındı | ✅ **Tuttu** |
