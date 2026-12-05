"""The synthesis files must stay projections of the canonical ledger."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "08_ARACLAR"))

import sentez_uret as sentez  # noqa: E402


class SentezProjectionTest(unittest.TestCase):
    def test_markdown_cells_keep_escaped_pipe(self):
        row = r"| **1** | a \| b | L1 | D1 | — | yok | **kanıtlı** | S1 |"
        claims = sentez.parse_claims(row)
        self.assertEqual(claims[0]["claim"], "a | b")

    def test_verdict_and_grade_buckets(self):
        self.assertEqual(sentez.macro_bucket("**backfill-bekliyor**"), "backfill-bekliyor")
        self.assertEqual(sentez.macro_bucket("**çürütüldü (öncül)**"), "çürütüldü")
        self.assertEqual(sentez.macro_bucket("**çelişkili veri**"), "çelişkili")
        self.assertEqual(sentez.macro_bucket("**olası (sentez)**"), "olası/spekülatif")
        self.assertEqual(sentez.macro_bucket("**kanıtlı (kemirici)**"), "kanıtlı")
        self.assertEqual(sentez.grade_bucket("D1/E1 — insan"), "D1/E1")

    def test_ledger_projection_counts(self):
        claims = sentez.parse_claims(sentez.LEDGER.read_text(encoding="utf-8"))
        summary = sentez.summarize(claims)
        # T241: 942-946 added; 518/536 converted from backfill to verified.
        # T242: 947-951 (H3); T243: 952-956 (H2); T244: 957-960 (H4);
        # T245: 961 histaminergic module; T246: 962-966 (H17 antibiotics);
        # T247: 967-971 (H19 cesarean); T248: 972-976 (H20 breastfeeding);
        # T249: 977-981 (H21 maternal obesity/GDM); T250: 982-986 (H18 microbiota);
        # T251: 987-991 (H06 energy density); T252: 992-996 (H07 eating frequency);
        # T253: 997-1001 (H09 circadian/shift work); T254: 1002-1006 (H12 PFAS);
        # T255: 1007-1011 (H16 psychotropics); T256: 1012-1016 (H27 NNS);
        # T257: 1017-1021 (H14 pesticides/POPs); T258: 1022-1026 (H13 organotins);
        # T259: 1027-1031 (H29 adenovirus-36); T260: 1032-1036 (H15 micro/nanoplastics);
        # T261: 1037-1041 (H30 emulsifiers/additives); T262: 1042-1046 (H26 smoking decline);
        # T263: 1047-1051 (H22 birth weight/maternal age); T264: 1052-1056 (H28 hyperpalatability/advertising);
        # T265: 1057-1061 (H23 physical activity/NEAT); T266: 1062-1066 (H10 phthalates);
        # T267: 1067-1071 (H11 bisphenols); T268: 1072-1076 (H25 chronic stress/HPA);
        # T269: 1077-1081 (H32 basal metabolic rate decline); T270: 1082-1086 (H02 linoleic acid);
        # T271: 1087-1091 (H05 refined carbohydrate/glycemic load); T272: 1092-1096 (H03 fructose/added sugar);
        # T273: 1097-1101 (H04 protein dilution); T274: 1102-1106 (H35 iron load);
        # T275: 1107-1111 (H34 niacin/NNMT).
        # T276: 1112-1114 (S00.9 infant adiposity null series).
        # T277: 1115-1118 (S00.10 migrant generation: gradient + pace + youth reversal + synthesis).
        # T278: 1119-1124 (S01.6 plateau prodrome scales: Flint/Dakin/Hall/Niemeier/Drapeau + synthesis).
        # T279: 1125-1127 (S00.10 follow-up: HILDA duration + PERU incidence + selection synthesis).
        # T280: 1128-1131 (S01.11 stall components: Breit DLW band + Lichtman + Siroux + synthesis).
        # T281: 1132-1137 (S01.14 macro-preference distribution: phase-1 + CRAVE + Tronieri + TZP-DOM/Japan + Farr/K5 + synthesis).
        # T282: 1138-1143 (S01.16 cycle termination: SURMOUNT-4 + STEP-4/STEP-1-ext + NWCR/LookAHEAD + Arroyo/Dulloo + synthesis).
        # T283: 1144-1148 (S01.9 fructose-vs-matrix: Sievenpiper/TeMorenga + Kuzma + Hall-ED + GLP-1-gap + synthesis) + 1149 (NCT03500484 tabular-results correction).
        # T285: 1150-1155 (VA-180/VA-167 UPFxED: Robinson-ED + Barros/Gama + Fazzino/CSOD + SUN/NutriNet/UKB + K5 + synthesis).
        # T287: 1156-1161 (VA-188 fructose-biomarker + normal-dose: Tasevska/Ahern + Angelopoulos + TG/VAT + K5a/K5b + synthesis).
        # T288: 1162-1166 (VA-167 supply/portion: ERS-rerun + Rolls/Zlatevska + compensation + timing + synthesis).
        # T289: 1167-1171 (VA-01 lost window: 3-condition hunt + self-report ceiling + K5a/K5b + synthesis).
        # T290: 1172-1175 (VA-01-NHIS compute: EXE-blocked W1 + direction + K5m triple-lock + synthesis).
        # T291: 1176-1180 (S01.22 parallel session: dose-stratified positivity + adiposity-null + symptom-dissociation + test-ceiling + synthesis).
        # T292: 1181-1185 (VA-180 identification: Preston CDE + Costa mediation + substitution + twin-gap + synthesis).
        # T293: 1186-1190 (VA-181/H32 expenditure: Church/Archer/Ng + Speakman/Pontzer + compensation + Dorling-null + synthesis).
        # T294: 1191 (VA-66b access-negative: EIA HC6.1 blocked, recompute not run, VA open).
        # T296: 1192-1193 (VA-194 plateau-prodrome: trait-regain weak-consistent + measurement-set not validated + synthesis).
        # T295: 1194-1199 (peer VA-180-HPF: CSOD + ED-matched-RCT-gap + Forde + ad-chain + reward-reverse + synthesis; numbers from disk at T296 close).
        # T297: 1200-1204 (VA-192 infant: Emmerich <24mo null-extension + Daepp ITS + maternal-ladder + WIC-rebound-triple + synthesis).
        # T298: 1205-1206 (VA-197 termination: TTWP-timing + withdrawal-contrast + R1-uneliminated synthesis).
        # T299: 1207-1211 (VA-193 migrant: G2-peak + exposure-mixed + Riosmena-binational + K5b-nulls + synthesis) + 1212 peer S01.14 (Tronieri wanting-intake) + 1213 peer T300 VA-196 (dagilim-kapanis; diskteki haliyle).
        # T301: 1214-1215 (VA-194 Lillis-takip: ID-egim Fig + kuçukluk + quasi + kapanis-sentezi) -> T302'ye yeniden numaralandirildi (asagiya bak).
        # T302: 1214-1215 (VA-194 Lillis-takip: ID-egim + kapanis-sentezi) + peer T301 VA-195 satirlari 1216-1220 (diskteki haliyle).
        # T303: 1221-1222 (VA-196 supplement-avi: STEP-1/SURMOUNT-1 eklerinde %E-dagilim yok + olculmuyor-kapanis).
        # T304: 1223-1224 (VA-140 siyanur-bandi: Severi Fig + replike-edilmedi muhr + kapanis-sentezi).
        # T305: 1225-1226 (S01.2 kuyruk-trendi: siddetli monoton + segment + desen-sentezi).
        # T306: 1227-1231 (VA-168 ogun-sikligi: Popkin+Kant seriler + kohort-karisik + K5a-null + K5b-tanim-eseri + sicip-surucusu-oldu sentezi) + peer T307 S01.4 (1232-1233 yas-gradyan remap; diskteki haliyle).
        # T307: 1232-1233 (S01.4 yas-cinsiyet gradyani: hucre-egim + yeniden-haritalama sentezi; T306 T307-numarasi peer VA-168 turuna ait oldugundan T307'ye tasindi).
        # T308->T309: 1234-1235 (S01.1 cinsiyet-plato: paralel-surus + ayrisma-yok-negatif sentezi; peer T308-VA-169 dosyasi daha eski).
        # T308: 1236-1240 (VA-169 vardiya: toplam-duz + alt-grup-pozitif + K5a-null + K5b-secim + surucu-oldu sentezi).
        # T311: 1241-1242 (S01.2 kuyruk-surukleyici: yetiskin-kadin + K5-homojenlik + kapanis-kismi; T310 peer VA-162 turuna ait).
        # T310: 1243-1247 (VA-162 antibiyotik: seri-flat + kohort-sibling-sonumu + K5a-null + K5b-endikasyon + surucu-oldu sentezi).
        # T312: 1248-1249 (S01.3 GLP-1-baski: ust-sinir tek-haneli + kontaminasyon-oldu sentezi).
        # T313: 1250-1251 (S01.2 standardizasyon: yas-standardize + PIR-tabaka + desen-muhur sentezi).
        # T314: 1252-1253 (S01.4 yas-duyarlilik: 70+-ayrisim + standardizasyon-sentezi + saha-kapanis).
        # T315: 1254-1255 (S01.2 irk×SES-etkilesim: surukleyici-muhur + kapanis-kismi sentezi).
        # T316: 1256-1257 (S01.2 irk×yas-etkilesim: Meksika-kadin tum-bantlarda + harita-tamamlandi sentezi).
        # T317: 1258-1259 (S01.2 agirlik-duyarsizlik: ham=ağırlıklı + desen-muhur sentezi).
        # T318: 1260-1261 (VA-153 PMID-teyit + VA-144-152 envanter sentezi).
        # T319: 1262-1263 (VA-154 dalga-1: VA-144/145/146 Fig-kayit + IV-kolu-oldu sentezi).
        # T320: 1264-1265 (VA-154 dalga-2: VA-147/148/149 Fig-kayit + kosulsuz-oldu + katalog-duzeltme sentezi).
        # T321: 1266-1267 (VA-154 dalga-3: VA-150/151/152 Fig-kayit + iki-kosulsuz-olum + kapanis sentezi).
        # T322: 1268-1269 (VA-153 asimetri-teyidi: satir-durumlari + tutarlilik-savunmasi + kapanis-kismi).
        # T323: 1270-1271 (S01.2 alim-farki: ham=agirlik + falsifikator-ateslendi + olcu-tavani sentezi).
        # T324: 1272-1273 (S01.2 parite: yogun-marjda doz-yanit YOK + aday-eleme sentezi).
        # T325: 1274-1278 (VA-163 sezaryen: uc-seri + kohort-uclemesi + K5a-null + K5b-endikasyon + surucu-oldu sentezi; T310->T314->T325 tasindi, T314 peer).
        # T326: 1279-1283 (VA-164 emzirme: seri-karisik + RCT/sibling-null + K5a-ters + K5b-SES + surucu-oldu sentezi).
        # T327: 1284-1288 (VA-165 maternal: seri-artis + MoBa-ucgeni + MR-null + K5b-genetik + surucu-oldu sentezi).
        # T328: 1289-1293 (VA-166 mikrobiyota: tarihsel-transekt + FMT-toplam-null + K5a-engraftman + K5b-platform + surucu-oldu sentezi).
        # T330: 1294-1297 (VA-159 H3-agirlik: registry-sifir + Ali-akut-null + etiket-havuz + agirlik-kolu-kapanis sentezi; T329 VA-160 erisim-negatif, iddia yok).
        # T331: 1298-1301 (VA-161 H4-agirlik: registry-sifir + citedby-replikasyon-sifir/957-dogrulama + program-olumleri + agirlik-kolu-kapanis sentezi).
        # T332: 1302-1305 (VA-157 MCAS-seri: seri-sifir + kod-2016/kriter-2012 + kohort-sinyali-yok + yapisal-imkansizlik-kapanis sentezi).
        # T333: 1306-1309 (VA-156 retinoid-reversal: zincir-sifir + Schlotawa-in-vitro-tugla + toksisite-tavani + kaldiraç-olumu sentezi).
        # T334: 1310-1313 (VA-155 spatial-C4S: harita-sifir + teknik-takip-sifir + karsi-harita-sifir + cografya-yokluk-kapanis sentezi).
        # T335: 1314-1317 (VA-174 organotin: Rantakokko-tek-kohort + seri-sifir + K5a-tez-ayakta + AJAR-ara-hukum sentezi).
        # T336: 1318-1321 (VA-170 PFAS: makas+eklemli-sifir + Cardenas-plasebo + yeninesil-sifir + AJAR-ara-hukum sentezi).
        # T337: 1322-1325 (VA-171 psikotrop: eklemli-sifir + Gafoor-NNH59 + SATIETY-naif + surucu-olumu-kapanis sentezi).
        # T338: 1326-1329 (VA-172 NNS: eklemli-sifir + CARDIA-VAT + Fowler-Azadv + surucu-olumu-kapanis sentezi).
        # T339: 1330-1333 (VA-173 POP: makas+eklemli-sifir + CHAMACOS-erkek + guncelleme-tavani + AJAR-ara-hukum sentezi).
        # T340: 1334-1337 (VA-175 Ad-36: eklemli-sifir + Lin-Fig + prospektif-cekirdek + surucu-olumu-kapanis sentezi; T339 sira-cakismasi duzeltmeli).
        # T341: 1338-1341 (VA-176 MNP: eklemli-sifir + Marfella-KV + prospektif-adipozite-sifir + AJAR-ara-hukum sentezi; T340 sira-cakismasi duzeltmeli).
        # T342: 1342-1345 (VA-177 emulgator: eklemli-sifir + prospektif-insan-sifir + Chassaing-fare-tavani + surucu-olumu-kapanis sentezi).
        # T343: 1346-1349 (VA-178 sigara-birakma: eklemli-sifir + Flegal-PAF-tavani + Aubin-Tian-bireysel + surucu-olumu-kapanis sentezi).
        # T344: 1350-1353 (VA-179 dogum-agirligi: eklemli-sifir + Schellong-U-yok + Lowe-glukoz-kanali + surucu-olumu-kapanis sentezi).
        # T345: 1354-1357 (VA-182 ftalat: eklemli-sifir + Harley-CHAMACOS + kohort-demeti + AJAR-ara-hukum sentezi; T344 sira-cakismasi duzeltmeli).
        # T346: 1358-1361 (VA-183 bisfenol: eklemli-sifir + Hoepner-CCCEH + kohort-demeti-tavanli + AJAR-ara-hukum sentezi; T345 sira-cakismasi duzeltmeli).
        # T347: 1362-1365 (VA-184 stres: eklemli-sifir + Brunner-Whitehall + K5a-tez-ayakta + surucu-olumu-kapanis sentezi; T346 sira-cakismasi duzeltmeli).
        # T348: 1366-1372 (VA-185 BMR: eklemli-sifir + K5a-tez-ayakta + Fig-derinlestirme Anthanont/Rosenbaum/TRE-Muller + surucu-olumu-kapanis sentezi).
        # T349: 1373-1376 (VA-186 LA: eklemli-sifir + UKBB-Fig-ters + Dayton-TASLAK/tohum-RCT-null + surucu-olumu-kapanis sentezi).
        # T350: 1377-1380 (VA-187 GI: eklemli-sifir + Wan-Fig-H01-bagimli + cocuk-null/RCT-heterojen + surucu-olumu-kapanis sentezi).
        # T351: 1381-1384 (VA-188 fruktoz: eklemli-sifir + izo-null/validasyon-YOK + Stanhope-Chiavaroli-tavan + surucu-olumu-kapanis sentezi).
        # T352: 1385-1388 (VA-189 protein: eklemli-sifir + izo-null/prospektif-YOK + Gosby-Vergnaud-ters + surucu-olumu-kapanis sentezi).
        # T353: 1389-1392 (VA-190 demir: eklemli-sifir + prospektif-YOK/donor-olculmedi + CRP-tam-sonum + surucu-olumu-kapanis sentezi).
        # T354: 1393-1396 (VA-191 niasin: eklemli-sifir + prospektif-YOK/yolak-kopuk + FDC-tam-sonum + surucu-olumu-kapanis sentezi).
        # T355: 1397-1400 (VA-192 bebeklik uniform: eklemli-sifir + Deng-pro + Hawkins-null + AJAR-ara-hukum sentezi).
        # T356: 1401-1404 (VA-193 gocmen uniform: eklemli-sifir + Isasi-pro + Martinez-null + AJAR-ara-hukum sentezi).
        # T357: 1405-1408 (VA-194 plato uniform: eklemli-sifir + Ostendorf-pro + Brunner-null + AJAR-ara-hukum sentezi).
        # T358: 1409-1412 (VA-195 makro uniform: eklemli-sifir + DOM-pro + Blundell-null + AJAR-ara-hukum sentezi).
        # T359: 1413-1416 (VA-196 sonlandirma uniform: eklemli-sifir + SURMOUNT-4-pro + R1-uneliminated + AJAR-ara-hukum sentezi).
        # T360: 1417-1420 (VA-197 sonlandirma-ikiz uniform: eklemli-sifir + STEP-4-pro + STEP-1-ext-null + AJAR-ara-hukum sentezi).
        # T361: 1421-1424 (VA-86/87/88/89 infra-triyaj: tablo-var + ikilik-surer + erisim-emsal + borc-acik-ara-hukum).
        # T362: 1425-1427 (VA-66b erisim-negatif-ikinci-gecis: bloke-surer + emsal-gecerli + borc-acik-ara-hukum).
        # T363: 1428-1430 (VA-77 vagal-arsiv-avi: kayit-daginik + T361-duzeltme + borc-acik-ara-hukum).
        # T364: 1431-1434 (VA-173 AJAR-cozum: eklemli-sifir + Rhea-pro + INUENDO-null + AJAR-guclendi-ara-hukum sentezi).
        # T365: 1435-1438 (VA-176 AJAR-cozum: eklemli-tavanli + Wang-KV-pro + RCT-null + surucu-oldu-kapanis sentezi).
        # T366: 1439-1442 (VA-182 AJAR-cozum: eklemli-sifir + Gao-TASLAK + Buckley-null + surucu-oldu-kapanis sentezi).
        # T367: 1443-1446 (VA-183 AJAR-cozum: eklemli-sifir + Guo-TASLAK + Harley-ters-Fig + surucu-oldu-kapanis sentezi).
        # T368: 1447-1450 (VA-174 AJAR-cozum: eklemli-sifir + Chamorro-mekanik-pro + Gadogbe-null + AJAR-guclendi-ara-hukum sentezi).
        # T369: 1451-1454 (VA-170 AJAR-cozum: eklemli-sifir + Zhang-pro + Hartman-null + AJAR-guclendi-ara-hukum sentezi).
        # T370: 1455-1458 (VA-192 AJAR-cozum-2: eklemli-sifir + Wright-trio-pro + Bond-null + AJAR-guclendi-ara-hukum sentezi).
        # T371: 1459-1462 (VA-193 AJAR-cozum-2: eklemli-sifir + Kinra-sibling-pro + Diaz-null + AJAR-guclendi-ara-hukum sentezi).
        # T372: 1463-1466 (VA-194 AJAR-cozum-2: eklemli-sifir + Butryn-pro + Salmela-null + AJAR-guclendi-ara-hukum sentezi).
        # T373: 1467-1470 (VA-195 AJAR-cozum-2: eklemli-sifir + Hara-pro + Sawada-null + AJAR-guclendi-ara-hukum sentezi).
        # T374: 1471-1474 (VA-196 AJAR-cozum-2: eklemli-sifir + STEP-4-pro + R1-uneliminated + AJAR-guclendi-ara-hukum sentezi).
        # T375: 1475-1478 (VA-197 AJAR-cozum-2: eklemli-sifir + Prater-pro + LookAHEAD-null + AJAR-guclendi-ara-hukum sentezi).
        # T376: 1479-1482 (VA-170 AJAR-cozum-2: eklemli-sifir + Ding-pro + Frangione-null + AJAR-guclendi-ara-hukum sentezi).
        # T377: 1483-1486 (VA-192 AJAR-cozum-3: eklemli-sifir + Dabelea-TASLAK + Richmond-null + AJAR-ara-hukum sentezi).
        # T378: 1487-1490 (VA-193 AJAR-cozum-3: eklemli-sifir + PAC-pro + Diaz-null + AJAR-guclendi-ara-hukum sentezi).
        # T379: 1491-1494 (VA-194 AJAR-cozum-3: eklemli-sifir + Sawamoto-pro + Hays-null + AJAR-guclendi-ara-hukum sentezi).
        # T380: 1495-1498 (VA-195 AJAR-cozum-3: eklemli-sifir + Wharton-pro + Wilson-null + AJAR-guclendi-ara-hukum sentezi).
        # T381: 1499-1502 (VA-196 AJAR-cozum-3: eklemli-sifir + Hollis-Hansen-pro + Wilding-null + AJAR-guclendi-ara-hukum sentezi).
        # T382: 1503-1506 (VA-197 AJAR-cozum-3: eklemli-sifir + Smith-BLOOM-pro + STEP-4-null + AJAR-guclendi-ara-hukum sentezi).
        # T383: 1507-1510 (VA-170 AJAR-cozum-3: eklemli-sifir + Li-pro + Stratakis-null + AJAR-ara-hukum sentezi).
        # T384: 1511-1514 (VA-192 AJAR-cozum-4: eklemli-sifir + Lawlor-pro + Lawlor-null + AJAR-guclendi-ara-hukum sentezi).
        # T385: 1515-1518 (VA-193 AJAR-cozum-4: eklemli-sifir + Mumu-pro + Bostean-null + AJAR-guclendi-ara-hukum sentezi).
        # T386: 1519-1522 (VA-194 AJAR-cozum-4: eklemli-sifir + Sawamoto-pro + Papini-null + AJAR-guclendi-ara-hukum sentezi).
        # T387: 1523-1526 (VA-195 AJAR-cozum-4: eklemli-sifir + K5a-TASLAK + Basolo-null + AJAR-ara-hukum sentezi).
        # T388: 1527-1529 (VA-196 AJAR-cozum-4: eklemli-sifir + K5A/K5B-null-TASLAK + AJAR-ara-hukum sentezi).
        # T389: 1530-1532 (VA-197 AJAR-cozum-4: eklemli-sifir + Horn-posthoc/S-LiTE + ikiz-tavani + AJAR-ara-hukum sentezi).
        # T390: 1533-1535 (VA-170 AJAR-cozum-4: eklemli-sifir + Burdeau-Viva/Ouidir + Choi-trend + AJAR-ara-hukum sentezi).
        # T391: 1536-1538 (VA-173 AJAR-cozum-2: eklemli-sifir + Hu-mixture/Warner-MCS + Casas-mixture + AJAR-ara-hukum sentezi).
        # T392: 1539-1541 (VA-174 AJAR-cozum-2: eklemli-insan-sifir + Chang-transgen/Alexandre/Ticiani + AJAR-ara-hukum sentezi).
        # T393: 1542-1547 (VA-192 AJAR-cozum-5: Akinbami-ham-null + CDC-duyarli + WIC-paket + maternal-uclu + kesintisiz-yok + AJAR-ara-hukum sentezi).
        # T394: 1548-1553 (VA-193 AJAR-cozum-5: uc-eksen-yok + Mumu-sibling + hiz-diverjans + genc-terslik + secim-null + AJAR-ara-hukum sentezi).
        # T395: 1554-1559 (VA-194 AJAR-cozum-5: Flint-akut + Niemeier-kapali/Drapeau-kismi + Hall-k + Dakin-null + esik-onerisi + AJAR-ara-hukum sentezi).
        # T396: 1560-1564 (VA-195 AJAR-cozum-5: Breit-bant + Hall-k/Fothergill + POWERS-tasarim + 5-tavan + AJAR-ara-hukum sentezi).
        # T397: 1565-1570 (VA-196 AJAR-cozum-5: dagilim-yok + sure-uclusu + grup-null + IPD-0 + eslesme-acik + AJAR-ara-hukum sentezi).
        # T398: 1571-1575 (VA-197 AJAR-cozum-5: plato-0/10 + kesinti-EE + yapisma-doz + G11-yapisal + AJAR-ara-hukum sentezi).
        # T399: 1576-1580 (VA-170 AJAR-cozum-5: yeni-nesil-panel + K5-null + PAF-tasarim + 5-tavan + AJAR-ara-hukum sentezi).
        # T400: 1581-1585 (VA-173 AJAR-cozum-3: legacy-makas + guncel-yokluk + karisim + K5-pro + AJAR-ara-hukum sentezi).
        # T401: 1586-1590 (VA-174 AJAR-cozum-3: insan-0 + Gadogbe-teyit + transgen-tek + mekanik-pro + AJAR-ara-hukum sentezi).
        # T402: 1591-1595 (VA-86 infra: NTS/DMV-devre + vagotomi-null + insan-0 + 4-tavan + infra-ara-hukum sentezi).
        # T403: 1596-1599 (VA-66b infra: kaynak-2 + BAT-devre-3 + null-uclu + 4-tavan + infra-ara-hukum sentezi).
        # T404: 1600-1603 (VA-77 infra: derleme-15 + kaynak-2 + K5-arsiv + infra-ara-hukum sentezi).
        # T405: 1604-1607 (VA-157 time-series: seri-0 + tani-kriteri + K5-tani-artisi + ara-hukum sentezi).
        # T406: 1608-1611 (VA-160 time-series: seri-0 + recete-kilo + K5-null + ara-hukum sentezi).
        # T407: 1612-1615 (VA-162 time-series: seri-0 + Cantarutti-pro + Leong-null + ara-hukum sentezi).
        # T408: 1616-1619 (VA-163 time-series: seri-1 + sibling-panel-8 + K5-null + ara-hukum sentezi).
        # T409: 1620-1623 (VA-164 time-series: seri-0 + protein-sibling + K5-null + ara-hukum sentezi).
        # T410: 1624-1627 (VA-165 time-series: seri-0 + sibling-paternal-6 + K5-null + ara-hukum sentezi).
        # T411: 1628-1631 (VA-166 time-series: seri-0 + Rinott-transfer + Yu-null + ara-hukum sentezi).
        # T412: 1632-1635 (VA-167 time-series: seri-0 + arz-porsiyon + K5-null + ara-hukum sentezi).
        # T413: 1636-1639 (VA-168 time-series: seri-0 + Dunford-trend + K5-null + ara-hukum sentezi).
        # T414: 1640-1643 (VA-169 time-series: seri-0 + uyku-kronotip + K5-null + ara-hukum sentezi).
        # T415: 1644-1647 (VA-171 time-series: seri-0 + sinif-ayrimi + K5-null + ara-hukum sentezi).
        # T416: 1648-1651 (VA-172 time-series: seri-0 + RCT-kohort + K5-null + ara-hukum sentezi).
        # T417: 1652-1655 (VA-175 time-series: seri-0 + kohort-7 + K5-null + ara-hukum sentezi).
        # T418: 1656-1659 (VA-176 time-series: seri-0 + kohort-matriks + K5-null + ara-hukum sentezi).
        # T419: 1660-1663 (VA-177 time-series: seri-0 + tuketim-kohort + K5-null + ara-hukum sentezi).
        # T420: 1664-1667 (VA-178 time-series: seri-0 + birakma-kilo + K5-null + ara-hukum sentezi).
        # T421: 1668-1671 (VA-179 time-series: seri-0 + U-egrisi + K5-null + ara-hukum sentezi).
        # T422: 1672-1675 (VA-180 time-series: seri-2 + tuketim-kohort + K5-null + ara-hukum sentezi).
        # T423: 1676-1679 (VA-181 time-series: seri-3 + kohort-3 + K5-null + ara-hukum sentezi).
        # T424: 1680-1683 (VA-182 time-series: seri-0 + metabolit-8 + K5-null + ara-hukum sentezi).
        # T425: 1684-1687 (VA-183 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T426: 1688-1691 (VA-184 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T427: 1692-1695 (VA-185 time-series: seri-0 + karisim-6 + K5-null + ara-hukum sentezi).
        # T428: 1696-1699 (VA-186 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T429: 1700-1703 (VA-187 time-series: seri-0 + karisim-6 + K5-null + ara-hukum sentezi).
        # T430: 1704-1707 (VA-188 time-series: seri-0 + kohort-5 + K5-null + ara-hukum sentezi).
        # T431: 1708-1711 (VA-189 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T432: 1712-1715 (VA-184 time-series: seri-0 + kohort-6 + K5-null + ara-hukum sentezi).
        # T433: 1716-1719 (VA-185 time-series: seri-0 + kohort-4 + K5-null + ara-hukum sentezi).
        # T434: 1720-1723 (VA-186 time-series: seri-0 + kohort-4 + K5-null + ara-hukum sentezi).
        # T435: 1724-1727 (VA-187 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T436: 1728-1731 (VA-188 time-series: seri-0 + izokalorik-SSB + K5-null + ara-hukum sentezi).
        # T437: 1732-1735 (VA-189 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T438: 1736-1739 (VA-190 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T439: 1740-1743 (VA-191 time-series: seri-0 + kohort-3 + K5-null + ara-hukum sentezi).
        # T440: 1744-1747 (VA-153 kimlik: 3-ayak-null + 627-strike/aday + ara-hukum sentezi).
        # T441: 1748 (VA-154 muhasebe: VA-144..152 kanonik-isleme + ara-hukum).
        # T442: 1749-1752 (VA-155 mekânsal: kısmi-coğrafya + K5-null + kod-YOK + ara-hüküm).
        # T443: 1753-1756 (VA-156 restorasyon: seri-0 + fren-paneli + K5-null + ara-hüküm).
        # T444: 1757-1760 (VA-159 RKCT-avi: seri-0 + kilo-ADC + K5-null + ara-hüküm).
        # T445: 1761-1764 (VA-161 H4: hat-0 + karsilastirma + K5-null + ara-hüküm).
        # T446: 1765-1768 (VA-140 replikasyon-avi: seri-0 + sitasyon-izi + K5-artefakt + ara-hüküm).
        # T447: 1769-1770 (VA-01 analitik: VA-01c-tekrar + SEQN-anahtar/N82-recete + ara-hukum).
        # T448: 1771-1773 (VA-152 tasarim: seri-0 + doz-tavani + K5-null + ara-hukum).
        # T449: 1774-1779 (VA-152 iletim-bakim: Tong-IN + ARSB-yokluk + SURMOUNT-4 + IN-tavan + STEP1-2-3 + ara-hukum).
        # T450: 1780-1784 (VA-140 replikasyon-av2: Ubaldo-baglam + Severi-yeniden + MRP1-HCN + fiksasyon-tavani + ara-hukum).
        # T451: 1785-1788 (VA-153 kimlik-kapatma: Flannery-kisi-var + Kashiwagi-taslak + Echtay-dogrulandi + ara-hukum).
        # T452: 1789-1793 (VA-157/VA-160: MCAS-kod-serisi + BMI-null + ranitidin-NS + MC-tersi + ara-hukum).
        # T453: 1794-1798 (VA-162/VA-163: Klein-DDD + Bailey-taslak + Betran-CS + Leong-kardes-null + ara-hukum).
        # T454: 1799-1802 (VA-164: Amezcua-serisi + PROBIT-null + Colen-kardes-null + ara-hukum; L3-borclu).
        # T455: 1803-1807 (VA-164-L3-revival + VA-165: EPOCH-null + maternal-seri + GDM-meta + genetik-ucgenleme + ara-hukum).
        # T456: 1808-1812 (VA-166: Vangay-goc + Lahtinen-FMT-null + Omary-lif-ayrisma + Ebert-GF-null + ara-hukum).
        # T457: 1813-1816 (VA-H: Ojeda-MC4R-sil + Grzelka-amplifikator + Wu-Dio3-null + ara-hukum; L1-borclu).
        # T458: 1817-1819 (VA-H-2: Balland-ERK-kapisi-revival + Hebert-rapamisin-platosu + ara-hukum).
        # T459: 1820-1822 (VA-H-3: Martins-ghrelin-mTOR-AgRP-koprusu + Liang-RYGB-ghrelinsiz + ara-hukum).
        # T460: ledger-YOK (VA-H-4 audit: duplikat-batch reddi).
        # T461: 1823-1824 (VA-H-5: Leko-GHSR-cinsiyet-tavani + ara-hukum; 1821 serhli).
        # T462: 1825-1828 (VA-86: Brierley-vagal + Nauck-akomodasyon + K5-reseptor-tavan + ara-hukum; 790 serhli D2/E2).
        # T463: 1829-1830 (VA-86-ephys: Bucinskaite/Gaisano-paywall-YENI-YOK + K5-esik-tavani + ara-hukum; 1825 serhli).
        # T464: 1831-1832 (VA-86-HFD: Kakei-paywall-yapisal-tavan + Duca-HFD-duyarsizlik-K5 + ara-hukum).
        # T465: 1833-1835 (VA-157-revival: seri-YENI-YOK + SM-BMI-tanimlayici + K5-tani-heterojenlik + ara-hukum).
        # T466: 1836-1837 (VA-160-revival: famotidin-YENI-YOK + PPI-TASLAK + K5-ABT-aracilik + ara-hukum).
        # T467: ledger-YOK (VA-88 audit: senkron-yesil, kapatilmadi).
        # T468: 1838-1839 (VA-174-revival: kohort-YENI-YOK + trend-paywall + K5-ekolojik-dusus + ara-hukum).
        # T469: 1840-1841 (VA-175-revival: prospektif-duplikat + seri-YOK + K5-ters-gradyan + ara-hukum).
        # T470: 1842-1844 (VA-176-revival: prospektif-YENI-YOK + dusuk-doz-katkili + K5-ekstrakt + ara-hukum).
        # T471: 1845-1847 (VA-152-revival: uclu-OA-YOK + bimagrumab-katkili + K5-guvenlik + ara-hukum).
        # T472: 1848-1851 (VA-174-sureklilik: TPT-kalinti + plazma-TBT + DBT-kismi + ara-hukum).
        # T473: 1852-1855 (VA-152-idame: SURMOUNT-4-katkili + kompozisyon-REE + K5-dogal-seyir + ara-hukum).
        # T474: 1856-1859 (hipotalamik H2S: HFD-CBS-dususu + PVN-CBS-anoreksijenik + ARC-oreksijenik-celiskili + ara-hukum).
        # T475: 1860-1862 (H2S x bag-dokusu x PNN: MMP-9-BBB + mezangial-ECM + ara-hukum; PNN-dogrudan-veri-YOK).
        # T476: 1863-1868 (hipotalamus-PNN: ARC-bifazik + PVN-PNN + H2S-aggrekan-kikirdak + MMP-yonu-doku-bagimli + CS-bagirsak-H2S + ara-hukum; 880/881/1860 serhli).
        # T477: 1869-1875 (hipotalamik-kapi-2025-26: tanisit-adenozin + G6PT + BMAL1 + laktat-HCAR1 + ME-oligodendrosit-ADAMTS4-PNN + VEGFR + ara-hukum).
        # T478: 1876-1879 (ADAMTS4-PNN tam-metin yonu + insan BOS-DHA/MRI gliozis + FHS/BS MRI + ara-hukum; 1873 serhli).
        # T479: 1880-1884 (glukoz-dususu alarmi: SGLT2i vagal/AgRP/ENERGIZE + VMH GI AMPK-NO-cGMP + tanisit laktat/GCK/GLUT2 + rebound ghrelin/GHR/epigenetik + 4-halkali sentez; 155 serhli).
        # T480: 1885-1888 (insan CGM glukoz-dip + NTS-TH->ARC glukoprivik devre + VMH mikrodiyaliz/nNOS-KO + metformin GDF15-bagimsiz glukoz-dususu paradoksu; 120 serhli).
        # T481: 1889-1892 (hepatovagal 2,5-AM/glikojen + benfotiamin/tiamin ARC-PVN pAMPK & metformin OCT1 + glukagon/retatrutide vagal faz-ayrimi + 7-ajanli Iki-Kapili Denetleyici sentezi).
        # T482: 1893-1896 (sefalik AgRP/POMC & kilo-kaybi sonrasi glukoza secici kilitlenme + dil IP3R3-bagimsiz D-glukoz CPIR + duodenal CCK+ noropod SGLT1-glutamat + astrosit IR->GLUT1 kapisi ve 4-asamali faz-kilidi).
        # T483: 1897-1900 (tekrarlayan hipoglisemi HAAF hormonal cokus vs korunan glukoprivik aclik + VMH GI/sGC S-nitrozilasyonu/astrosit glikojen-laktat/cPLA2 + kilo dongusu hipotalamik/striatal/beta-hucre/T-hucre hafizasi vs K5 insan BAT/RMR + T474-T483 5-sutunlu kapanis sentezi).
        # T484: 1901-1904 (iddia 677-730 kalan 12 denetim kapanisi: 689/713/714/719 dogrulama + 715-718 K12d onarimi + 725-727/730 premis kilitlenmesi ve 56/56 blok kapanisi).
        # T485: 1905-1908 (besleme-devresi 5 molekuler borc kapanisi: POMC/AgRP Kir6.2-SUR1 & Lac-Phe/WNK1-4 + tanisit laktat->POMC atesleme 468 + BHB Class I vs HDAC5 469/C-26 & hepatik SCD1 461 + diyetsel 4-HNE siniri 456).
        # T486: 1909-1912 (eski <751 27 kaynaksiz D1/E1 K12d tam kapanisi: 601-666 PMID/derece + 677-728 sentez/curutme Kural 7 + 705-749 ilac-otopsi/SURMOUNT-4/Nintedanib/ML418 ve 0/1910 sifirlama).
        # T487: 1913-1916 (VA-45/VA-50/VA-54 ve komsu PMID onarimi: Gaziano PMC2890350 +0.2 kg 711/749 + Douglas 31971679 720 + Heubl/Friedel 29176664/26126716 KCC2 722/729/739 + 669/671-675/684/686/723/731/732 onarimlari).
        # T488: 1917-1919 (VA-44 yeniden taramasi: 672 kaynak/aleyhte/onarim + 1917 negatif tarama + 1918 Niraula 2025 KBB-null + 1919 Bouaziz-Amar 2025 insan BOS leptini).
        # T489: 1920-1922 (VA-198 kapandi: Damci 2003 PMID 14769493 + Koh 2011 PMID 21075373 + serum/KBB kompartman sentezi).
        # T490: 1923-1925 (%46 TG+bilis sayisi bulundu AMA fare T-maze; insan bilis kaynagi Rogers 1989 PMID 2705633).
        # T491: 1926-1928 (VA-44 tasarim: BOS/serum leptini orani, yag-kutlesi stabilitesi, NCT03974139 emsali).
        # T492: 1929-1931 (LEPTOB denetimi: tasarim 2019'da kayitli, hasResults false, yayin yok).
        # T493: 1932-1935 (MRS GABA != E_GABA olcum ikamesi; BOS AgRP/POMC surrogate siniri).
        # T494: 1936-1939 (insan E_GABA yontemi var, AgRP'ye uygulanmadi; Korgan hala on-baski).
        # T495: 1940-1942 (iPSC-AgRP perforated-patch E_GABA tasarimi; oosit kolu vekil degil).
        # T496: 1943-1946 (VA-157 DXA sadece kemik; yag kutlesi yok; SINTER takip borcu).
        # T497: 1947-1949 (SINTER tam metinde lean/fat mass VAR; T496 hukmu Kural 7 ile duzeltildi).
        # T498: 1950-1952 (665'in responders/brain:serum alintilari Banks 2004 fare Fig 5B/5C).
        # T499: 1953-1955 (LEPTOB taze durum: hasResults false, yayin 0 hit, degisiklik yok).
        # T500: 1956-1958 (Korgan 2021 on-baski, DOI -> PPR350265; 740 D3/E3 korundu).
        # T501: 1959-1961 (VA-44 + SINTER taze tarama: yeni yayin/sonuc yok).
        # T502: 1962-1964 (PPR1123462 on-baski, E_GABA olcmiyor; 740 D3/E3).
        # T503: 1965-1967 (740 bagimsiz replikasyon yok; topiramate komsu kanit ayrildi).
        # T504: 1968-1970 (insan iPSC-AgRP E_GABA olcumu yok; T495 tasarimi gecerli).
        # T505: 1971-1973 (VA-153 kimlik kurtarma: 889/627 icin 3 gercek PMID).
        # T506: 1974-1976 (Kashiwagi alternatif avi + LEPTOB taze; 889 TIMP-3 kolu D1/E2).
        # T507: 1977-1979 (VA-159 H3 obezite RKÇ'si: kriter yok, PWS Faz 2 en yakin kacirma).
        # T508: 1980-1982 (SINTER on-baski surum denetimi: Research Square v1 tek surum).
        # T509: 1983-1985 (LEPTOB yazar/kayit-izi: iz yok; yeni emsal PMID 11932292).
        # T510: 1986-1988 (VA-44 yazar/tam-metin/kayit: FULL_TEXT unindexed, BODY correct).
        # T511: 1989-1991 (SINTER atif grafigi: 0 citations in 4 databases).
        # T512: 1992-1994 (Korgan atif grafigi: no journal version; K5 counter-record 35786638).
        # T513: 1995-1997 (iPSC-AgRP citation graph: no E_GABA among 133 citing works).
        # T514: 1998-2000 (LEPTOB WHO ICTRP mirror; EU CTIS channel unvalidated).
        # T515: 2001-2003 (SINTER thesis/repo/lab-site layer: no results).
        # T516: 2004-2006 (VA-44 PPARalpha mechanism axis: no direct evidence).
        # T517: 2007-2009 (Korgan SfN 2023 abstract: E_GABA, bumetanide, KCC2 therapy; grade unchanged).
        # T518: 2010-2012 (VA-159 full-text correction: HQ-CT -3.1 exploratory signal).
        # T519: 2013-2015 (LEPTOB French theses: PI's 2020 thesis + 2024 metformin thesis).
        # T520: 2016-2018 (SINTER data repositories: no DataCite dataset; other channels blocked).
        # T521: 2019-2021 (conference abstracts: no iPSC-AgRP E_GABA; GABA_A-a3 neighbor record).
        # T522: 2022-2024 (Florent thesis full text blocked by HAL bot challenge; metadata only).
        # T523: 2025-2027 (bioRxiv API published:NA + JATS numeric E_GABA values).
        # T524: 2028-2030 (SINTER Dutch registry NL-OMON57395, still recruiting).
        # T525: 2031-2033 (LEPTOB derivedSection + EudraCT 2017-000082-72).
        # T526: 2034-2036 (EudraCT direct access WAF-blocked; WHO ICTRP no cross-record).
        # T527: 2037-2039 (VA-44 French theses: no fibrate+CSF-leptin; adjacent Lille theses).
        # T528: 2040-2042 (Rodrigues 2002 citation graph: no fibrate among 43 citing works).
        # T529: 2043-2045 (EU CTIS retrieve validated: results empty, end 2027-03).
        # T530: 2046-2048 (CTIS search schema cracked; no LEPTOB CTIS record).
        # T531: 2049-2051 (SINTER absent from CTIS; mastocytosis hits are drug trials).
        # T532: 2052-2054 (CTIS fibrate search: no CSF/leptin endpoint).
        # T533: 2055-2057 (SINTER XML unavailable; status unchanged Recruiting).
        # T534: 2058-2060 (iPSC-AgRP dissertation layer: no E_GABA data).
        # T535: 2061-2063 (VA-44 patent literature: no fibrate+CSF-leptin patent).
        # T536: 2064-2066 (Korgan 2025 bioRxiv API: published:NA, no E_GABA).
        # T537: 2067-2069 (Review full text: fibrate and CSF leptin in separate sections).
        # T538: 2070-2072 (CTIS documents/events: no results; Czechia early termination).
        # T539: 2073-2075 (VA-44 web search: misattributed BBB-leptin claim).
        # T540: 2076-2078 (LEPTOB PI author profile: no results publication).
        # T541: 2082-2084 (endogenous/central fructose mechanism cluster).
        # T542: 2087-2089 (fructose axis drug targeting: liver endpoint, no weight).
        # T543: 2092-2094 (central fructose -> appetite -> obesity: rodent bridge only).
        # T544: 2096-2098 (drug/supplement/herb AR inhibitors: rodent obesity effects).
        # T545: 2100-2102 (sesamin: human RCT weight-null, rodent obesity, AR docking only).
        # T546: 2105-2107 (SORD second polyol step + CNS GLUT5; no human CSF/leptin bridge).
        # T547: 2111-2113 (leptin resistance reversal + human RCT peripheral null).
        # T548: 2116-2118 (urate/purine hypothalamic leptin + CT.gov registry sweep).
        # T549: 2121-2123 (fructose -> endocannabinoid enzymes -> appetite: rodent mRNA, human null).
        # T550: 2126-2128 (polyol gene genetics/MR: diabetic microvascular ceiling, MR adiposity null).
        # T551: 2131-2133 (tanycyte-polyol gap + human BAT effector null).
        # T552: 2136-2138 (SCN clock + KHK/polyol -> vasopressin in hypothalamic nuclei).
        # T553: 2141-2143 (orexin/PTP1B hypothalamic rodent; K13 preregistration deviation recorded).
        # T554: 2146-2148 (HPA axis + subfornical organ; K13 preregistration restored).
        # T555: 2151-2153 (hypothalamic 5-HT/BDNF gap; human EC fructose 5-HT null).
        # T556: 2155-2157 (hypothalamic ER stress missing link; downstream machinery exists).
        # T557: 2160-2162 (hypothalamic oxidative stress; dose/combination-dependent).
        # T558: 2165-2167 (nitrergic/glutamatergic: leptina dissociation, hippocampal compartment).
        # T559: 2169-2171 (MCH/galanin/QRFP and TRH/HPT gaps; peripheral thyroid/BAT adjacency).
        # T560: 2174-2176 (hypothalamic neuroinflammation; GLUT5 causal but intestinal compartment).
        # T561: 2179-2181 (nutrient sensing: GLUT2 up, orexin fructose detection falsified).
        # T562: 2184-2186 (hypothalamic epigenetics: methylome reprogramming, HDAC3).
        # T563: 2189-2191 (BBB/leptin: resistance not a transport failure, not fructose-specific).
        # T564: 2194-2196 (apoptosis/neurogenesis: NFATc3, tanycyte fructose-sensor falsifier).
        # T565: 2199-2201 (purinergic/cholinergic gaps; hepatovagal-brainstem feeding circuit).
        # T566: 2204-2206 (somatostatin monosaccharide specificity; fructose not sensed).
        # T567: 2209-2211 (FGF21 network regulator, CB1 null main effect, adiponectin/IGF1R gap).
        # T568: 2214-2216 (hypothalamic NLRP3/TXNIP; allopurinol reversal; Shh/Wnt gap).
        # T569: 2219-2221 (cell-death modes gap; hippocampal/TBI/peripheral adjacency).
        # T570: 2224-2226 (BBB crossing + anorexigenic lactate; human hypothalamic BOLD null).
        # T571: 2229-2231 (glycogen gap/null; SOAT1 in fructose-stimulated astrocytes).
        # T572: 2234-2236 (mitochondrial dynamics gap re-audited; 503 transparency).
        # T573: 2239-2241 (astrocyte ion homeostasis gaps; cortical Cx43-lactate adjacency).
        # T574: 2244-2246 (GDF15/GFRAL satiety: fatty-acid driven, glucose null, fructose untested).
        # T575: 2249-2251 (AgRP nutrient-specificity via PYY/Y2/vagal; preregistration-outside key finding).
        # T576: 2254-2256 (incretins: GLP-1 up, GIP null, human appetite null).
        # T577: 2259-2261 (human CNS fructose measured; triad still untested).
        # T578: 2264-2266 (central triad absence confirmed across Europe PMC + CT.gov).
        # T579: 2269-2271 (choroid plexus fructose transporters: review-level, no primary flux).
        # T580: 2274-2276 (microglial fructose substrate: primary but compartment-outside).
        # T581: 2279-2281 (hypothalamic ceramide/lipid-droplet lipotoxicity gap).
        # T582: 2284-2286 (hypothalamic AGE/RAGE gap; nearest RAGE evidence in NAc).
        # T583: 2289-2291 (central ketone/HCAR2 sensing gap; BHB ledger context unrelated).
        # T584: 2294-2296 (hypothalamic mTOR/S6K1 sensing gap; ~59 mTOR cites unrelated).
        # T585: 2299-2301 (hypothalamic sweet-taste receptor; positive primary 37537344).
        # T586: 2304-2306 (hypothalamic O-GlcNAc gap; neighbor OGT/appetite/leptin evidence).
        # T587: 2309-2311 (human hypothalamic single-cell fructose machinery gap).
        # T588: 2314-2316 (CT.gov deep sweep; component trials registered, no results).
        # T589: 2319-2321 (CT.gov referencesModule audit; T588 correction).
        # T590: 2324-2326 (hypothalamic TRP channel gap; T585 receptor not transferred).
        # T591: 2329-2331 (hypothalamic GLUT8 gap; neighboring liver/hippocampus evidence).
        # T592: 2334-2336 (hypothalamic ChREBP/SREBP1c gap; plausibility not reused as evidence).
        # T593: 2339-2341 (hypothalamic kynurenine/IDO gap; hypothesis paper graded D3/E3).
        # T594: 2344-2346 (hypothalamic spexin gap; human peripheral spexin-leptin neighbor).
        # T595: 2349-2351 (melatonin axis; verified primary 40311860=claim 2134 + correction).
        # T596: 2354-2356 (hypothalamic PPP/G6PD gap; redox neighbor to polyol).
        # T597: 2359-2361 (hypothalamic PARP/NAD+ gap; sirtuin verdict scope-checked).
        # T598: 2364-2366 (hypothalamic CD38 gap; neighboring NAD+ primary evidence).
        # T599: 2369-2371 (hypothalamic glutamate-clearance gap; PFC neighbor).
        # T600: 2374-2376 (hypothalamic caveolae gap; leptin-caveolin in other compartments).
        # T601: 2379-2381 (hypothalamic MR gap; HPA/stress wrong receptor-endpoint).
        # T602: 2384-2386 (hypothalamic VDR gap; adipose/liver primary + review neighbor).
        # T603: 2389-2391 (hypothalamic aromatase gap; already-recorded mixed-model neighbors).
        # T604: 2394-2396 (hypothalamic GLO1 gap; liver/adipose KO neighbors, distinct from AGE/RAGE).
        # T605: 2399-2401 (hypothalamic polyamine/ODC1 gap; cancer/peripheral neighbors).
        # T606: 2404-2406 (hypothalamic creatine/phosphocreatine energy buffer gap).
        # T607: 2409-2411 (hypothalamic PDH/PDK gate gap; LH Nampt->muscle neighbor).
        # T608: 2414-2416 (hypothalamic PDE/cAMP gap; HPG neighbors, no PDE measure).
        # T609: 2419-2421 (hypothalamic TH gap; GHSR-KO/SIK3-KO primary neighbors).
        # T610: 2424-2426 (hypothalamic TAAR1 gap; agonist neighbors in separate studies).
        # T611: 2429-2431 (hypothalamic kisspeptin gap; HPG/liver neighbors).
        # T612: 2434-2436 (hypothalamic PRLR gap; prolactin-TH neighbor, wrong exposure).
        # T613: 2439-2441 (hypothalamic visfatin/NAMPT gap; ghrelin/leptin neighbors, no fructose).
        # T614: 2444-2446 (hypothalamic sortilin gap; adipose SORT1 + PGRN-lysosome neighbors).
        # T615: 2449-2451 (hypothalamic omentin gap; serum adipokine neighbor, no hypothalamic measure).
        # T616: 2454-2456 (hypothalamic endothelin gap; cardiovascular/renal reviews).
        # T617: 2459-2461 (hypothalamic PAR-1 gap; coagulation/metabolic reviews).
        # T618: 2464-2466 (hypothalamic TAC1 gap; causal Drosophila tachykinin-fructose neighbor).
        # T619: 2469-2471 (hypothalamic urocortin gap; PVN-stress + metabolic-review neighbors).
        # T620: 2474-2476 (hypothalamic cortistatin gap; somatostatin is a distinct molecule).
        # T621: 2479-2481 (hypothalamic adrenomedullin gap; chick-hypothalamus + mouse-taste neighbors).
        # T622: 2484-2486 (hypothalamic obestatin gap; sheep/rat hypothalamus + mouse enteroendocrine).
        # T623: 2489-2491 (hypothalamic myo-inositol/osmolyte gap; inositol-enzyme neighbors, wrong molecule).
        # T624: 2494-2496 (thiamine scope correction; mechanism already in claim 1890).
        # T625: 2499-2501 (hypothalamic BH4/GTPCH gap; GCH1 RNA-seq + NO-review neighbors).
        # T626: 2504-2506 (hypothalamic kallikrein-kinin/bradykinin gap; B1R KO + fructose/ramipril neighbors).
        # T627: 2509-2511 (hypothalamic xylulose-5-phosphate gap; FGF21-oxytocin + fructose review neighbors).
        # T628: 2514-2516 (hypothalamic neuromedin-U gap; NMUR2 agonist + leptin-melanocortin review neighbors).
        # T629: 2519-2521 (hypothalamic PRRP gap; NTS GPR10 + systemic agonist/KO neighbors).
        # T630: 2524-2526 (hypothalamic neurokinin-B/KNDy gap; 503-verified, inflammation/proteostasis reviews).
        # T631: 2529-2531 (hypothalamic thioredoxin/peroxiredoxin gap; TXNIP title-hit trap + SELENOF neighbor).
        # T632: 2534-2536 (hypothalamic pancreatic-polypeptide/NPY4R gap; systemic analog + adipocyte Y4 neighbors).
        # T633: 2539-2541 (hypothalamic sarcosine/folate-NADPH gap; hypothalamic proteomics neighbor).
        # T634: 2544-2546 (hypothalamic GRP/bombesin gap; PVN chow-suppression + chick c-Fos neighbors).
        # T635: 2549-2551 (hypothalamic CGRP gap; parabrachial aversion + migraine-obesity review neighbors).
        # T636: 2554-2556 (HCAR1 scope correction; already in claims 1872/1906/2182 - case-sensitive scan bug).
        # T637: 2559-2561 (hypothalamic LXR; FIRST positive O1 - fructose+hypothalamic LXRalpha/beta measured).
        # T638: 2564-2566 (hypothalamic GLUT12 gap; peripheral GLUT12 review + hypothalamic transcriptome atlas).
        # T639: 2569-2571 (hypothalamic IRS2; O2 partial - IRS2-leptin-food-intake measured, no fructose).
        # T640: 2574-2576 (hypothalamic NMB gap; explicit negative Nmb KO + ARC leptin transcriptome neighbor).
        # T641: 2579-2581 (hypothalamic CD36 gap; existing CD36 records all peripheral - compartment distinction).
        # T642: 2584-2586 (hypothalamic FBP1 gap; title-hit trap + POMC-FASN/VMH-Rap1 neighbors).
        # T643: 2589-2591 (hypothalamic GnIH gap; sole title hit already recorded as mixed-diet intervention).
        # T644: 2594-2596 (hypothalamic ACC; O1 positive - fructose+hypothalamic ACC+food intake in one primary).
        # T645: 2599-2601 (hypothalamic FASN; O1 positive but source-shared with ACC turn; compartment correction).
        # T646: 2604-2606 (hypothalamic enkephalin gap; opioid-feeding + epigenetic review neighbors).
        # T647: 2609-2611 (DAG scope correction; DAGL mRNA already recorded in eCB claim 2119 - not re-read).
        # T648: 2614-2616 (hypothalamic PNOC gap; PNOC/NPY-leptin neighbor measured, no fructose).
        # T649: 2619-2621 (hypothalamic PNMT/COMT gap; HPA + RVLM brainstem neighbors, no hypothalamus).
        # T650: 2624-2626 (hypothalamic S1P gap; adipocyte SPHK2 + SPNS2 antiporter neighbors, no hypothalamus).
        # T651: 2629-2631 (hypothalamic muscarinic AChR gap; nicotinic alpha7-POMC-leptin neighbor, distinct class).
        # T652: 2634-2636 (hypothalamic chemerin; claim 244 open lead closed with primary, no fructose/leptin).
        # T653: 2639-2641 (hypothalamic prokineticin gap; PROKR2 PBN-LPO circuit preprint, no fructose/leptin).
        # T654: 2644-2646 (hypothalamic intermedin/ADM2 gap; vascular/cardiac neighbors, distinct from ADM).
        # T655: 2649-2651 (hypothalamic SPP1 gap; fructose+SPP1 measured in gut-liver, wrong compartment).
        # T656: 2654-2656 (hypothalamic HMOX1 gap; systemic fructose-HO-1 + kidney HO-1-PPP neighbors).
        # T657: 2659-2661 (hypothalamic AOX1 gap; all neighbors are other recorded enzyme layers).
        # T658: 2664-2666 (hypothalamic SREBP2/HMGCR gap; leptin-sensitivity + photoperiod neighbors).
        # T659: 2669-2671 (hypothalamic SIRT6 gap; sirtuin-class neighbor was a false title match).
        # T660: 2674-2676 (hypothalamic calcineurin gap; astrocyte review + wrong-compartment stress/WD neighbor).
        # T661: 2679-2681 (hypothalamic mGluR5 gap; VMH glucose review + wrong-compartment saccharin/PFC neighbor).
        # T662: 2684-2686 (hypothalamic GABA-A receptor gap; recorded fructose-GABA neighbor was mPFC, release≠receptor).
        # T663: 2689-2691 (hypothalamic CRY gap; existing fructose-ALAN SCN study measured Per1, not CRY).
        # T664: 2694-2696 (hypothalamic C/EBPβ gap; strongest neighbor was a different molecule, chemerin-CMKLR1).
        # T665: 2699-2701 (hypothalamic seipin gap; seipin-KO POMC/AgRP neighbor measured, no fructose/leptin).
        # T666: 2704-2706 (hypothalamic BCKDK gap; AA-hypothalamus review + liver BCKDK-KO, wrong compartment).
        # T667: 2709-2711 (hypothalamic LAT1 gap; nutrient-sensing + thyroid reviews, LAT1 not measured).
        # T668: 2714-2716 (hypothalamic TMAO gap; gut-brain reviews, precursor nutrients not transferable).
        # T669: 2719-2721 (hypothalamic ACOT gap; neuronal ACOT7 + ChREBP-ACOT11 BAT, partial mechanisms).
        # T670: 2724-2726 (hypothalamic LDHA gap; recorded lactate study + LDHA-polyol tumor link).
        # T671: 2729-2731 (hypothalamic XO/XDH gap; uric-acid product vs enzyme, MSG/AMPD2 neighbors).
        # T672: 2734-2736 (hypothalamic GLS gap; adipocyte/neutrophil GLS neighbors, wrong compartment).
        # T673: 2739-2741 (hypothalamic AKR1B10 gap; microglial IRE1α + neuroblastoma AKR1B1 neighbors).
        # T674: 2744-2746 (hypothalamic DGAT gap; recorded fructose-scRNA + AMPKγ2 obesity neighbors).
        # T675: 2749-2751 (hypothalamic PANX1 gap; adipose Panx1 obesity + recorded Cx43 tanycyte ATP).
        # T676: 2754-2756 (hypothalamic ADORA1 gap; A1R functional in recorded tanycyte signal, not measured).
        # T677: 2759-2761 (hypothalamic PER2 gap; hepatocyte fructose-NASH + WAT PER2 neighbors).
        # T678: 2764-2766 (hypothalamic MSTN gap; muscle-secreted + hypothalamic-crosstalk reviews).
        # T679: 2769-2771 (hypothalamic FXR partial mechanism; PPR preprint, no fructose/leptin).
        # T680: 2774-2776 (hypothalamic FOXA2 gap; peripheral FOXA2 primaries, wrong compartment).
        # T681: 2779-2781 (hypothalamic NR4A1 gap; peripheral NR4A1 primaries, wrong compartment).
        # T682: 2784-2786 (hypothalamic TFE3 gap; fibroblast/liver/pancreas TFE3 primaries).
        # T683: 2789-2791 (hypothalamic EGR1 gap; recorded fructose-Egr1 in mPFC, wrong compartment).
        # T684: 2794-2796 (hypothalamic HMGB1 gap; hippocampal HMGB1-ferroptosis neighbor).
        # T685: 2797-2799 (VA-57b valproate source verification; 7 PMIDs verified).
        # T686: 2800-2802 (VA-56b orlistat source verification; 8 PMIDs verified).
        # T687: 2803-2805 (VA-59 immunosuppressant source verification; 7 PMIDs verified).
        # T688: 2806-2808 (VA-58 IFN-alpha microglia source verification; 3 PMIDs verified).
        # T689: 2809-2811 (C-01 conflict resolution; 3 PMIDs verified).
        # T690: 2812-2814 (C-13 conflict resolution; 3 PMIDs verified).
        # T691: 2815-2817 (C-06 conflict resolution; 5 PMIDs verified).
        # T692: 2818-2820 (C-14 conflict resolution; 4 PMIDs verified).
        # T693: 2821-2823 (C-15 conflict resolution; 4 PMIDs verified).
        # T694: 2824-2826 (C-07 conflict resolution; 2 PMIDs verified).
        # T695: 2827-2829 (C-02 conflict resolution; 3 PMIDs verified).
        # T696: 2830-2832 (C-12 conflict resolution; 2 PMIDs verified).
        # T697: 2833-2835 (C-10 conflict resolution; 2 PMIDs verified).
        # T698: 2836-2838 (C-11 conflict resolution; 4 PMIDs verified).
        # T699: 2839-2841 (C-32 conflict resolution; 3 PMIDs re-verified).
        # T700: 2842-2844 (C-33 conflict resolution; 3 PMIDs verified).
        # T701: 2845-2847 (C-34 conflict resolution; 5 PMIDs re-verified).
        # T702: 2848-2850 (C-35 conflict resolution; 5 PMIDs re-verified).
        # T703: 2851-2853 (C-36 conflict resolution; 5 PMIDs re-verified).
        # T704: 2854-2856 (C-37 conflict resolution; 7 PMIDs re-verified).
        # T705: 2857-2859 (C-38 conflict resolution; 7 PMIDs re-verified).
        # T706: 2860-2862 (C-39 conflict resolution; 6 PMIDs re-verified).
        # T707: 2863-2865 (C-40 conflict resolution; 6 PMIDs re-verified).
        # T708: 2866-2868 (C-41 conflict resolution; 5 PMIDs re-verified).
        # T709: 2869-2871 (C-42 conflict resolution; 5 PMIDs re-verified).
        # T710: 2872-2874 (C-43 conflict resolution; 5 PMIDs verified).
        # T711: 2875-2877 (C-44 conflict resolution; 5 PMIDs re-verified).
        # T712: 2878-2880 (C-45 conflict resolution; 4 PMIDs re-verified).
        # T713: 2881-2883 (C-46 conflict resolution; 4 PMIDs re-verified).
        # T714: 2884-2886 (C-47 conflict resolution; 5 PMIDs re-verified).
        # T715: 2887-2889 (C-48 conflict resolution; 4 PMIDs re-verified).
        # T716: 2890-2892 (C-49 conflict resolution; 5 PMIDs re-verified).
        # T717: 2893-2895 (C-50 conflict resolution; 4 PMIDs re-verified).
        # T718: 2896-2898 (C-51 conflict resolution; 6 PMIDs re-verified).
        # T719: 2899-2901 (C-52 conflict resolution; 5 PMIDs re-verified).
        # T720: 2902-2904 (C-53 conflict resolution; 6 PMIDs re-verified).
        # T721: 2905-2907 (C-54 conflict resolution; 4 PMIDs re-verified).
        # T722: 2908-2910 (C-55 conflict resolution; 4 PMIDs re-verified).
        # T723: 2911-2913 (C-56 conflict resolution; 4 PMIDs re-verified).
        # T724: 2914-2916 (C-57 conflict resolution; 4 PMIDs re-verified).
        # T725: 2917-2919 (C-58 conflict resolution; 5 PMIDs re-verified).
        # T726: 2920-2922 (C-59 conflict resolution; 4 PMIDs re-verified).
        # T727: 2923-2925 (C-60 conflict resolution; 4 PMIDs re-verified).
        # T728: 2926-2928 (C-61 conflict resolution; 3 PMIDs re-verified).
        # T729: 2929-2931 (C-62 conflict resolution; 3 PMIDs re-verified).
        # T730: 2932-2934 (C-63 conflict resolution; 3 PMIDs re-verified).
        # T731: 2935-2937 (C-64 conflict resolution; 2 PMIDs re-verified).
        # T732: 2938-2940 (C-65 conflict resolution; 1 PMID re-verified).
        # T733: 2941-2943 (C-66 conflict resolution; 2 PMIDs re-verified).
        # T734: 2944-2946 (C-67 conflict resolution; 3 PMIDs re-verified).
        # T735: 2947-2949 (C-68 conflict resolution; 5 PMIDs re-verified).
        # T736: 2950-2952 (C-69 conflict resolution; 3 PMIDs re-verified).
        # T737: 2953-2955 (C-08 conflict resolution; 2 PMIDs re-verified).
        # T738: 2956-2958 (VA-60 reconciliation + S19.1 gap confirmation; 1 PMID).
        # T739: 2959-2960 (kontrol-23 classification; no literature).
        # T740: 2961-2962 (secrets 30->0 fix + hygiene inventory; no literature).
        # T741: 2963 (codebase_map refresh; no literature).
        # T742: 2964-2965 (H1 codemod batch-1 verified; no literature).
        # T743: 2966 (H1 codemod batch-2 verified; no literature).
        # T744: 2967 (H1 codemod batch-3 verified; no literature).
        # T745: 2968 (H1 codemod batch-4 verified; no literature).
        # T746: 2969 (H1 codemod batch-5 verified; no literature).
        # T747: 2970 (H1 codemod batch-6 verified; no literature).
        # T748: 2971 (H1 codemod batch-7 verified; no literature).
        # T749: 2972 (H1 codemod batch-8 verified; no literature).
        # T750: 2973 (H1 codemod batch-9 verified; no literature).
        # T751: 2974 (H1 codemod batch-10 verified; no literature).
        # T752: 2975 (H1 codemod batch-11 verified, 2 reverts; no literature).
        # T753: 2976 (H1 codemod batch-12 verified, va48 reverted; no literature).
        # T754: 2977 (H1 loop-batch codemod verified; no literature).
        # T755: 2978 (H1 batch-13 codemod verified, 4 reverts; no literature).
        # T756: 2979 (H1 revert root-cause; va44/97/48 verified, va45 open).
        # T757: 2980 (H1 va45 seed root-cause resolved + comprehensions).
        # T758: 2981 (H1 final batch verified, va75 reverted; no literature).
        # T759: 2982 (H1 last sites: hygiene 5->0; no literature).
        # T760: 2983 (C-08b discriminating-experiment design preregistered).
        # T761: 2984 (guidelines gate closed, 4/4 PASS; no literature).
        # T762: 2985 (C-68b VA-194 measurement-set design preregistered).
        # T763: 2986 (C-66b continuous-series + maternal-adjusted design).
        # T764: 2987 (C-67b generation x arrival-age x duration design).
        # T765: 2988 (HAM acquisition + VA reruns; no literature).
        # T766: 2989 (kontrol section-6 va06/va07 CSV reconciliation).
        # T767: 2990 (kontrol remaining-19 itemized reconciliation).
        # T768: 2991 (Ç-02b design preregistration).
        # T769: 2992 (Ç-07b design + liver full-text closure).
        # T770: 2993 (Ç-10b dual-tracer design preregistration).
        # T771: 2994 (Ç-11b acute swelling-SWELL1-lipolysis design).
        # T772: 2995 (Ç-12b species x sex x dose factorial design).
        # T773: 2996 (Ç-14b thermoneutral/inducible Nrf2 design).
        # T774: 2997 (Ç-15b multi-region gliosis time-course design).
        # T775: 2998 (Ç-32b two-compartment two-model mast design).
        # T776: 2999 (Ç-33b class-anchored human H3 weight design).
        # T777: 3000 (Ç-34b indication-matched new-user design).
        # T778: 3001 (Ç-35b adipocyte-H4R genetic + tradeoff design).
        # T779: 3002 (Ç-36b indication/class/window cohort design).
        # T780: 3003 (Ç-37b cesarean indication-matched design).
        # T781: 3004 (Ç-38b breastfeeding matched-cohort design).
        # T782: 3005 (Ç-39b maternal MR/sibling/RCT triangulation design).
        # T783: 3006 (Ç-40b diet-adjusted microbiome design + capsule verdict).
        # T784: 3007 (Ç-41b processing x ED factorial design).
        # T785: 3008 (Ç-42b snacking frequency x quality design).
        # T786: 3009 (Ç-43b shift-work inception design).
        # T787: 3010 (Ç-44b PFAS mixture/biopsy design + cohort verdict).
        # T788: 3011 (Ç-45b psychotropic inception design + switch verdict).
        # T789: 3012 (Ç-46b NNS-vs-water design).
        # T790: 3013 (Ç-47b POP biopsy/MR design + fate verdict).
        # T791: 3014 (Ç-48b organotin prospective design).
        # T792: 3015 (Ç-49b Ad36 seroconversion design).
        # T793: 3016 (Ç-50b MNP panel prospective design).
        # T794: 3017 (Ç-51b emulsifier realistic-dose design).
        # T795: 3018 (Ç-52b smoking-cessation PAF/MR design).
        # T796: 3019 (Ç-53b within-sibship MR design).
        # T797: 3020 (Ç-54b hyperpalatable isolated design).
        # T798: 3021 (Ç-55b DLW domain-decomposed series design).
        # T799: 3022 (Ç-56b repeated-metabolite phthalate design).
        # T800: 3023 (Ç-57b repeated bisphenol design).
        # T801: 3024 (Ç-58b repeated cortisol/DXA design).
        # T802: 3025 (Ç-59b standardized calorimetry design).
        # T803: 3026 (Ç-60b linoleic-acid flux design).
        # T804: 3027 (Ç-61b glycemic-index clamp/RCT design).
        # T805: 3028 (Ç-62b fructose biomarker design).
        # T806: 3029 (Ç-63b protein-leverage biomarker design).
        # T807: 3030 (Ç-64b iron CRP-adjusted design).
        # T808: 3031 (Ç-65b niacin 1-MNA design).
        # T809: 3032 (Ç-69b DLW plateau decomposition design).
        # T810: 3033 (Ç-44b PFAS NHANES execution).
        # T811: 3034 (Ç-57b BPA/BPS/BPF NHANES execution).
        # T812: 3035 (Ç-56b phthalate NHANES execution).
        # T813: 3036 (Ç-45b psychotropic NHANES execution).
        # T814: 3037 (Ç-52b smoking-cessation NHANES execution).
        # T815: 3038 (Ç-36b antibiotic-indication NHANES execution).
        # T816: 3039 (kontrol cikti exports VA27/28/29/35/35B/37/38).
        # T817: 3040 (Ç-34b acid-suppression NHANES execution).
        # T818: 3041 (Ç-53b macrosomia series execution).
        # T819: 3042 (Ç-61b carbohydrate-quantity NHANES execution).
        # T820: 3043 (Ç-64b ferritin NHANES execution).
        # T821: 3044 (Ç-63b protein-leverage NHANES execution).
        # T822: 3045 (Ç-65b niacin-intake NHANES execution).
        # T823: 3046 (Ç-33b antihistamine-indication NHANES execution).
        # T824: 3047 (Ç-55b GPAQ domain NHANES execution).
        # T825: 3048 (Ç-68b 1y weight-change NHANES execution).
        # T826: 3049 (Ç-60b linoleate-intake NHANES execution + INDEX compression).
        # T827: 3050 (verifiability disposition, no new run).
        # T828: 3051 (dots-connection synthesis, 00-OZET 3.7).
        # T829: 3052 (defter ported to research-engine, 3049 claims).
        # T830: 3053 (hypothesis+question layers ported).
        # T831: 3054 (file mirror into research-engine, 7133 files).
        # T832: 3055 (mirror refreshed incl. ham raw data, 7644 files).
        # T833: 3056 (incremental port to parity, engine=defter 3053).
        # T834: 3057 (second incremental port, engine=defter 3054 at run moment).
        # T835: 3058 (third incremental port, engine=defter 3055 at run moment).
        # T836: 3059 (fourth incremental port, engine=defter 3056 at run moment).
        # T837: 3060 (fifth incremental port, engine=defter 3057 at run moment).
        # T838: 3061 (sixth incremental port, engine=defter 3058 at run moment).
        # T839: 3062 (seventh incremental port, engine=defter 3059 at run moment).
        # T840: 3063 (eighth incremental port, engine=defter 3060 at run moment).
        # T841: 3064 (ninth incremental port, engine=defter 3061 at run moment).
        # T842: 3065 (tenth incremental port, engine=defter 3062 at run moment).
        # T843: 3066 (eleventh incremental port + INDEX compression).
        # T844: 3067 (twelfth incremental port, engine=defter 3064 at run moment).
        # T845: 3068 (thirteenth incremental port, engine=defter 3065 at run moment).
        self.assertEqual(summary["rows"], 3066)
        self.assertEqual(summary["verified"], 2952)
        self.assertEqual(summary["backfill"], 114)
        self.assertEqual(summary["range_1_481"], 481)
        self.assertEqual(summary["range_600_885"], 2469)

    def test_generated_files_are_fresh(self):
        self.assertEqual(sentez.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
