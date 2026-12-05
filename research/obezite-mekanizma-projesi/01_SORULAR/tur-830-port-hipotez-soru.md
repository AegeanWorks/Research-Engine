# T830 - Hipotez + soru katmanlari engine'a tasindi (37 hipotez, 73 soru; CLI mekanikleriyle)

#port #research-engine #hipotez #soru

| Yeni iddia | Serh dusulen | Kapanan borc | Oz-duzeltme |
|---|---|---|---|
| 3053 (D9) | T829 port surusunun katman-2 kalemi | Hipotez (37) + soru (73) katmanlari engine'de; sayimlar CLI ile dogrulandi | 1 (ayristirici H31-H36 kalin ID + S19.1b b-harfini kacirdi; kosu oncesi duzeltildi) |

## Yontem (yalniz CLI mekanikleri)
- Surucu: 08_ARACLAR/port_hypothesis_question.py; once kopyada (test3.db: soru 73/57 kapali, hipotez 37, integrity ok), sonra engine db backup (research.db.pre-hq-2026-12-05.bak) ile gercek DB'de ayni sayilar dogrulandi.
- Hipotezler: aday-mekanizma-envanteri.md §A tablosu H01-H30 + kalin-ID'li H31/H36 + karttan H37 (toplam 37). statement='<Hid>: <ad> [<model>]'; criterion='Z1=.. Z7=..; Sinif: <ilk cumle> (envanter <Hid>)'; guven sezgisi: Kuvvetle dogrulandi 0.8 / ELENDI 0.1 / surucu-degil-belirtec 0.3 / diger 0.5. H08 (ELENDI) hypothesis outcome REFUTED ile kapatildi.
- Sorular: soru-haritasi.md §0 cerceve + §2 kapanmis tabloleri bilesik (ayni ID'de kapanmis hali tercih); S19.1/S19.1b kendi satirlarindan. Toplam 73 tekil soru, 57'si question close ile kapatildi (kalan 16 acik: cerceve + S19.1/1b veri-acigi dahil).
- Hipotez-soru baglantilari bu partide KURULMADI (envanterlerde guvenilir esleme yok; uydurulmayacak).

## Dogrulama
- Kopya + gercek DB: question list --research r_000002 = 73 (57 closed), hypothesis list = 37, db integrity ok (iki DB'de de).
- Birim testler: tests/test_port_hq.py (kalin ID, elendi, guven sezgisi, bolum baglami, S19.1b) 2/2 OK.
- Tam test takimi + kontrol bu turun kapanisinda kosulur (bak. commit govdesi).

## Sinirlar ve sonraki parti
1. Dosya aynasi: VA raporlari/betikler/ciktilar, tur kayitlari, sentez (00-OZET) ve defter md dosyalari research-engine/research/obezite-mekanizma-projesi/ altina PROVENANCE manifestiyle kopyalanacak (sonraki tur). Ham XPT indirmeleri (veri/ham, gitignored) aynaya GIRMEZ - manifestte dislama kaydi dusulur.
2. Port durumu: claim (3049) + hipotez (37) + soru (73) engine'de. Defter 3053. satir sonrasi artimli eklenir (surucu state resume).
3. research-engine reposuna yine commit atilmadi (kullanici refactor'i suruyor); DB degisiklikleri yedekli calisma agacinda.

## Kendi hatalarim
Ayristirici ilk kosuda H31-H36 kalin ID'lerini ve S19.1b b-harfini kacirdi; sayimlar envanter beklentisiyle (37 hipotez) karsilastirilarak yakalandi, DB'ye hicbir sey yazilmadan duzeltildi.
