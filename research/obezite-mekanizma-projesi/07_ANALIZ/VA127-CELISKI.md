# VA127 — Kalan CNS kayıtları tam metin; çözülmemiş BBB çelişkisi; matris v63

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; çelişki uzlaştırılmadan kaydedilir.

## 1. Dört tam metin daha

VA125'in kalan 5 CNS kaydından **4'ünün** `fullTextXML` gövdesi okundu:

| PMID | Tam metin kanıtı |
|---|---|
| 40089786 | "`short-term fructose feeding… hippocampal inflammation characterized by increased LPS and TNFα… peripheral fructose may indeed reach the CNS`" |
| 42658300 | primer sıçan astrositleri fruktozu zamana ve derişime bağlı tüketiyor, Kₘ 2.8 ± 0.9 mM |
| 40297675 | fruktoz → hipokampus, ROS/neuroinflammation, tokluk sinyali ve artan yem alımı |
| 43043510 | endojen fruktoz "survival pathway"; hipokampusta β-amiloid birikimi |

PMID 42589311'in `fullTextXML` gövdesi boş döndü; özet düzeyinde kaldı, FULLTEXT_VERIFIED'e yükseltilmedi.

## 2. ⚠ Çözülmemiş çelişki

İki **doğrulanmış** kaynak birbirine karşı:

- **VA126 / PMID 41873554**: "`[6,6-²H₂]fructose… does not cross the BBB`" — MRS yöntem çalışması, fare.
- **VA127 / PMID 40089786**: "`peripheral fructose may indeed reach the CNS without an existing inflammatory insult`" — derleme, hipokampal iltihap verilerinden çıkarım.

Bunları uzlaştırmak için elimizde veri yok: biri doğrudan taşıyıcı/izotop ölçümü, diğeri dolaylı iltihap çıkarımı; tür ve yöntem de farklı. Bu yüzden **çelişki çözülmedi** — `VA127-celiski.csv` içinde iki iddia ve kaynakları yan yana yazıldı; grafe `PMID:40089786 → mek:BBB` `HYPOTHESIS_LINK` kenarı eklendi. Ne "fruktoz BBB'yi geçer" ne de "geçmez" kesin doğru olarak işaretlendi.

Bu, gap-record'un temel sorununun bir başka yüzü: "ölçüldü mü?" sorusu, "hangi yöntemle ve hangi çıkarımla?" sorusunu gizler.

## 3. Graf ve matris v63

| Ölçü | VA126 | VA127 |
|---|---|---|
| Kenar | 549 | **557** (+8) |
| Düğüm | 308 | 308 |
| Bileşen | 1 | 1 (korundu) |

Betweenness değişmedi (fruktoz 26057.6 > hipotalamus 9371.3 > leptin 9253.4). Yeni kenarlar mevcut düğümler arasında olduğu için topoloji korundu.

## 4. Dürüst kısıt

- 4/5 tam metin; bir kaynak özet düzeyinde.
- 40089786 derleme; "may reach" ifadesi kesin bulgu değil.
- Tanycyte/circumventricular organ sorgusu EPMC 503 nedeniyle hâlâ denenemedi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA100 (ROI seçimi), VA109 (zaman penceresi), VA118/119 (alt-örneklem), VA126 (sinyal kaynağı) ve şimdi VA127 (BBB geçişi): aynı literatür kümesinde **ölçümün hangi koşulda geçerli olduğunu** belirleyen beş farklı gizli değişken bulundu. Hiçbiri tek bir "ölçüldü mü?" alanına sığmıyor.

## 6. VA44 → VA127 zinciri

VA44–VA126 → **VA127: kalan CNS kayıtlarının 4'ü tam metin doğrulandı; BBB geçişi konusunda iki doğrulanmış kaynak çelişiyor ve çözülmeden kaydedildi; 557 kenar/308 düğüm; matris v63**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va127_fulltext_tamamla.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
