# MAKALE YAZIM REHBERİ — 06_MAKALELER için AI protokolü

> **Bu dosya kimin için:** Bu projede yeni bir makale yazacak herhangi bir AI ajanı. [README.md](README.md) makalelerin listesini tutar; bu dosya **nasıl** yazılacağını tutar.
> **Neden var:** Makale 1 ve Makale 2'nin yazım süreci boyunca gerçek hatalar yapıldı ve düzeltildi (özgünlük iddiası doğrulanmadan yazılmış, iki gerçek istatistik hatası bulunmuş). Bu rehber o hataların tekrarlanmaması için var — her madde ya bir hatadan ya da onu önleyen bir kontrolden geliyor.

---

## 1. Bir bulgu ne zaman makaleye dönüşür

**Zorunlu ön koşullar (hepsi):**

1. **Kaynak D1 veya D3/E1 kalitesinde kendi hesabımız olmalı.** Yalnızca literatür sentezi olan raporlar (`VA-30/31/32/33/36` gibi "🔍 Literatür Sentezi" etiketli dosyalar) **kaynak olamaz** — bunlar hipotez notudur, bulgu değil ([DUZELTME-2026-09-25.md](../07_ANALIZ/DUZELTME-2026-09-25.md)).
2. **Kaynak rapor [DUZELTME-2026-09-25.md](../07_ANALIZ/DUZELTME-2026-09-25.md)'de listelenmiş "confounder kontrolsüz" kümesinden olmamalı** — VA-23/24/25/26-OSM/27-38 kümesi düzeltilene kadar makaleye giremez (README §5 kuralı zaten böyle).
3. **Sayılar [INDEX §6h](../INDEX.md) tarzı bir doğrulamadan geçmiş olmalı** — raporun kendi CSV/betik çıktısıyla en az bir kez çapraz kontrol edilmiş olması gerekir. Geçmemişse, makaleye başlamadan önce doğrula (aşağıdaki §4).
4. **Özgünlük kontrolü yapılabilir olmalı** — konunun WebSearch ile "bu zaten yayımlanmış mı" diye taranabilir olması gerekir (aşağıdaki §3).

**Aday seçerken sor:** *"Bu bulgu, projenin kendi hesapladığı, doğrulanmış, ve muhtemelen yayımlanmamış bir şey mi?"* Dördüne de evetse aday iyidir.

---

## 2. Süreç — sırayla

### Adım 0 — Aday listesini oku
[README.md](README.md)'nin "Değerlendirilip elenen adaylar" ve "Sıradaki adaylar" tablolarını oku. Elenmiş bir adayı tekrar önerme; sıradaki adaylardan seçmek veya yeni bir VA raporundan seçmek en hızlı yol.

### Adım 1 — Kaynak raporu tam oku, ham CSV'yi tekrar oku
Rapordaki hiçbir sayıya güvenme — kaynak `cikti/*.csv` dosyasını **kendin** aç ve karşılaştır. (Makale 2'de bu adım iki gerçek hata buldu: "12/13 anlamlı" aslında 11/13'tü, "log-unit başına" aslında "BMI birimi başına"ydı — ikisi de rapor metninde vardı, kaynak CSV'yle karşılaştırılınca çıktı.)

### Adım 2 — Özgünlük kontrolü (K13 tarzı: yazmadan önce)
Makaleyi yazmadan **önce**, WebSearch ile konunun ana iddiasını ara (yazar isimleri değil, **bulgu**: "obesogen temporal trend biomonitoring" gibi). Amaç üç şeyi bulmak:
1. Bu tam bulgu zaten yayımlanmış mı (varsa makale yazılmaz, ya da açıkça "replikasyon" olarak çerçevelenir)?
2. Yakın ama farklı bir çalışma var mı (varsa makalenin "katkısı" o farkla sınırlı tutulur — bkz. §5)?
3. Sahip olduğun sayıları bağımsız olarak destekleyen/çürüten bir referans var mı (varsa validasyon çapası olarak kullanılabilir — Makale 2'de kurşun/Wang 2021 karşılaştırması gibi)?

**Makale 1'in dersi:** Bu adım atlanınca "dilation, not shift" iddiası AJCN 2015'te neredeyse birebir zaten yayımlanmış çıktı — makale yarı yazıldıktan sonra bulundu, geri dönüp bütün §5'i yeniden yazmak gerekti. **Adım 2 Adım 3'ten (yazmadan) önce gelmeli, sonra değil.**

### Adım 3 — Taslağı yaz
Aşağıdaki iskeleti kullan (§3). Her sayıyı yazarken kaynağını (hangi CSV satırı, hangi rapor) aklında tut — istersen LaTeX yorumu olarak (`% kaynak: va21_sekuler.csv satır 3`) geçici not düş, yayına hazırlarken temizlenir.

### Adım 4 — Yöntem bölümünü tam yaz
Kısa bir "WLS kullanıldı" cümlesi yetmez. Şunlar mutlaka olmalı: popülasyon tanımı (yaş aralığı, dışlama kriterleri), ağırlık değişkeni ve önceliklendirme sırası (birden fazla ağırlık varsa), döngü/KANONIK_SERI ele alışı, tam regresyon denklemi, LOD/eksik veri kuralı varsa belirtilmeli, kümeleme/robust SE yöntemi. (Makale 2'nin ilk hâli bunu atlamıştı; genişletilirken eklendi — [INDEX §6h](../INDEX.md) tarzı bir okurun "bunu nasıl tekrar hesaplarım" sorusuna cevap vermeli.)

### Adım 5 — Literatür araştırması, gerçek kaynaklarla
Her `\bibitem` gerçek olmalı: yazar, yıl, dergi, cilt, sayfa — WebSearch ile doğrula. Tek bir sayı bile bulamıyorsan (örn. yazar adı paywall arkasında), LaTeX yorumu olarak açıkça işaretle (Makale 1'deki `widening2015` örneği: "⚠ AUTHOR NAME UNVERIFIED"). **Asla yazar/dergi/yıl uydurma** — K12 ihlalidir.

### Adım 6 — Dil ve hedge standardı
- Her iddia hedge'lenmiş olmalı ("may", "consistent with", "compatible with" — kullanıcının kendi preprint tarzı böyledir).
- Çürütülemez dil yasak ("proves", "definitively establishes", "kusursuz" tarzı — bkz. [DUZELTME §A.4](../07_ANALIZ/DUZELTME-2026-09-25.md)).
- Her makalede bir **"Relationship to prior literature"** veya benzeri alt bölüm olmalı — hangi kısım gerçekten yeni, hangi kısım mevcut literatürle örtüşüyor, açıkça ayrılmalı (Adım 2'nin sonucu buraya yazılır).
- Sınırlamalar bölümü zorunlu; en az bir "bu sonucu neyin çürüteceği" (falsification criteria) cümlesi olmalı.

### Adım 7 — Sözdizimsel doğrulama (ortamda LaTeX derleyicisi yok)
Ortamda `pdflatex`/`xelatex`/`tectonic` yok ([INDEX §4.6](../INDEX.md)). Her düzenlemeden sonra PowerShell ile elle say:

```powershell
$f = "06_MAKALELER/<dosya>.tex"
$c = Get-Content $f -Raw
"braces: open=$(([regex]::Matches($c,'\{')).Count) close=$(([regex]::Matches($c,'\}')).Count)"
"dollar: $((([regex]::Matches($c,'\$')).Count)) (çift olmalı)"
"begin=$(([regex]::Matches($c,'\\begin\{')).Count) end=$(([regex]::Matches($c,'\\end\{')).Count)"
$cites = [regex]::Matches($c,'\\cite\{([^}]+)\}') | % { $_.Groups[1].Value -split ',' } | % { $_.Trim() } | Sort -Unique
$bib   = [regex]::Matches($c,'\\bibitem\{([^}]+)\}') | % { $_.Groups[1].Value } | Sort -Unique
"cite-bibitem eşleşmiyor: $((Compare-Object $cites $bib).InputObject -join ', ')"
```

Brace eşit, `$` çift, begin=end, cite/bibitem birebir eşleşmeli. Bu proje çapında zaten kullanılan yöntem — yeniden icat etme.

### Adım 8 — Yayınla ve iz bırak
1. [README.md](README.md)'ye yeni satır ekle: dosya, konu, kaynak rapor(lar), özgünlük notu, durum.
2. [INDEX.md](../INDEX.md) §7 tablosuna ekle.
3. Kaynak `VA-XX-RAPOR.md` dosyasına "bu makalede kullanıldı" notu düşmeye gerek yok (README zaten tersinden bağlıyor) ama kaynak rapor sonradan düzeltilirse (⚠ DÜZELTME bloğu eklenirse) makale de gözden geçirilmeli — bu yüzden README'deki kaynak-rapor bağlantıları **her zaman güncel dosya adına** işaret etmeli.

---

## 3. Standart iskelet (Makale 1 ve 2'den damıtıldı)

```
\title / \author / \date (Preprint, akran değerlendirmesinden geçmemiş uyarısı)
\begin{abstract}   — tek paragraf, sayılarla, hedge'li
\section{Introduction}   — hipotezin arka planı + bu makalenin spesifik test ettiği boşluk
\section{Data and Methods}
  \subsection{Population and sample}
  \subsection{[varsa] Creatinine/LOD/özel düzeltmeler}
  \subsection{Survey weighting}
  \subsection{[varsa] Cycle coverage / KANONIK_SERI}
  \subsection{Statistical models}   — tam denklem
\section{Results}
  — en az bir tablo (booktabs), \label ile referanslanır
  — her sayı kaynak CSV'yle önceden çapraz kontrol edilmiş olmalı
\section{Discussion}
  \subsection{What this does, and does not, show}
  \subsection{Relationship to prior literature}   — Adım 2'nin sonucu
  \subsection{Limitations}   — numaralı liste
  \subsection{What would strengthen or weaken this conclusion}
\section{Conclusion}
\section*{Data Availability}
\begin{thebibliography}
```

---

## 4. Doğrulama kontrol listesi (yayınlamadan önce, son kez)

- [ ] Her tablo hücresi kaynak CSV'yle bire bir eşleşiyor mu (yuvarlama hariç)?
- [ ] Metindeki her "X/Y anlamlı" tarzı sayım, tablodaki p-değerleriyle **kendi kendine** yeniden sayılarak doğrulandı mı? (Makale 2'nin iki hatası da böyle bir sayımdaydı.)
- [ ] Her `\cite{}` gerçek bir yayına mı işaret ediyor; yazar/yıl/dergi WebSearch ile doğrulandı mı?
- [ ] Özgünlük iddiası (varsa) gerçek bir arama sonucuna mı dayanıyor, yoksa varsayım mı?
- [ ] Çürütülemez dil var mı (tara: "kusursuz", "proves", "kesin olarak", "%100")?
- [ ] Brace/`$`/begin-end/cite-bibitem sayıları eşleşiyor mu (§2 Adım 7)?
- [ ] README.md ve INDEX §7 güncellendi mi?

---

## 5. Sık yapılan hatalar (gerçek örneklerden)

| Hata | Nerede oldu | Ders |
|---|---|---|
| Özgünlük kontrolü yazdıktan **sonra** yapıldı | Makale 1 | Adım 2 Adım 3'ten önce gelmeli |
| Rapor metnindeki bir sayım cümlesi ("12/13 anlamlı") kaynak tabloyla çapraz kontrol edilmeden makaleye taşındı | Makale 2 | Her sayım cümlesi kendi tablosundan yeniden sayılmalı |
| Regresyon değişkeninin birimi yanlış tarif edildi ("log-unit" yerine "BMI birimi") | Makale 2 | Betiğin kendi kod satırına bak, yalnızca rapor metnine güvenme |
| Bibliyografi anahtarı ile gerçek yayın yılı uyuşmuyordu (`legeay2019` ama yayın 2017) | Makale 1 | Anahtar adı da bir doğrulama noktasıdır |
| Validasyon çapası (örn. kurşun/leaded gasoline) "bağımsız olarak iyi bilinir" denip kaynaksız bırakıldı | Makale 2 (ilk hâli) | Her karşılaştırma noktası da kendi kaynağını ister |
