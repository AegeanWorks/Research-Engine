"""
Sade, Estetik ve Anatomik Hipotalamik Devre Şeması (SVG -> PDF/PNG)
Tasarım: Nature / Cell Reviews tarzı açık renk, sade, modüler ve anlaşılır infografik.
"""

import os
import subprocess
from pathlib import Path

def generate_clean_diagram():
    out_dir = str(Path(__file__).resolve().parents[1] / "cikti")
    os.makedirs(out_dir, exist_ok=True)
    
    svg_path = os.path.join(out_dir, "hipotalamik_devre_sade.svg")
    html_path = os.path.join(out_dir, "hipotalamik_devre_sade.html")
    pdf_path = os.path.join(out_dir, "hipotalamik_devre_semasi.pdf")
    png_path = os.path.join(out_dir, "hipotalamik_devre_semasi.png")
    
    # 1400 x 950 SVG Canvas
    svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 950" width="1400" height="950" style="background:#ffffff; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <!-- Gradients -->
    <linearGradient id="ventricleGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E0F2FE"/>
      <stop offset="100%" stop-color="#BAE6FD"/>
    </linearGradient>
    <linearGradient id="tanycyteGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0D9488"/>
      <stop offset="100%" stop-color="#14B8A6"/>
    </linearGradient>
    <linearGradient id="pomcGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#10B981"/>
      <stop offset="100%" stop-color="#059669"/>
    </linearGradient>
    <linearGradient id="agrpGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#EF4444"/>
      <stop offset="100%" stop-color="#DC2626"/>
    </linearGradient>
    <linearGradient id="capillaryGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FDA4AF"/>
      <stop offset="50%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#FDA4AF"/>
    </linearGradient>
    
    <!-- Markers for arrows -->
    <marker id="arrowRed" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#DC2626"/>
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284C7"/>
    </marker>
    <marker id="arrowPurple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#7C3AED"/>
    </marker>

    <!-- Drop Shadows -->
    <filter id="cardShadow" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
  </defs>

  <!-- ================= HEADER ================= -->
  <rect x="0" y="0" width="1400" height="85" fill="#0F172A"/>
  <text x="700" y="38" text-anchor="middle" fill="#38BDF8" font-size="22" font-weight="800" letter-spacing="0.5">
    HİPOTALAMİK DEVRE &amp; SETPOİNT SAVUNMASI MEKANİZMA ŞEMASI
  </text>
  <text x="700" y="65" text-anchor="middle" fill="#94A3B8" font-size="13" font-weight="500">
    Glukoz Algılama (Tanisitler) • Glial Polarite (IKKβ/NF-κB) • Kilo Kaybı Kısır Döngüsü • pRb Kapısı &amp; Hayalet POMC
  </text>

  <!-- ================= ANATOMİK ZEMİN: 3. VENTRİKÜL (BOS) ================= -->
  <g transform="translate(50, 110)">
    <!-- 3V Ventricle Lumen -->
    <rect x="0" y="0" width="1300" height="90" rx="16" fill="url(#ventricleGrad)" stroke="#38BDF8" stroke-width="2"/>
    <text x="30" y="38" fill="#0369A1" font-size="16" font-weight="800">ÜÇÜNCÜ VENTRİKÜL (3V) — BEYİN OMURİLİK SIVISI (BOS)</text>
    <text x="30" y="62" fill="#0284C7" font-size="12" font-weight="600">Sirküle Eden Glukoz • Serbest Yağ Asitleri (NEFA) • BOS Sinyalleri</text>

    <!-- Glucose Molecules Visual -->
    <g transform="translate(550, 25)">
      <circle cx="20" cy="20" r="14" fill="#F59E0B" opacity="0.9"/>
      <text x="20" y="24" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">GLU</text>
      
      <circle cx="70" cy="35" r="14" fill="#F59E0B" opacity="0.9"/>
      <text x="70" y="39" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">GLU</text>

      <circle cx="120" cy="15" r="14" fill="#F59E0B" opacity="0.9"/>
      <text x="120" y="19" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">GLU</text>
      
      <text x="70" y="62" text-anchor="middle" fill="#B45309" font-size="10" font-weight="bold">Glukoz Girişi</text>
    </g>

    <!-- Ependymal Cells (Left) -->
    <g transform="translate(850, 15)">
      <rect x="0" y="0" width="420" height="60" rx="8" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5"/>
      <text x="15" y="24" fill="#334155" font-size="12" font-weight="700">Ependim Hücreleri (Silyalı, Foxj1+)</text>
      <text x="15" y="44" fill="#64748B" font-size="11">BOS akışını sağlar • Metabolik algılama yapmaz</text>
    </g>
  </g>

  <!-- ================= 3 ANA SÜTUN (KARTLAR & ANATOMİ) ================= -->

  <!-- ================= SOL SÜTUN: TANİSİT BİYOLOJİSİ & GLUKOZ ALGILAMA ================= -->
  <g transform="translate(50, 220)">
    <rect x="0" y="0" width="410" height="470" rx="16" fill="#F8FAFC" stroke="#0D9488" stroke-width="2" filter="url(#cardShadow)"/>
    
    <!-- Title Badge -->
    <rect x="20" y="18" width="370" height="34" rx="8" fill="#CCFBF1"/>
    <text x="35" y="41" fill="#0F766E" font-size="13" font-weight="800">1. TANİSİT BİYOLOJİSİ &amp; GLUKOZ ALGILAMA</text>

    <!-- Cell Type Distinction -->
    <g transform="translate(20, 68)">
      <rect x="0" y="0" width="370" height="92" rx="8" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="15" y="22" fill="#0F172A" font-size="12" font-weight="700">Hücresel Kimlik &amp; Genetik Belirteçler:</text>
      <text x="15" y="42" fill="#0F766E" font-size="11" font-weight="600">• β-Tanisitler (3V Tabanı / Median Eminens):</text>
      <text x="25" y="60" fill="#334155" font-size="11">Vimentin+, RAX+, DARPP-32+ | <tspan fill="#DC2626" font-weight="bold">GFAP-NEGATİF!</tspan></text>
      <text x="15" y="78" fill="#64748B" font-size="10.5">Sürücü: <tspan fill="#0D9488" font-weight="bold">Rax-CreERT2</tspan> (Tüm tanisitleri seçici hedefler)</text>
    </g>

    <!-- Sensing Steps Diagram -->
    <g transform="translate(20, 175)">
      <rect x="0" y="0" width="370" height="175" rx="8" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="15" y="24" fill="#0F172A" font-size="12" font-weight="700">Glucosensing &amp; Laktat Mekiği Basamakları:</text>
      
      <!-- Step 1 -->
      <circle cx="25" cy="48" r="10" fill="#0D9488"/>
      <text x="25" y="52" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">1</text>
      <text x="45" y="52" fill="#1E293B" font-size="11">Glukoz Alımı: <tspan font-weight="bold">GLUT2</tspan> Taşıyıcısı</text>

      <!-- Step 2 -->
      <circle cx="25" cy="78" r="10" fill="#0D9488"/>
      <text x="25" y="82" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">2</text>
      <text x="45" y="82" fill="#1E293B" font-size="11">Fosforilasyon: <tspan font-weight="bold">GCK (Glukokinaz / HK4)</tspan></text>

      <!-- Step 3 -->
      <circle cx="25" cy="108" r="10" fill="#0D9488"/>
      <text x="25" y="112" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">3</text>
      <text x="45" y="112" fill="#1E293B" font-size="11">ATP Artışı → <tspan font-weight="bold">K_ATP Kapanır</tspan> → Depolarizasyon</text>

      <!-- Step 4 -->
      <circle cx="25" cy="138" r="10" fill="#0D9488"/>
      <text x="25" y="142" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">4</text>
      <text x="45" y="142" fill="#1E293B" font-size="11"><tspan font-weight="bold">Cx43 Hemikanalları</tspan> → ATP &amp; Ca2+ Dalgası</text>

      <!-- Step 5 -->
      <circle cx="25" cy="165" r="10" fill="#059669"/>
      <text x="25" y="169" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold">5</text>
      <text x="45" y="169" fill="#059669" font-size="11" font-weight="bold">Laktat Mekiği: MCT1/4 → POMC'ye Yakıt!</text>
    </g>

    <!-- Tanycyte NF-kB Box -->
    <g transform="translate(20, 365)">
      <rect x="0" y="0" width="370" height="85" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
      <text x="15" y="24" fill="#065F46" font-size="12" font-weight="800">Tanisit İnflamatuar Yanıtı (Böttcher 2020):</text>
      <text x="15" y="44" fill="#047857" font-size="11">• NEMO / IKKβ / NF-κB → COX-2 (Ptgs2) İndüklenir</text>
      <text x="15" y="62" fill="#047857" font-size="11">• Prostaglandin E2 (PGE2) Salınır → <tspan font-weight="bold">TOKLUK (Anoreksi)</tspan></text>
      <text x="15" y="78" fill="#065F46" font-size="10.5" font-weight="bold">✓ Tanisit NF-κB nakavtı gıda alımını ARTIRIR!</text>
    </g>
  </g>

  <!-- ================= ORTA SÜTUN: KİLO KAYBI & GLİAL POLARİTE DÖNGÜSÜ ================= -->
  <g transform="translate(495, 220)">
    <rect x="0" y="0" width="410" height="470" rx="16" fill="#F8FAFC" stroke="#DC2626" stroke-width="2" filter="url(#cardShadow)"/>

    <!-- Title Badge -->
    <rect x="20" y="18" width="370" height="34" rx="8" fill="#FEE2E2"/>
    <text x="35" y="41" fill="#B91C1C" font-size="13" font-weight="800">2. KİLO KAYBI &amp; GLİAL POLARİTE DÖNGÜSÜ</text>

    <!-- Step 1: Weight Loss Lipolysis -->
    <g transform="translate(20, 68)">
      <rect x="0" y="0" width="370" height="72" rx="8" fill="#FFFFFF" stroke="#FECDD3"/>
      <text x="15" y="22" fill="#991B1B" font-size="12" font-weight="800">Adım A: Hızlı Kilo Kaybı / Enerji Açığı</text>
      <text x="15" y="42" fill="#334155" font-size="11">• Adiposit ATGL / HSL ile <tspan font-weight="bold">Masif Lipoliz</tspan> başlar</text>
      <text x="15" y="60" fill="#334155" font-size="11">• Dolaşıma <tspan fill="#DC2626" font-weight="bold">NEFA, 4-HNE ve Makrofaj (CLS)</tspan> akar</text>
    </g>

    <!-- Step 2: Microglial & Astrocyte Flare -->
    <g transform="translate(20, 152)">
      <rect x="0" y="0" width="370" height="115" rx="8" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="15" y="22" fill="#0F172A" font-size="12" font-weight="700">Adım B: Hipotalamik Glia Alevlenmesi</text>
      <text x="15" y="42" fill="#B91C1C" font-size="11" font-weight="600">• Mikroglial TLR4 uyarılır → TNF-α &amp; IL-1β salınır</text>
      <text x="15" y="62" fill="#B91C1C" font-size="11" font-weight="600">• Parankimal Astrosit (GFAP+, Douglass 2017):</text>
      <text x="25" y="80" fill="#334155" font-size="11">IKKβ/NF-κB açılır → IL-1β / IL-6 salgılar</text>
      <text x="25" y="100" fill="#DC2626" font-size="11" font-weight="bold">→ OREKSİJENİK ETKİ (Hiperfaji &amp; Obezite Motoru)</text>
    </g>

    <!-- Reductive vs Oxidative Stress Summary -->
    <g transform="translate(20, 280)">
      <rect x="0" y="0" width="370" height="170" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
      <text x="15" y="24" fill="#B45309" font-size="12" font-weight="800">Redoks Stres Kavşağı:</text>
      
      <text x="15" y="46" fill="#92400E" font-size="11" font-weight="bold">• Redüktif Stres (Elektron Aşırılığı):</text>
      <text x="25" y="64" fill="#78350F" font-size="10.5">Yüksek NADH/NAD+ → Kompleks I Doygunluğu →</text>
      <text x="25" y="82" fill="#B45309" font-size="10.5" font-weight="bold">Ters Elektron Taşınımı (RET) ile Kaçak Süperoksit!</text>

      <text x="15" y="108" fill="#92400E" font-size="11" font-weight="bold">• Oksidatif Stres &amp; 4-HNE:</text>
      <text x="25" y="126" fill="#78350F" font-size="10.5">Aşırı NEFA β-oksidasyonu → Lipit Peroksidasyonu</text>
      <text x="25" y="144" fill="#B45309" font-size="10.5">4-HNE, POMC nöronunda UCP2'yi uncouple eder</text>
      <text x="25" y="160" fill="#DC2626" font-size="10.5" font-weight="bold">→ Membran potansiyeli çöker, tokluk kilitlenir</text>
    </g>
  </g>

  <!-- ================= SAĞ SÜTUN: ARKUAT EFEKTÖR & pRb KAPISI ================= -->
  <g transform="translate(940, 220)">
    <rect x="0" y="0" width="410" height="470" rx="16" fill="#F8FAFC" stroke="#7C3AED" stroke-width="2" filter="url(#cardShadow)"/>

    <!-- Title Badge -->
    <rect x="20" y="18" width="370" height="34" rx="8" fill="#EDE9FE"/>
    <text x="35" y="41" fill="#6D28D9" font-size="13" font-weight="800">3. ARKUAT DEVRE &amp; pRb SETPOİNT KAPISI</text>

    <!-- AgRP Neuron Action -->
    <g transform="translate(20, 68)">
      <rect x="0" y="0" width="370" height="105" rx="8" fill="#FFFFFF" stroke="#FECDD3"/>
      <text x="15" y="24" fill="#DC2626" font-size="12" font-weight="800">AgRP Nöronu (Açlık Motoru):</text>
      <text x="15" y="44" fill="#334155" font-size="11">• PNN Nörofibrozisi (Beddows 2024, %45→%76): Kalınlaşır!</text>
      <text x="15" y="62" fill="#334155" font-size="11">• CS-GAG matrisi insülini hapseder → İnsülin freni kalkar</text>
      <text x="15" y="80" fill="#334155" font-size="11">• POMC tokluk freni susturulur (disinhibisyon)</text>
      <text x="15" y="98" fill="#DC2626" font-size="11" font-weight="bold">→ Tonik Spontan Ateşleme (%82) = Rebound Hiperfaji!</text>
    </g>

    <!-- POMC & pRb Gate -->
    <g transform="translate(20, 185)">
      <rect x="0" y="0" width="370" height="165" rx="8" fill="#FFFFFF" stroke="#DDD6FE"/>
      <text x="15" y="24" fill="#7C3AED" font-size="12" font-weight="800">POMC Nöronu &amp; pRb Kapısı:</text>
      
      <text x="15" y="46" fill="#4C1D95" font-size="11" font-weight="bold">• Hayalet POMC (Ghost POMC, Léon 2024 Nat Commun):</text>
      <text x="25" y="64" fill="#334155" font-size="10.5">HÜCRE ÖLMEZ! Soy korunur, kilo kaybıyla geri döner</text>

      <text x="15" y="86" fill="#4C1D95" font-size="11" font-weight="bold">• pRb / E2F1 Kapısı (Lu 2013 / Model Sentezi):</text>
      <text x="25" y="104" fill="#334155" font-size="10.5">Lipotoksisite &amp; metabolik stres ile pRb-P → E2F1 serbest kalır</text>

      <text x="15" y="126" fill="#DC2626" font-size="11" font-weight="bold">• Transkripsiyonel Susturma Fenotipi:</text>
      <text x="25" y="144" fill="#6B21A8" font-size="10.5 font-weight=bold">Pomc geni epigenetik susturulur (Ghost POMC)</text>
      <text x="25" y="158" fill="#059669" font-size="10">✓ Metabolik denge sağlanınca tokluk transkripsiyonu geri döner!</text>
    </g>

    <!-- Net Result: Setpoint Defense -->
    <g transform="translate(20, 362)">
      <rect x="0" y="0" width="370" height="88" rx="8" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5"/>
      <text x="15" y="24" fill="#991B1B" font-size="12" font-weight="800">NET SONUÇ: SETPOİNT SAVUNMASI</text>
      <text x="15" y="44" fill="#B91C1C" font-size="11">• Kaybedilen her 1 kg için <tspan font-weight="bold">+100 kcal/gün</tspan> açlık (Hall 2016)</text>
      <text x="15" y="62" fill="#B91C1C" font-size="11">• POMC felci + AgRP nörofibrotik hiperaktivasyonu</text>
      <text x="15" y="78" fill="#991B1B" font-size="10.5" font-weight="bold">→ Organizma eski kiloya dönene kadar beslenmeye zorlar!</text>
    </g>
  </g>

  <!-- ================= BAĞLANTI OKLARI (TEMİZ & BELİRGİN AKIŞ) ================= -->
  <!-- Sütun 1 -> Sütun 3: Laktat Mekiği Oku (Yeşil) -->
  <path d="M 460 380 C 475 380, 480 395, 490 395" fill="none" stroke="#059669" stroke-width="3" stroke-dasharray="6,4" marker-end="url(#arrowGreen)"/>
  
  <!-- Sütun 2 -> Sütun 3: Enflamatuar Taşkın Oku (Kırmızı) -->
  <path d="M 905 320 L 935 320" fill="none" stroke="#DC2626" stroke-width="3.5" marker-end="url(#arrowRed)"/>

  <!-- ================= ALT BİLGİ BANDI & KAYNAKÇA ================= -->
  <rect x="50" y="715" width="1300" height="185" rx="12" fill="#0F172A"/>
  
  <text x="75" y="745" fill="#38BDF8" font-size="13" font-weight="800">MEKANİSTİK ÇIKARIM VE KLİNİK PARADOKS ÖZETİ:</text>
  <text x="75" y="770" fill="#E2E8F0" font-size="11.5" line-height="1.5">
    1. <tspan fill="#38BDF8" font-weight="bold">Nedensellik Yönü:</tspan> HFD başında nöroinflamasyon kiloyu başlatır; ancak kilo verme evresinde başlayan masif lipoliz, nöroinflamatuar fırtınayı alevlendirerek setpoint'i savunan ve rebound açlığı (+100 kcal/gün/kg, Hall 2016) yöneten primer motordur.
  </text>
  <text x="75" y="795" fill="#E2E8F0" font-size="11.5">
    2. <tspan fill="#38BDF8" font-weight="bold">Glial Polarite:</tspan> Astrositik NF-κB oreksijenik (Douglass 2017 Mol Metab) iken, tanisitik NF-κB (Böttcher 2020 Mol Metab) PGE2 salgılayarak anoreksijenik (tokluk yapıcı) çalışır.
  </text>
  <text x="75" y="820" fill="#E2E8F0" font-size="11.5">
    3. <tspan fill="#38BDF8" font-weight="bold">pRb Kapısı &amp; Hayalet POMC:</tspan> Nöronal apoptoz yapay nakavt modellerinin sonucudur; fizyolojik obezitede POMC nöronları ölmez (Léon 2024 Nat Commun), pRb/epigenetik mekanizmayla susturulur ve geri dönebilir.
  </text>

  <line x1="75" y1="840" x2="1325" y2="840" stroke="#334155" stroke-width="1"/>
  <text x="75" y="865" fill="#64748B" font-size="10">
    Referanslar: Thaler 2012 (JCI) • Valdearcos 2017 (Cell Metab) • Douglass 2017 (Mol Metab) • Böttcher 2020 (Mol Metab) • Yoo 2020 (Cell Rep) • Polidori &amp; Hall 2016 (Obesity) • Léon 2024 (Nat Commun) • Zemer 2025 (GeroScience) • Beddows 2024 (Nature)
  </text>
</svg>"""

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Sade SVG kaydedildi: {svg_path}")

    # Create HTML wrapper for rendering with Edge
    html_content = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <style>
    @page {{
      size: A3 landscape;
      margin: 0;
    }}
    body {{
      margin: 0;
      padding: 0;
      background: #ffffff;
      display: flex;
      justify-content: center;
      align-items: center;
      width: 100vw;
      height: 100vh;
    }}
    svg {{
      width: 100%;
      height: 100%;
      max-width: 100vw;
      max-height: 100vh;
    }}
  </style>
</head>
<body>
  {svg_content}
</body>
</html>"""

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML kaydedildi: {html_path}")

    # Compile to PDF using Edge Headless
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
        print(f"Yeni Sade PDF basariyla olusturuldu: {pdf_path} ({size_kb:.1f} KB)")
    else:
        print(f"Edge PDF derleme hatasi: {res.stderr}")

if __name__ == '__main__':
    generate_clean_diagram()
