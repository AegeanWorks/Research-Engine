# VA128 — BBB çelişkisi bölgesel istisnayla çözüldü; tanycit/ÇVO düğümleri; matris v64

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; çelişki çözülürse çözüm kaynağı da yazılır.

## 1. Çelişkinin çözümü

VA127'de iki doğrulanmış kaynak çelişiyordu: izotop/MRS çalışması fruktozun BBB'yi geçmediğini söylüyor, iltihap derlemesi periferik fruktozun CNS'e ulaşabileceğini öne sürüyordu.

**PMID 39822067 tam metni** bunu bölgesel bir istisnayla çözüyor:

> "`An exception to this are brain regions, such as the hypothalamus and circumventricular organs, which are irrigated by **fenestrated capillaries**, allowing rapid and direct response to various blood components.`"

Yani BBB tek tip değil: hipotalamus ve sirkümventriküler organlarda (ÇVO) kapiller pencereli; geri kalan beyin parankiminde fruktoz dışarıda kalıyor. **İki bulgu da kendi bölgesinde doğru**; çelişki "BBB her yerde aynı" varsayımındandı. Çözüm `VA128-celiski-cozum.csv` içinde kaynaklarıyla birlikte yazıldı; VA127 kaydı silinmedi (eklendi).

## 2. Yeni düğümler ve devre

| Yeni düğüm | Dayanak |
|---|---|
| `mek:tanycit` | PMID 29178321 — hipotalamik tanycitlerde GLUT2 knockdown tokluk/yem davranışını değiştiriyor (sıçan); PMID 35807744 — kısa süreli sükroz diyeti erişkin hipotalamus nöral öncülerini etkiliyor |
| `mek:CVO` | PMID 39822067 — pencereli kapiller; PMID 35807744 — median eminence ve area postrema |

Böylece "kan kaynaklı fruktoz → ÇVO/tanycit → hipotalamus → iştah" yolu haritada ilk kez somut. `mek:tanycit` ayrıca `mek:istah_davranis`'a bağlandı.

Diğer doğrulamalar: PMID 32789766 (beyin glukoz taşıyıcıları, GLUT1-6/SGLT1) `mek:BBB` ve `mek:GLUT5`'e; PMID 42360090 (SLC2A5-aracılı fruktoz metabolizması, CNS lenfoması) `mek:GLUT5`'e bağlandı.

⚠ 29178321 ve 35807744 sıçan; `ANIMAL_MECHANISM`. İnsan tanycit kanıtı bu turda yok.

## 3. Graf ve matris v64

| Ölçü | VA127 | VA128 |
|---|---|---|
| Kenar | 557 | **570** (+13) |
| Düğüm | 308 | **315** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 26837.5 > **hipotalamus 10516.0** > leptin 9474.1 > POMC-AgRP 8088.7 > iştah 5809.7 > iddia2263 5641.8. Hipotalamus, yeni tanycit/ÇVO kenarlarıyla leptinin 1042 puan önüne geçti — yine eklenecek kenarlara duyarlı bir topolojik ölçü.

## 4. Dürüst kısıt

- 39822067 bir **derleme**; fenestrasyon ifadesi literatür özeti, yeni deney değil.
- Bölgesel çözüm, "fruktoz hipotalamusa girer" anlamına gelmez; yalnızca bariyerin o bölgede pencere sunduğunu söyler.
- §A.4 korundu; K12e korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA127'de iki kaynağı "birbiriyle çelişiyor" diye kaydettik. VA128'de çelişkinin kaynağı **kaynaklar değil, ortak varsayımımızdı** (BBB'nin homojen olduğu). Yani bir çelişki gördüğümüzde ilk sorulacak soru "hangi kaynak haklı?" değil, "hangi gizli varsayımı paylaşıyorlar?" olmalı. Bu, gap-record'un tek alanlı yapısının kaçırdığı bir başka ayrım.

## 6. VA44 → VA128 zinciri

VA44–VA127 → **VA128: BBB çelişkisi bölgesel fenestrasyonla çözüldü; tanycit ve ÇVO düğümleri eklendi; 570 kenar/315 düğüm; matris v64**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va128_bbb_cozum.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
