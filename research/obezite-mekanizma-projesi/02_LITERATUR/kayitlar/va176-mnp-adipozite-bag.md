# VA-176 MNP × Adipozite Bağı (prospektif/kesitsel-bağ)

## KÜNYE
- Tarih: 2026-11-04 / VA-176 bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:(microplastic OR nanoplastic) AND TITLE_ABS:(BMI OR obesity OR adiposity OR "body weight") AND TITLE_ABS:(prospective OR cohort OR longitudinal OR cross-sectional)`
- Hit: 11 (2026-11-04, `resultType=core`, `pageSize=25`)
- Doğrulama: PMID'ler Europe PMC REST ile çekildi (`search?query=` + `EXT_ID:` tekil); `isRetracted` / `commentCorrectionList` tarandı — geri çekme kaydı yok
- Kapsam: Yalnızca maruziyet-matrisi + izlem-süresi + sonlanım üçlüsünü taşıyanlar Fig/Tab düzeyinde; kesitsel ayrı-satır, prospektif öncelikli

## SINIFLANDIRMA
- Prospektif-bağ: 0 (bu dizide gerçek prospektif MNP→adipozite insidans kaydı yok)
- Kesitsel-ayrı-satır (üçlüyü taşıyan tek kayıt): Zhen-2026 Ma'anshan — PMID 41604981
- Elenenler: derlemeler (Vadher-2026 PMID 42465169; Liu-2026 PMID 42620600; Yang-2026 PMID 41552974), karaciğer-kesiti (Lu-2026 PMID 42644005, sonlanım BMI değil kovaryat), sperm-kesiti (Zhang-2024 PMID 39342804, sonlanım sperm), fare-nanoplastik (PMID 40252413), diğer 4 kayıt adipozite-sonlanımsız
- KESİTSEL≠PROSPEKTİF: kohort-adı geçmesi prospektif sayılmaz; tek-zamanlı idrar+BMI = kesitsel

## TASARIM
- Kaynak: yukarıdaki tek dize, Europe PMC REST. Omurga yeniden okunmadı.
- Dahil: Zhen H ve ark. 2026, Environ Int, DOI 10.1016/j.envint.2026.110109, PMID 41604981 — Ma'anshan Birth Cohort'tan 10 yaşında n=1080 tek-zamanlı ölçüm (kohort-çerçeveli kesitsel)
- Polimer-ayrımı kuralı: PE/PP/PS/PET ayrı-satır (aşağıda VERİ'de)

## VERİ
- Matris: idrar, Laser Direct Infrared (LDIR), 19 MP tipi; genel saptanma %91,1, en yüksek PTFE %49,9
- İzlem: 0 yıl (10 yaş tek ölçüm; boy+kilo ile BMI / BMI z-skoru eşzamanlı)
- Sonlanım: BMI, BMI z-skoru, overweight/obezite (lojistik + lineer + RCS + Quantile g-computation)
- Polimer-satırlar (özet düzeyi, cinsiyet-ayrımlı):
  - PE: erkek overweight/obezite OR 1,156 (%95 GA 1,048–1,274); kız OR 1,226 (1,126–1,335)
  - PP: özet metninde anlamlı OR raporu yok (19 tip içinde tarandı)
  - PS: özet metninde anlamlı OR raporu yok
  - PET: özet metninde anlamlı OR raporu yok
  - Diğer (aynı kayıttan, karıştırılmasın): PAM erkek OR 1,278 (1,159–1,409); PA kız OR 1,150 (1,055–1,252); küçük-boyut MP erkek OR 1,114 (1,007–1,233); PTFE erkek BMI z β 0,052 (0,003–0,101)
- Doğrulama: `EXT_ID:41604981` → `hitCount=1`, `source=MED`, `inEPMC=N/inPMC=N`, retraction alanı yok

## VERİDEN ÇIKARDIĞIMIZ
- Üçlüyü taşıyan tek kayıt kesitseldir; prospektif MNP→adipozite insidansı bu dizide boş.
- Sinyal polimer-spesifik ve cinsiyet-ayrımlı: PE iki cinsiyette de overweight/obezite ile pozitif; PP/PS/PET için özet-düzey sinyal yok.
- Fig/Tab düzeyi bu kayıtta tamamlanmadı (özet-düzeyi; tam-metinde Tab/Fig çekimi gerekir).

## YAZAR İDDİASI
- "Erken-yaşam MP maruziyeti ile çocuk BMI/BMI z arasında anlamlı cinsiyet-spesifik ilişkiler var." (nedensellik iddiası yok; kesitsel tasarım)

## ZAYIFLIKLAR
- Tek-zamanlı idrar MP: geçici maruziyet-vekil, zaman-içi değişkenlik + dış kontaminasyon riski; tam-metot teyidi yok.
- Kohort-çerçeveli kesitsel: temporalite kurulamaz (ters-nedensellik açık).
- Tek-dize + özet-düzeyi: 11 isabetin tam-metni taranmadı; PP/PS/PET null'ları özet-sessizliği olabilir.
- Diyet/SES/UPF gibi kalıntı-karıştırıcılar bu kayıtta skorlanmadı.

## BAĞLANTILAR
- VA-176 bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; defter/ledger/Z-skor/senteze dokunulmadı.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dize + `EXT_ID:41604981` tekil-doğrulama)
