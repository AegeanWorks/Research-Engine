# VA-178 Bırakma × Kilo-Alım Prospektif-Bağ — Tek Arama Kaydı

## KÜNYE
- Tarih: 2026-11-04
- VA: VA-178 prospektif (bırakma × kilo-alım)
- Arama-dizesi: `TITLE_ABS:("smoking cessation" OR "quit smoking") AND TITLE_ABS:("weight gain" OR BMI OR obesity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial)`
- Kaynak: Europe PMC REST `https://www.ebi.ac.uk/europepmc/webservices/rest/search`, `resultType=core`, `pageSize=25`
- Hit: 704 (2026-11-04 sorgusu, ilk 25 kayıt tarandı; dönen/isabit prospektifler elendi)
- Doğrulama: PMID'ler Europe PMC REST `EXT_ID:` ile tek-tek doğrulandı; geri-çekme (retraction) notu YOK
- Kurallar: K1 (birincil-kaynak önceliği); K8 (üçlü: bırakma-tanımı + izlem-süresi + sonlanım zorunlu); K12f tavanı (bu kayıt Ledger/Z-skoru/senteze yazmaz)
- Dil: Türkçe

## SINIFLANDIRMA
- Tür: prospektif-bağ taraması (joint-series + kohort + RKÇ-sekonder)
- Kapsam: Fig/Tab düzeyinde sayı verenler (Flegal-PAF, Aubin-meta, Tian-Çin, vareniklin-RKÇ'leri dahil)
- Hariç: kesitsel, vaka-kontrol, protokol-dışı derleme, tedavi-kümesi-etkisini popülasyon-kanıtı gibi sunanlar

## TASARIM
1. **Aubin ve ark. 2012 BMJ, PMID:22782848, PMCID:PMC3393785** — Meta-analiz (62 RKÇ).
   - Bırakma-tanımı: prolonged abstinence (12 aya kadar, biyokimyasal doğrulamalı alt-küme dahil).
   - İzlem: 1/2/3/6/12. ay.
   - Sonlanım: başlangıçtan kilo değişimi (kg) + dağılım (Fig2/Tab2).
   - Doğrulama: Europe PMC hit=1, `isOpenAccess=Y`; comment sadece `Comment in: PMID:22782849 (editoryal)`; geri-çekme YOK.
2. **Tian ve ark. 2015 Obes Rev, PMID:26114839, DOI:10.1111/obr.12304** — Prospektif kohortların sistematik derleme+meta-analizi (35 kohort).
   - Bırakma-tanımı: baseline'da içici → follow-up'ta bırakmış (≥3 ay sonra ölçüm).
   - İzlem: ≥3 ay, değişken (uzun izlem = heterojenite kaynağı).
   - Sonlanım: mutlak kilo/BMI değişimi + devam-edenlere karşı fark (Tab2/Fig2).
   - Not: Erratum `PMID:27612637` (2016, başlık yazım düzeltmesi, veri değişikliği YOK); geri-çekme YOK.
3. **Flegal ve ark. 1995 NEJM, PMID:7565970, DOI:10.1056/nejm199511023331801** — NHANES III ulusal örneklem (n=5247, 35+ yaş), 10-yıllık retrospektif ağırlık + prospektif prevalans çıkarımı.
   - Bırakma-tanımı: son 10 yılda bırakmış vs halen içen vs hiç içmemiş.
   - İzlem: 10-yıllık kilo farkı.
   - Sonlanım: fazla kilo (overweight) prevalans artışı + fazla kilo artışı (kg) (Tab2/Tab3).
4. **Çin kanıtı (CHNS paneli, EHB 2021; Grossman-Saffer zinciri)** — Within-individual (fixed-effect) panel.
   - Bırakma-tanımı: birey-içi statü değişimi (içiyor → bırakmış).
   - İzlem: CHNS dalgaları (yıllar).
   - Sonlanım: kg + overweight/obez prevalansı (Tab2). Tian Asya alt-grubu ile aynı yönde.
5. **Vareniklin RKÇ'leri (kilo = sekonder/güvenlilik sonlanımı):**
   - Gonzales ve ark. JAMA 2006, **PMID:16820546**; Jorenby ve ark. JAMA 2006, **PMID:16820547** (12 hf tedavi + 52 hf izlem; birincil: 9-12. hf sürekli abstinans).
   - EAGLES Anthenelli ve ark. Lancet 2016, **PMID:27116918** (çift-kör, plasebo/bupropion/nikotin bandı karşılaştırmalı; birincil: nöropsikiyatrik güvenlik).
   - Bırakma-tanımı: sürekli 4-hafta abstinansı (CO-doğrulamalı); İzlem: 12/24/52. hf; Sonlanım: kilo değişimi advers-olay/ek tablolarda. Europe PMC'de her üçü hit=1; geri-çekme YOK.
6. **2025-2026 dönen/isabit prospektif taraması (ilk-25'ten, üçlüsü tam olmayanlar — dışlama gerekçesiyle):**
   - PMID:42160746 (bırakma + kilo-değişimi → demans, prospektif kohort); PMID:42321476 (bırakma-sonrası kilo-değişimi → kalça-kırığı, nationwide kohort); PMID:41077255 (bırakma + bırakma-sonrası kilo-değişimine göre tabakalı T2D riski, SR-meta); PMID:40401536 (post-cessation weight-management trialında kilo-değişim paternleri, eksploratuvar); PMID:41464453 (ZESCA/EVITA/E3 sekonder-analiz derlemesi). Üçlü (tanım+süre+sonlanım) Fig/Tab düzeyinde vermedikleri için omurgaya alınmadı.

## VERİ
- Aubin (tedavisiz bırakanlar, random-effects): 1.ay +1.12 kg (0.76-1.47); 2.ay +2.26 (1.98-2.54); 3.ay +2.85 (2.42-3.28); 6.ay +4.23 (3.69-4.77); 12.ay +4.67 (3.96-5.38). 12.ay dağılım: %16 kilo-kaybı, %37 <5 kg, %34 5-10 kg, %13 >10 kg. Farmakoterapi alt-grupları (NRT/bupropion/vareniklin/egzersiz) benzer.
- Tian (63,403 bırakan / 388,432 içmeye-devam): bırakanlarda ortalama +4.10 kg (2.69-5.51); BMI +1.14 (0.50-1.79). Devam-edenlere karşı düzeltilmiş fark: +2.61 kg (1.61-3.60); BMI +0.63 (0.46-0.80). Alt-grup: Kuzey-Amerika >> Asya; uzun-izlemde fark büyür.
- Flegal 1995: bırakmaya-atfedilebilir 10-yıllık fazla artış (devam-edenlere kıyasla): erkek +4.4 kg, kadın +5.0 kg. Hiç-içmemişe karşı overweight'e geçiş OR: erkek 2.4, kadın 2.0. Prevalans-artışına katkı: erkeklerde 9.6 puanın 2.3 puanı, kadınlarda 8.0 puanın 1.3 puanı.
- Çin CHNS: bırakma +0.329 kg (ortalamanın %0.51'i); overweight/obez prevalansında anlamlı değişim YOK.
- Vareniklin Faz-3: 9-12. hf sürekli abstinans ~%44 (vareniklin) vs ~%18 plasebo vs ~%30 bupropion-SR; 9-52. hf ~%22-23 vs ~%8-10 vs ~%15-16. Kilo-artışı tedavi-koluna göre ayrışmaz (Aubin alt-grup bulgusuyla tutarlı).

## PAF-TAVANI (ayrı satır — popülasyon-kanıtı DEĞİL, tedavi-kümesi-etkisi DEĞİL)
- Flegal 1995 tavanı: erkeklerde overweight artışının ~1/4'ü, kadınlarda ~1/6'sı bırakmaya atfedilebilir; tamamı DEĞİL. Bu satır VA-178 nedensel-büyüklüğe tavan koyar, bireysel kilo-alım etkisini kanıtlamaz.

## VERİDEN ÇIKARDIĞIMIZ
- Bırakma → +2.6 ila +4.7 kg aralığında prospektif kilo-alım sinyali verir; etki ilk 3 ayda yoğunlaşır, 12 aya yayılır.
- Joint-series yokluğunda bile üç bağımsız tasarım (RKÇ-meta + kohort-meta + ulusal-kesit) aynı yön ve büyüklük mertebesinde birleşir.
- Coğrafya/izlem heterojenitesi (ABD > Asya; uzun-izlem > kısa-izlem) tavanı aşağı çeker; Çin'de prevalans-etkisi sıfıra yakındır.
- Tedavi-kolundan bağımsızlık (Aubin) + vareniklin RKÇ ikincil-sonlanımları, kilo-alımın ilaca değil bırakmaya bağlı olduğunu düşündürür.

## YAZAR İDDİASI
- Aubin: "Bırakma 12 ayda ortalama 4-5 kg aldırır, çoğu ilk 3 ayda; varyasyon büyüktür."
- Tian: "Bırakma devam-etmeye göre +2.6 kg aldırır; bölge/izlem heterojenitesi vardır; bırakmayı teşvik + kilo-kontrol stratejisi gerekir."
- Flegal: "Bırakma overweight prevalans artışının küçük bir kısmını açıklar; sağlık-yararı tartışmasızdır."
- Çin-CHNS: "Bırakma kiloyu mütevazı artırır; obezite-prevalansını oynatmaz."

## ZAYIFLIKLAR
- Aubin: RKÇ-katılımcıları (seçilmiş, motive); self-report + kayıp-veri; 12-ay sonrası seyrek; farmakoterapi-karşılaştırması dolaylı.
- Tian: kohort heterojenitesi yüksek (I² büyük); ölçüm-zamanı/izlem-tanımı değişken; rezidüel konfounder (diyet/aktivite değişimi) kontrolsüz; yayın-yanlılığı dışlanamaz.
- Flegal: tek-kesit NHANES'ten 10-yıllık geriye-dönük kilo; nedensellik kuramaz; konfounder ayarı sınırlı (yaş/sosyo-demografi/aktivite/alkol/parite).
- Çin: etki-boyutu küçük, genellenebilirlik sınırlı (Asya/CHNS örneklemi); birey-içi tasarım zamanla-değişen konfounderı temizlemez.
- Vareniklin RKÇ'leri: kilo birincil-sonlanım DEĞİL; abstinent-alt-kümede koşullu analiz (collider/seçim-yanlılığı riski); EAGLES'ta kilo tablosu advers-olay düzeyinde.

## BAĞLANTILAR
- VA-177 (emülsifier-sürücü) ile yöntem-kardeşliği: joint-series yokluğu + doz-tavanı mantığı burada da geçerli; VA-178'de doz-tavanı = Flegal-PAF satırı.
- Omurga-yeniden-okuma: Aubin Fig2 (aylara-göre-eğri) + Tian Fig2/Tab2 (bölge/izlem alt-grupları) + Flegal Tab2/Tab3 (cinsiyete-göre-atfedilebilir-pay) VA-178 sayısal-iskeleti kurar; vareniklin RKÇ Tab'ları tedavi-bağımsızlık kontrolüdür.
- Sonraki-iş (bu kayda DAHİL DEĞİL, Ledger'a dokunulmadı): cessation-trend + joint-series avı + Flegal-PAF tavanıyla T343 sentezi.
