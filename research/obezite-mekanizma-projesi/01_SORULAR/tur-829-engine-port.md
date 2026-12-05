# T829 - Tum defter research-engine'a CLI mekaniklariyle tasindi (3049 claim, dogrulandi)

#port #research-engine #T829

| Yeni iddia | Serh dusulen | Kapanan borc | Oz-duzeltme |
|---|---|---|---|
| 3052 (D9) | T827 hukumundeki A-sinifi edinim kalemi (defter -> engine) | Defterin tamami engine'de: 3049 claim + 1 research + 1 source | 2 surucu duzeltmesi (quote/source kurallari + exe dogrudan cagri) |

## Yontem (yalniz engine mekanikleri)
- Kullanici talimati: engine icine dokunmadan, mekanikleriyle yaz. Tum yazmalar research-engine CLI ile: research add (r_000002), source add (s_000049, tek defter kaynagi), claim add x3049, claim verdict x1985. Dogrudan SQL yazimi YOK; sayac/kimlik/hash-zinciri engine'in kendi uretimi.
- Esleme: metin=defter iddia hucresi (markdown-temizlenmis, azami 6000kr); quote=ilk cumle (yalniz empirical - engine kurali); locator=iddia-defteri.md:<satir> (iddia N); basis=defter kaynak hucresi. Hukum->durum/guven: kanitli PROVEN/0.8, olasi speculation+UNVERIFIED/0.5, celiskili UNKNOWN/0.3, curutuldu RETRACTED/0.1, diger UNKNOWN/0.4, backfill UNVERIFIED/0.2.
- Once KOPIYA kosuldu ve dogrulandi (sayimlar + integrity + spot show), sonra gercek DB engine db backup ile yedeklendi (research.db.pre-port-2026-12-05.bak) ve ayni surucu gercek DB'ye kosuldu. Surucu: 08_ARACLAR/port_research_engine.py (artimli state: 07_ANALIZ/cikti/research-port-state.json; manifest: research-port-manifest.json).

## Dogrulama (gercek DB, engine CLI ile)
- claim list --research r_000002: toplam 3049; PROVEN 1317, UNKNOWN 651, RETRACTED 17, UNVERIFIED 1064 (defter hukum dagilimiyle birebir).
- db integrity: ok (foreign_key_violations bos).
- Spot: c_000197 (iddia 1) PROVEN 0.80 empirical, locator+quote dogru, latest verdict kayitli.
- research list: r_000001 endogenous-fructose (mevcut) + r_000002 obezite-mekanizma-projesi (yeni).
- Kopya kosumu ayni sayilari verdi (once kopya, sonra gercek - iki asamali).

## Sinirlar ve sonraki adimlar
1. Bu port DEFTER claim katmanidir. Hipotezler (H01-H36), sorular (S00/S01/S19), VA raporlari/betikler/ciktilar, tur dosyalari ve sentez henuz engine'de DEGIL; sirayla: hypothesis/question CLI ile hipotez-soru katmani, dosya aynasi (research/obezite-mekanizma/ + PROVENANCE) tasinacak (T827 sinif A/B isleri).
2. Port anlik goruntudur (3049 satir anindaki HEAD). Sonraki defter satirlari ayni surucuyle artimli eklenir (state dosyasi resume eder; locator tekilligi korur).
3. research-engine deposuna bu oturumda commit ATILMADI (kullanicinin refactor calismasi suruyor; DB degisikligi calisma agacinda, yedekli). Obezite tarafi bu committe kayit altinda.

## Kendi hatalarim
1. Engine dogrulama kurallarini (non-empirical'da quote/source yasagi) kosu sirasinda ogrendim; surucu her seferinde kosu oncesi duzeltildi, bozuk kayit DB'ye girmedi (once kopya). 2. .cmd sarmalayicisi metin kacislarini bozdu; dogrudan .exe cagrilarina gecildi (ayni binary, kabuk yok).
