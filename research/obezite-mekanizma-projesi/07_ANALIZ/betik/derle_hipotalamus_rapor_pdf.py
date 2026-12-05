"""
Hipotalamik Mekanizma Modeli: Kapsamlı HTML Raporu Oluşturma ve Edge Headless ile PDF'e Dönüştürme Betiği
"""

import os
import subprocess
import base64
from pathlib import Path

def generate_report():
    base_dir = str(Path(__file__).resolve().parents[1] / "cikti")
    os.makedirs(base_dir, exist_ok=True)
    
    png_path = os.path.join(base_dir, "hipotalamik_devre_semasi.png")
    html_path = os.path.join(base_dir, "hipotalamik_mekanizma_modeli.html")
    pdf_path = os.path.join(base_dir, "hipotalamik_mekanizma_modeli.pdf")
    
    # Read PNG and encode to base64 for self-contained rendering
    with open(png_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode("utf-8")
        
    html_content = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hipotalamik Nöroinflamasyon, Tanisitler ve Setpoint Savunması Mekanistik Raporu</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 18mm 15mm 18mm 15mm;
            @bottom-right {{
                content: counter(page);
                font-size: 9pt;
                color: #64748b;
            }}
        }}
        
        * {{
            box-sizing: border-box;
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            color: #0f172a;
            background-color: #ffffff;
            line-height: 1.55;
            font-size: 10.5pt;
            margin: 0;
            padding: 0;
        }}
        
        header {{
            border-bottom: 2px solid #0284c7;
            padding-bottom: 15px;
            margin-bottom: 25px;
        }}
        
        .badge {{
            display: inline-block;
            font-size: 8pt;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            padding: 3px 8px;
            border-radius: 4px;
            background: #e0f2fe;
            color: #0369a1;
            margin-bottom: 8px;
        }}
        
        h1 {{
            font-size: 18pt;
            color: #0f172a;
            margin: 5px 0 8px 0;
            line-height: 1.25;
            font-weight: 800;
        }}
        
        .subtitle {{
            font-size: 11pt;
            color: #475569;
            margin: 0;
            font-weight: 500;
        }}
        
        .meta {{
            font-size: 8.5pt;
            color: #64748b;
            margin-top: 10px;
        }}
        
        h2 {{
            font-size: 13pt;
            color: #0369a1;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 4px;
            margin-top: 24px;
            margin-bottom: 10px;
            page-break-after: avoid;
            font-weight: 700;
        }}
        
        h3 {{
            font-size: 11pt;
            color: #1e293b;
            margin-top: 14px;
            margin-bottom: 6px;
            page-break-after: avoid;
            font-weight: 600;
        }}
        
        p {{
            margin-top: 0;
            margin-bottom: 10px;
            text-align: justify;
        }}
        
        .card {{
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            padding: 12px 14px;
            margin-bottom: 14px;
            page-break-inside: avoid;
        }}
        
        .card-danger {{
            background: #fff1f2;
            border-color: #fecdd3;
            color: #9f1239;
        }}
        
        .card-warning {{
            background: #fffbeb;
            border-color: #fde68a;
            color: #92400e;
        }}
        
        .card-info {{
            background: #f0f9ff;
            border-color: #bae6fd;
            color: #075985;
        }}
        
        .card-success {{
            background: #f0fdf4;
            border-color: #bbf7d0;
            color: #166534;
        }}
        
        .two-col {{
            display: flex;
            gap: 15px;
            margin-bottom: 12px;
        }}
        
        .col {{
            flex: 1;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 9pt;
            margin: 12px 0 16px 0;
            page-break-inside: avoid;
        }}
        
        th, td {{
            border: 1px solid #cbd5e1;
            padding: 6px 10px;
            text-align: left;
        }}
        
        th {{
            background-color: #f1f5f9;
            color: #1e293b;
            font-weight: 700;
        }}
        
        tr:nth-child(even) td {{
            background-color: #f8fafc;
        }}
        
        .diagram-container {{
            margin: 20px 0;
            page-break-inside: avoid;
            page-break-before: always;
            text-align: center;
        }}
        
        .diagram-container img {{
            width: 100%;
            max-width: 100%;
            border-radius: 6px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            border: 1px solid #cbd5e1;
        }}
        
        .diagram-caption {{
            font-size: 8.5pt;
            color: #64748b;
            margin-top: 8px;
            font-style: italic;
        }}
        
        .formula-box {{
            background: #0f172a;
            color: #38bdf8;
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            padding: 10px 14px;
            border-radius: 6px;
            font-size: 8.5pt;
            margin: 10px 0;
            line-height: 1.45;
        }}
        
        ul, ol {{
            margin-top: 0;
            margin-bottom: 10px;
            padding-left: 20px;
        }}
        
        li {{
            margin-bottom: 4px;
        }}
        
        .page-break {{
            page-break-before: always;
        }}
    </style>
</head>
<body>

    <header>
        <div class="badge">Biyolojik Sistemler &amp; Hipotalamik Biyofizik Raporu</div>
        <h1>Hipotalamik Nöroinflamasyon, Tanisit Biyolojisi ve Setpoint Savunması</h1>
        <div class="subtitle">Redoks Stres, Glukoz Algılama, Glial Polarite (IKKβ/NF-κB) ve pRb Kapısı Mekanistik Modeli</div>
        <div class="meta">Tarih: Ekim 2026 | Odak: Moleküler Sinirbilim &amp; Enerji Dengesi | Dosya: hipotalamik_mekanizma_modeli.pdf</div>
    </header>

    <h2>1. Nedensellik Yönü: Kilo Kaybı, Adipoz Lipoliz ve Çift Yönlü Nöroinflamatuar Döngü</h2>
    <p>
        Klasik bakış açısı nöroinflamasyonu yalnızca kronik yüksek yağlı beslenmenin (HFD) bir sonucu olarak görürken; modern literatür 
        (<em>Thaler et al., 2012; Valdearcos et al., 2017; Hall et al., 2015; Zemer et al., 2025</em>) sürecin 
        <strong>çift yönlü, kendini besleyen bir geribildirim döngüsü (closed-loop feedback)</strong> olduğunu kanıtlamıştır.
    </p>

    <div class="two-col">
        <div class="col card card-warning">
            <h3 style="color:#b45309; margin-top:0;">Faz 1: Diyet Tetiklemesi (İlk 24–72 Saat)</h3>
            <p style="font-size:9pt; margin-bottom:0;">
                HFD maruziyetinin ilk 24-72 saati içinde, obezite ve adipozite gelişmeden önce arkuat nükleusta mikroglia ve astrositler uyarılır. 
                Bu ilk nöroinflamatuar dalga, iştah devresini yukarı kaydırarak primer obeziteye zemin hazırlar (<em>Thaler 2012</em>).
            </p>
        </div>
        <div class="col card card-danger">
            <h3 style="color:#b91c1c; margin-top:0;">Faz 2: Kilo Kaybı ve Lipotoksik Alevlenme</h3>
            <p style="font-size:9pt; margin-bottom:0;">
                Hızlı kilo kaybı / kalori kısıtlamasında adipositlerde ATGL/HSL kaynaklı masif lipoliz devreye girer. 
                Dolaşıma taşan NEFA ve 4-HNE, hipotalamik TLR4'ü yeniden uyararak nöroinflamasyonu akut olarak alevlendirir (<em>Zemer 2025</em>).
            </p>
        </div>
    </div>

    <p>
        <strong>Kompansatuar İştah Motoru (Setpoint Savunması):</strong> Kilo kaybı sırasında fırlayan bu lipotoksik ve mikroglial sitokin akışı 
        (TNF-α, IL-1β), arkuat nükleusta <strong>AgRP nöronlarının çevresindeki perinöronal ağı (PNN / Tenascin-R) kalınlaştırarak nörofibrozise yol açar</strong> 
        (<em>Beddows et al., 2024</em>). Bu patolojik CS-GAG matrisi insülini elektrostatik olarak hapsedip nöronal insülin reseptörüne erişimini engeller; 
        böylece AgRP üzerindeki insülin freni kalkar ve nöronlar tonik spontan ateşleme (%82 aktif) moduna kilitlenir. Aynı esnada serbest yağ asitleri ve 4-HNE, 
        anoreksijenik <strong>POMC nöronlarında K<sub>ATP</sub> kanallarını açarak tokluk ateşlemesini susturur</strong>.
        Böylece kaybedilen her 1 kg ağırlık için organizma günde <strong>+100 kcal kompansatuar açlık</strong> üretir (<em>Polidori, Seeley &amp; Hall, 2016; Ferrannini &amp; Hall, 2015</em>) 
        ve savunulan eski setpoint'e dönene kadar durmayan biyolojik bir iştah motoru çalışır.
    </p>

    <h2>2. Hipotalamusta Substrat Bölüşümü, Redüktif Stres ve Oksidatif Stres</h2>
    <p>
        Hipotalamusta hücre içi redoks dengesi, glukoz algılama ve tokluk ateşlemesinin biyoenerjetik zeminini oluşturur. 
        Enerji aşırılığında hücre iki zıt kutuplu stres arasında sıkışır:
    </p>

    <div class="two-col">
        <div class="col card card-danger">
            <h3 style="color:#b91c1c; margin-top:0;">Redüktif Stres (NADH Aşırı Yükü)</h3>
            <ul>
                <li>Aşırı glikolitik akış ve glukoz taşkını sitozolik ve mitokondriyal <strong>NADH/NAD⁺</strong> oranını aşırı yükseltir.</li>
                <li>Elektron Taşıma Zincirinde Kompleks I ve Kompleks III elektronları oksijene verimli aktaramayacak kadar doyar.</li>
                <li><strong>Ters Elektron Taşınımı (RET):</strong> Kompleks I üzerinde elektronlar ters kaçarak doğrudan süperoksit üretir. 
                İndirgeyici eşdeğer fazlalığı paradoksal olarak sekonder bir ROS patlamasına yol açar.</li>
            </ul>
        </div>
        <div class="col card card-warning">
            <h3 style="color:#b45309; margin-top:0;">Oksidatif Stres &amp; 4-HNE Toksisitesi</h3>
            <ul>
                <li>Doymuş ve çoklu doymamış yağ asitlerinin (palmitat, linoleat) kontrolsüz akışı β-oksidasyonu tüketir.</li>
                <li>Lipit peroksidasyonu sonucu sitotoksik <strong>4-HNE (4-hidroksinonenal)</strong> ve MDA açığa çıkar.</li>
                <li>4-HNE, POMC nöronlarında UCP2 uncoupling proteinini aşırı aktive ederek mitokondriyal potansiyeli çökertir ve tokluk salınımını felç eder.</li>
            </ul>
        </div>
    </div>

    <h2>3. Üçüncü Ventrikül (3V), Tanisitler, Ependim ve Glukoz Algılama Mekanizması</h2>
    <p>
        Üçüncü ventrikül tabanını döşeyen özelleşmiş radyal glial hücreler olan <strong>tanisitler</strong>, 
        beyin omurilik sıvısı (BOS) ile hipotalamik parankim arasındaki metabolik geçişi ve glukoz algılamayı yönetir:
    </p>
    
    <div class="card card-info">
        <h3 style="color:#0369a1; margin-top:0;">Tanisitik Glukoz Algılama Basamakları (Glucosensing)</h3>
        <ol>
            <li><strong>Glukoz Alımı:</strong> BOS'taki glukoz yüksek kapasiteli <strong>GLUT2</strong> taşıyıcıları ile tanisite alınır.</li>
            <li><strong>Glukokinaz Fosforilasyonu:</strong> Düşük afiniteli <strong>GCK (HK4)</strong> enzimi, sadece fizyolojik eşiği aşan glukozda devreye girerek metabolik sensör görevi görür.</li>
            <li><strong>K<sub>ATP</sub> Kapanması:</strong> Yükselen ATP/ADP oranı plazma membranındaki K<sub>ATP</sub> kanallarını kapatır.</li>
            <li><strong>Depolarizasyon &amp; Ca<sup>2+</sup> Dalgası:</strong> Membran depolarizasyonu L-tipi Ca<sup>2+</sup> kanallarını açar; <strong>Konneksin-43 (Cx43) hemikanalları</strong> üzerinden hücre dışına ATP salınarak ventriküler duvarda Ca<sup>2+</sup> dalgası yayılır.</li>
            <li><strong>Laktat Mekiği (TNLS):</strong> Tanisitler glukozu LDH-A ile Laktata çevirir; <strong>MCT1/4</strong> ile dışarı pompalar. Arkuat POMC nöronları bu laktatı <strong>MCT2</strong> üzerinden alarak tokluk sinyali için yakıt olarak kullanır.</li>
        </ol>
    </div>

    <div class="page-break"></div>

    <h2>4. Hücresel Soylar, Moleküler Belirteçler ve Genetik Araçlar</h2>
    <p>
        Ventriküler duvardaki hücre tiplerinin genetik ve anatomik kimlikleri, deneysel manipülasyonlarda kritik farklılıklar gösterir:
    </p>

    <table>
        <thead>
            <tr>
                <th>Hücre Tipi</th>
                <th>Anatomik Konum</th>
                <th>Pozitif Belirteçler</th>
                <th>Negatif Belirteçler</th>
                <th>Seçici Cre Sürücüsü</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Ependimosit</strong></td>
                <td>Dorsal 3V Tavanı &amp; Duvarı</td>
                <td>S100β, Foxj1, Silyer antijenler</td>
                <td>RAX, DARPP-32</td>
                <td><em>Foxj1-Cre</em></td>
            </tr>
            <tr>
                <td><strong>α-Tanisit (α1, α2)</strong></td>
                <td>Lateral 3V Duvarı (VMH komşuluğu)</td>
                <td>Vimentin, Nestin, Sox2, (dorsal GFAP±)</td>
                <td>DARPP-32 (genelde negatif)</td>
                <td><em>Rax-CreERT2</em></td>
            </tr>
            <tr>
                <td><strong>β-Tanisit (β1, β2)</strong></td>
                <td>3V Tabanı &amp; Median Eminens</td>
                <td><strong>Vimentin, RAX, DARPP-32</strong></td>
                <td><strong>GFAP (Kesinlikle Negatif!)</strong></td>
                <td><strong><em>Rax-CreERT2</em></strong></td>
            </tr>
            <tr>
                <td><strong>Parankimal Astrosit</strong></td>
                <td>Hipotalamik Parankim (ARC/VMH)</td>
                <td><strong>GFAP</strong>, Aldh1l1, GLAST (Slc1a3)</td>
                <td>RAX, DARPP-32</td>
                <td><em>Gfap-CreERT2</em></td>
            </tr>
        </tbody>
    </table>

    <div class="card card-warning">
        <strong>Önemli Metodolojik Uyarı:</strong> Median eminens β-tanisitleri GFAP eksprese etmediğinden, 
        <em>Gfap-CreERT2</em> sürücüsü (<em>Douglass et al., 2017</em>) yalnızca parankimal astrositleri hedefler ve median eminens kan-BOS bariyerini oluşturan tanisitleri dışarıda bırakır. 
        Tanisitleri seçici olarak hedeflemek için <strong><em>Rax-CreERT2</em></strong> (<em>Yoo et al., 2020</em>) kullanılması şarttır.
    </div>

    <h2>5. Glial İnflamatuar Sinyal Polaritesi: Astrositik vs. Tanisitik IKKβ/NF-κB Ayrımı</h2>
    <p>
        IKKβ / NF-κB inflamatuar sinyali hipotalamusta tek yönlü bir etki doğurmaz; hücre tipine bağlı olarak 
        <strong>diametrik olarak zıt iki fizyolojik fenotip</strong> üretir:
    </p>

    <div class="two-col">
        <div class="col card card-danger">
            <h3 style="color:#b91c1c; margin-top:0;">Astrositik NF-κB: Oreksijenik Motor</h3>
            <p style="font-size:9pt;">
                <strong>Kaynak:</strong> <em>Douglass et al., 2017 (Mol Metab)</em><br>
                <strong>Mekanizma:</strong> Parankimal astrositlerde IKKβ/NF-κB aktivasyonu IL-1β, TNF-α ve IL-6 salgılatır.<br>
                <strong>Etki:</strong> AgRP nöronlarını uyarır, POMC'yi baskılar. <strong>Aşırı yeme (hiperfaji) ve obezite progresyonu yaratır.</strong><br>
                <strong>Nakavt:</strong> Astrositik IKKβ silindiğinde obezite önlenir!
            </p>
        </div>
        <div class="col card card-success">
            <h3 style="color:#15803d; margin-top:0;">Tanisitik NF-κB: Anoreksijenik Fren</h3>
            <p style="font-size:9pt;">
                <strong>Kaynak:</strong> <em>Böttcher et al., 2020 (Mol Metab)</em><br>
                <strong>Mekanizma:</strong> Median eminens tanisitlerinde NEMO/IKKβ/NF-κB yolu COX-2 (<em>Ptgs2</em>) enzimini indükler.<br>
                <strong>Etki:</strong> Median eminense <strong>Prostaglandin E<sub>2</sub> (PGE<sub>2</sub>)</strong> salgılanarak hastalık anoreksisi ve tokluk üretir.<br>
                <strong>Nakavt:</strong> Tanisitik IKKβ/NEMO silindiğinde gıda alımı <strong>artar</strong>!
            </p>
        </div>
    </div>

    <h2>6. Arkuat Nükleus Efektör Devresi ve pRb / E2F1 Kapısı</h2>
    <p>
        Post-mitotik POMC nöronlarının kimlik ve tokluk fonksiyonunun korunmasında <strong>Retinoblastoma proteini (pRb, <em>Rb1</em>)</strong> kritik bir bekçidir:
    </p>

    <div class="card card-info">
        <h3 style="color:#0369a1; margin-top:0;">pRb Kapısı ve "Hayalet POMC" (Ghost POMC) Mekanizması</h3>
        <ul>
            <li><strong>Fizyolojik Kilit:</strong> Hipofosforile pRb, E2F1 transkripsiyon faktörünü sıkıca bağlayarak post-mitotik POMC nöronunu hücre döngüsü stresinden korur; <em>Pomc</em> gen ekspresyonu aktiftir.</li>
            <li><strong>Metabolik Stres Altında:</strong> Kronik HFD, lipotoksisite ve nöroinflamasyon AMPK ve CDK yolaklarını tetikler (<em>Lu et al., 2013; Model Sentezi</em>). pRb hiperfosforile olur (<strong>pRb-P</strong>) ve E2F1 serbest kalır.</li>
            <li><strong>Yapay Nakavt Yanılgısı:</strong> <em>Lu et al. (2013)</em> POMC nöronlarında <em>Rb1</em> genini tamamen sildiğinde hücrelerin döngüye girmeye çalışıp apoptoz ile öldüğünü öne sürmüştü.</li>
            <li><strong>Fizyolojik Gerçeklik:</strong> <em>Léon et al. (2024)</em> ve <em>Zemer et al. (2025)</em> çalışmalarında gösterildiği üzere, fizyolojik diyet obezitesinde ve kilo döngülerinde nöronlar ölmez! Bunun yerine <em>Pomc</em> lokusu epigenetik olarak kilitlenir; nöronlar yapısal olarak hayatta kalır ancak α-MSH salgılayamaz: <strong>"Hayalet POMC" (Ghost POMC)</strong>.</li>
            <li><strong>Geri Dönüş:</strong> Lipotoksisite yatıştığında ve metabolik denge sağlandığında Hayalet POMC nöronları yeniden <em>Pomc</em> transkripsiyonuna başlar.</li>
        </ul>
    </div>

    <div class="diagram-container">
        <h2 style="border-bottom:none; margin-bottom:12px;">Entegre Mekanizma ve Devre Şeması</h2>
        <img src="data:image/png;base64,{img_b64}" alt="Hipotalamik Mekanizma Şeması">
        <div class="diagram-caption">
            Şekil 1: Hipotalamik nöroinflamasyon, tanisit glucosensing, glial sinyal polaritesi, redoks stres ve arkuat nükleus pRb setpoint savunma devresi (Vektörel Çözünürlük: 300 DPI).
        </div>
    </div>

    <div class="page-break"></div>

    <h2>7. Entegre Mekanizma Özeti ve Matematiksel/Biyolojik Formülasyon</h2>
    <div class="formula-box">
Kilo Kaybı / Enerji Açığı
  └── Adipoz Dokuda ATGL/HSL Masif Lipolizi
        └── Dolaşıma NEFA + 4-HNE + Makrofaj Salınımı (CLS r=0.691, Zemer 2025)
              └── Median Eminens & Arkuat Mikrogliasında TLR4 Uyarımı + AgRP PNN Nörofibrozisi (%45->%76, Beddows 2024)
                    ├── [İnsülin Blokajı & Açlık Alarmı]: AgRP Spontan Ateşlemesi (%82 Aktif)
                    └── [Tanisit GCK/Laktat Bozulması] + 4-HNE / RET
                          └── POMC'de K_ATP Açılması + pRb-P -> Epigenetik Kilit ("HAYALET POMC", Léon 2024)
                                └── SONUÇ: +100 kcal/gün/kg Kompansatuar İştah (Rebound Hiperfaji) & Setpoint Savunması!
    </div>

    <h2>8. Birincil Literatür Kaynakçası</h2>
    <ol style="font-size:8.5pt; color:#334155; line-height:1.45;">
        <li><strong>Thaler JP, et al. (2012).</strong> Obesity is associated with hypothalamic injury in rodents and humans. <em>Journal of Clinical Investigation</em>, 122(1):153-162.</li>
        <li><strong>Valdearcos M, et al. (2017).</strong> Microglial Inflammatory Signaling Orchestrates the Hypothalamic Response to Dietary Excess. <em>Cell Metabolism</em>, 26(1):185-197.</li>
        <li><strong>Douglass JD, et al. (2017).</strong> Astrocyte IKKβ/NF-κB signaling is required for diet-induced obesity and hypothalamic inflammation. <em>Molecular Metabolism</em>, 6(5):440-454.</li>
        <li><strong>Böttcher M, et al. (2020).</strong> NF-κB signaling in tanycytes mediates inflammation-induced anorexia. <em>Molecular Metabolism</em>, 39:101022.</li>
        <li><strong>Yoo S, et al. (2020).</strong> Single-cell RNA sequencing reveals tanycyte diversity and trajectory in the postnatal mouse hypothalamus. <em>Cell Reports</em>, 30(7):2381-2396.</li>
        <li><strong>Polidori D, Sanghvi A, Seeley RJ, Hall KD. (2016).</strong> How Strongly Does Appetite Counter Weight Loss? Quantification of the Feedback Control of Human Energy Intake. <em>Obesity</em>, 24(11):2289-2295; &amp; <strong>Ferrannini G, Hall KD, et al. (2015).</strong> <em>Diabetes Care</em>, 38(9):1730-1737.</li>
        <li><strong>Léon S, et al. (2024).</strong> Single cell tracing of Pomc neurons reveals recruitment of 'Ghost' subtypes with atypical identity in a mouse model of obesity. <em>Nature Communications</em>, 15:3443.</li>
        <li><strong>Zemer A, et al. (2025).</strong> Weight loss aggravates obesity-induced hypothalamic inflammation in mid-aged mice. <em>GeroScience</em>, doi:10.1007/s11357-025-01933-x.</li>
        <li><strong>Alonge KM, et al. (2020).</strong> Hypothalamic perineuronal net assembly is required for sustained diabetes remission induced by fibroblast growth factor 1. <em>Nature Metabolism</em>, 2(10):1025-1036.</li>
        <li><strong>Beddows CA, et al. (2024).</strong> Pathogenic hypothalamic extracellular matrix promotes metabolic disease. <em>Nature</em>, 633(8031):914-922.</li>
    </ol>

</body>
</html>
"""
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML olusturuldu: {html_path}")
    
    # Run Edge Headless to compile HTML to PDF
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    cmd = [
        edge_exe,
        "--headless",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if res.returncode == 0 and os.path.exists(pdf_path):
        size_kb = os.path.getsize(pdf_path) / 1024
        print(f"PDF basariyla derlendi: {pdf_path} ({size_kb:.1f} KB)")
    else:
        print(f"PDF derleme hatasi! Kod: {res.returncode}\n{res.stderr}")

if __name__ == '__main__':
    generate_report()
