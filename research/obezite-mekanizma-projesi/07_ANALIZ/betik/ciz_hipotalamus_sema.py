"""
Hipotalamik Glukoz Algılama, Tanisitler, Nöroinflamasyon Polaritesi,
Redoks Stres ve pRb Setpoint Savunması Mekanizma Şeması
Çıktı: PDF ve PNG (300 DPI, Vektörel)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path
import numpy as np
import os

def create_diagram():
    # A3 Landscape dimensions in inches: 16.5 x 11.7
    fig, ax = plt.subplots(figsize=(18, 12), dpi=300)
    fig.patch.set_facecolor('#0F172A') # Dark modern slate background
    ax.set_facecolor('#0F172A')
    
    # Remove axes
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    
    # ----------------------------------------------------
    # Header & Title
    # ----------------------------------------------------
    ax.text(50, 96.5, "HİPOTALAMİK NÖROİNFLAMASYON, TANİSİT BİYOLOJİSİ VE SETPOİNT SAVUNMASI", 
            ha='center', va='center', fontsize=18, fontweight='bold', color='#38BDF8', family='sans-serif')
    ax.text(50, 94.2, "Redoks Stres, Glukoz Algılama, Glial Polarite (IKKβ/NF-κB), Laktat Mekiği ve pRb Kapısı Mekanistik Modeli", 
            ha='center', va='center', fontsize=11, color='#94A3B8', family='sans-serif')

    # Helper function for stylish cards/boxes
    def draw_box(x, y, w, h, bg_color, border_color, title="", subtitle="", radius=1.0):
        rect = patches.FancyBboxPatch((x, y), w, h,
                                      boxstyle=f"round,pad=0.5,rounding_size={radius}",
                                      facecolor=bg_color, edgecolor=border_color, linewidth=1.5)
        ax.add_patch(rect)
        if title:
            ax.text(x + 1.2, y + h - 2.2, title, fontsize=11, fontweight='bold', color=border_color, ha='left', va='top')
        if subtitle:
            ax.text(x + 1.2, y + h - 4.2, subtitle, fontsize=8.5, color='#CBD5E1', ha='left', va='top')

    # Helper function for arrows
    def draw_arrow(x1, y1, x2, y2, color='#38BDF8', width=1.5, style='->', connectionstyle="arc3,rad=0"):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle=style, color=color, lw=width, connectionstyle=connectionstyle))

    # ====================================================
    # BÖLÜM 1: ÜÇÜNCÜ VENTRİKÜL (3V) & VENTRİKÜLER NİŞ (Üst Sol)
    # ====================================================
    draw_box(3, 58, 45, 33, '#1E293B', '#38BDF8', 
             title="1. ÜÇÜNCÜ VENTRİKÜL (3V), BOS & TANİSİT NİŞİ", 
             subtitle="BOS-Hipotalamus Bariyeri & Glukoz Algılama (Glucosensing) Düzeneği")

    # 3V Lumen representation
    lumen = patches.FancyBboxPatch((5, 82), 41, 4.5, boxstyle="round,pad=0.2", facecolor='#0284C7', edgecolor='#7DD3FC', alpha=0.35)
    ax.add_patch(lumen)
    ax.text(25.5, 84.2, "3. Ventrikül Lümeni (BOS - Yüksek Glukoz / Sinyal Havuzu)", 
            color='#E0F2FE', fontsize=9.5, fontweight='bold', ha='center', va='center')

    # Ependim vs Tanycytes vs Markers Box
    draw_box(5, 60, 19, 20.5, '#0F172A', '#0EA5E9', 
             title="Hücresel Soylar & Belirteçler", subtitle="Moleküler Ayrım & Cre Sürücüleri")
    
    cell_info = (
        "• Ependimositler:\n"
        "  Silyalı, BOS sirkülasyonu, Foxj1+\n\n"
        "• α-Tanisitler (α1, α2):\n"
        "  Lateral 3V duvarı, VMH/DMH bağlantısı\n"
        "  Vimentin+, Nestin+, GFAP (dorsal ±)\n\n"
        "• β-Tanisitler (β1, β2):\n"
        "  3V tabanı & Median Eminens\n"
        "  Vimentin+, DARPP-32+, RAX+\n"
        "  [DİKKAT: Kesinlikle GFAP-Negatif!]\n\n"
        "• Genetik Hedefleme:\n"
        "  Rax-CreERT2 -> Tüm tanisitler\n"
        "  Gfap-CreERT2 -> Parankimal astrositler"
    )
    ax.text(6, 75.5, cell_info, color='#93C5FD', fontsize=8, va='top', family='monospace')

    # Glucosensing and Lactate Shuttle Sub-box
    draw_box(25, 60, 21, 20.5, '#0F172A', '#10B981', 
             title="Tanisitik Glucosensing & TNLS", subtitle="Glukokinaz & Laktat Mekiği")
    
    sensing_info = (
        "1. Glukoz Alımı: GLUT2 (yüksek kapasite)\n"
        "2. Fosforilasyon: GCK (HK4 - Glukokinaz)\n"
        "   Düşük afinite -> Glukoz sensörü!\n"
        "3. ATP Artışı -> K_ATP Kanalları KAPANIR\n"
        "4. Depolarizasyon -> L-tipi Ca2+ Açılır\n"
        "5. Cx43 Hemikanalları:\n"
        "   Hücre dışı ATP salınımı & Ca2+ dalgası\n"
        "6. Laktat Üretimi (TNLS):\n"
        "   LDH-A ile Piruvat -> L-Laktat\n"
        "   MCT1/4 ile dışa aktarım\n"
        "   => POMC Nöronlarına (MCT2) Yakıt!"
    )
    ax.text(26, 75.5, sensing_info, color='#A7F3D0', fontsize=8, va='top', family='monospace')

    # ====================================================
    # BÖLÜM 2: METABOLİK & REDOKS STRES (Üst Sağ)
    # ====================================================
    draw_box(52, 58, 45, 33, '#1E293B', '#F59E0B', 
             title="2. METABOLİK & REDOKS STRES EKSENİ", 
             subtitle="Substrat Bölüşümü Bozulması, Redüktif vs. Oksidatif Stres")

    # Reductive Stress Box
    draw_box(54, 69, 41, 10.5, '#0F172A', '#EF4444', 
             title="Redüktif Stres (Elektron Fazlalığı / NADH Aşırı Yükü)", subtitle="")
    red_info = (
        "• Aşırı Glukoz / Glikolitik Akış -> Sitozolik & Mitokondriyal NADH/NAD+ ve NADPH Patlaması\n"
        "• Mitokondriyal Elektron Taşıma Zincirinde Kompleks I ve III Doygunluğu\n"
        "• Ters Elektron Taşınımı (RET - Reverse Electron Transport) -> Kompleks I'de Kaçak Süperoksit\n"
        "• Sonuç: İndirgeyici eşdeğer aşırılığı paradoksal olarak sekonder şiddetli ROS fırtınası üretir!"
    )
    ax.text(55, 76.5, red_info, color='#FCA5A5', fontsize=8, va='top')

    # Oxidative Stress Box
    draw_box(54, 60, 41, 8.2, '#0F172A', '#F97316', 
             title="Oksidatif Stres & Lipotoksisite (NEFA / 4-HNE)", subtitle="")
    ox_info = (
        "• Aşırı Serbest Yağ Asidi (Palmitat, Linoleat) -> Peroksizom & Mitokondri β-Oksidasyon Aşırı Yükü\n"
        "• Lipit Peroksidasyonu Yan Ürünleri: 4-HNE (4-Hidroksinonenal) ve MDA Birikimi\n"
        "• POMC Nöronlarında UCP2 Uncoupling -> Proton sızıntısı, ATP çöküşü, tokluk kilitlenmesi"
    )
    ax.text(55, 65.5, ox_info, color='#FDBA74', fontsize=8, va='top')

    # ====================================================
    # BÖLÜM 3: GLİAL İNFLAMATUAR POLARİTE (Orta Alan)
    # ====================================================
    draw_box(3, 31, 45, 24, '#1E293B', '#EC4899', 
             title="3. GLİAL İNFLAMATUAR SİNYAL POLARİTESİ (IKKβ / NF-κB)", 
             subtitle="Hücre Tipine Göre Taban Tabana Zıt (Diametrik) Yanıt")

    # Astrocyte polarity
    draw_box(5, 33, 19.5, 17, '#0F172A', '#F43F5E', 
             title="Parankimal Astrosit (GFAP+)", subtitle="Gfap-CreERT2 Hedefli")
    astro_text = (
        "• HFD / Kronik Lipotoksisite\n"
        "• IKKβ / NF-κB Aktivasyonu\n"
        "• Sitokin Salınımı: IL-1β, TNF-α, IL-6\n"
        "• ETKİ: OREKSİJENİK (Hiperfaji)\n"
        "  AgRP aktivasyonu & Obezite ilerler\n"
        "• Nakavt (KO): Obeziteyi ÖNLER!"
    )
    ax.text(6, 44.5, astro_text, color='#FDA4AF', fontsize=8.2, va='top')

    # Tanycyte polarity
    draw_box(26.5, 33, 19.5, 17, '#0F172A', '#10B981', 
             title="Median Eminens Tanisit (RAX+)", subtitle="Rax-CreERT2 Hedefli")
    tany_text = (
        "• Sistemik İnflamasyon / IL-1β Sinyali\n"
        "• NEMO / IKKβ / NF-κB Aktivasyonu\n"
        "• COX-2 (Ptgs2) İndüksiyonu\n"
        "• Prostaglandin E2 (PGE2) Salınımı\n"
        "• ETKİ: ANOREKSİJENİK (Tokluk)\n"
        "  Hastalık anoreksisi, gıda alımı durur\n"
        "• Nakavt (KO): Gıda alımını ARTIRIR!"
    )
    ax.text(27.5, 44.5, tany_text, color='#6EE7B7', fontsize=8.2, va='top')

    # ====================================================
    # BÖLÜM 4: ÇİFT YÖNLÜ DÖNGÜ & ADİPOZ-BEYİN EKSENİ (Orta Sağ)
    # ====================================================
    draw_box(52, 31, 45, 24, '#1E293B', '#8B5CF6', 
             title="4. KİLO KAYBI & ÇİFT YÖNLÜ NÖROİNFLAMATUAR GERİBİLDİRİM", 
             subtitle="Hızlı Kilo Kaybı Nasıl Kompansatuar Açlık ve Setpoint Savunması Yaratır?")

    loop_text = (
        "Adım 1: Enerji Açığı / Kilo Kaybı Başlangıcı\n"
        "        └── Adipoz Dokuda ATGL / HSL ile Masif Lipoliz Tetiklenir\n\n"
        "Adım 2: Dolaşımda NEFA, 4-HNE ve Makrofaj Taşkını\n"
        "        └── Crown-Like Structures (CLS) Alevlenir (Zemer 2025: r=0.691)\n\n"
        "Adım 3: Hipotalamik Median Eminens & Arkuat Mikrogliası Uyarılır\n"
        "        └── Mikroglial TLR4 Reseptörleri NEFA/LPS benzeri uyarılır\n"
        "        └── TNF-α ve IL-1β Salgılanarak Parankime Boşalır\n\n"
        "Adım 4: Kompansatuar İştah Motoru (Hall 2015: +100 kcal/gün/kg)\n"
        "        └── AgRP Nöronları Depolarize Olur, POMC Nöronları Baskılanır\n"
        "        └── Birey Şiddetli Rebound Açlık ile Savunulan Setpoint'e İtelenir!"
    )
    ax.text(54, 48.5, loop_text, color='#DDD6FE', fontsize=8.5, va='top', family='monospace')

    # ====================================================
    # BÖLÜM 5: ARKUAT NÜKLEUS EFEKTÖRÜ & pRb GEÇİDİ (Alt Alan - Tam Genişlik)
    # ====================================================
    draw_box(3, 4, 94, 24, '#1E293B', '#06B6D4', 
             title="5. ARKUAT NÜKLEUS EFEKTÖR DEVRESİ & pRb / E2F1 HÜCRESEL KİMLİK GEÇİDİ", 
             subtitle="AgRP/POMC Nöronal Entegrasyonu, Tenascin-R/PNN Çözülmesi ve Hayalet POMC (Ghost POMC) Mekanizması")

    # AgRP Box
    draw_box(5, 6, 28, 17, '#0F172A', '#F59E0B', 
             title="AgRP / NPY Nöronları (Açlık Motoru)", subtitle="Oreksijenik Sürücü")
    agrp_det = (
        "• Mikroglial TNF-α / IL-1β ile Doğrudan Depolarizasyon\n"
        "• Perineuronal Ağ (PNN / Tenascin-R) Sindirimi\n"
        "  (Beddows 2024 / Alonge 2020 kılıf çözülmesi)\n"
        "• Artmış Glutamaterjik Sinaptik Filizlenme\n"
        "• Sonuç: Dinlenim potansiyeli yükselir, AgRP tonik\n"
        "  olarak ateşlenir -> Şiddetli Kompansatuar Yeme!"
    )
    ax.text(6, 17.5, agrp_det, color='#FDE68A', fontsize=8, va='top')

    # pRb Gate Box (Center)
    draw_box(35, 6, 31, 17, '#0F172A', '#A855F7', 
             title="pRb Kapısı (Retinoblastoma / E2F1)", subtitle="Post-Mitotik Kimliğin Bekçisi")
    prb_det = (
        "• pRb (Rb1 geni) = POMC diferansiyasyon kilidi\n"
        "• Fizyolojik Durum: Hipofosforile pRb, E2F1'i bağlar;\n"
        "  Pomc transkripsiyonu aktif, hücre döngüsü kapalı.\n"
        "• Metabolik/İnflamatuar Stres: CDK4/6 Aktivasyonu\n"
        "  -> pRb Hiperfosforilasyonu (pRb-P) -> E2F1 Salınımı\n"
        "• Yapay KO (Lu 2013) vs. Fizyolojik Obezite (Léon 2024):\n"
        "  Yapay Rb1-KO apoptoz yapar; FAKAT fizyolojide nöron\n"
        "  ÖLMEZ -> 'HAYALET POMC' fenotipine bürünür!"
    )
    ax.text(36, 17.5, prb_det, color='#E9D5FF', fontsize=7.8, va='top')

    # POMC Box
    draw_box(68, 6, 27, 17, '#0F172A', '#10B981', 
             title="POMC / CART Nöronları (Tokluk)", subtitle="Ghost POMC Fenotipi")
    pomc_det = (
        "• NEFA / 4-HNE -> K_ATP Açılması -> Hiperpolarizasyon\n"
        "• pRb/E2F1 Stresi + Epigenetik Susturulma:\n"
        "  Pomc mRNA ve α-MSH üretimi durur!\n"
        "• 'HAYALET POMC' (Ghost POMC):\n"
        "  Hücre yapısal olarak hayatta, ancak tokluk işlevi kör.\n"
        "• GERİ DÖNÜŞ: Kilo dengelenip lipotoksisite\n"
        "  yatışınca Pomc transkripsiyonu yeniden başlar!"
    )
    ax.text(69, 17.5, pomc_det, color='#A7F3D0', fontsize=8, va='top')

    # ====================================================
    # DİNAMİK BAĞLANTI OKLARI (FLOW ARROWS)
    # ====================================================
    # 1 -> 5: Laktat akışı (Tanisit -> POMC)
    draw_arrow(43, 62, 75, 23, color='#10B981', width=2, style='->', connectionstyle="arc3,rad=-0.15")
    ax.text(64, 43, "TNLS: Laktat (MCT1/4 -> MCT2)", color='#6EE7B7', fontsize=8.5, fontweight='bold', rotation=-35)

    # 4 -> 3: Kilo kaybı / NEFA -> Mikrogliya / Astrosit
    draw_arrow(60, 31, 23, 31, color='#EC4899', width=2, style='->', connectionstyle="arc3,rad=0.1")
    ax.text(41, 29, "NEFA / 4-HNE / Sitokin Dalgası", color='#F472B6', fontsize=8.5, fontweight='bold')

    # 3 (Astrosit) -> 5 (AgRP): IL-1b/TNFa depolarizasyon
    draw_arrow(15, 33, 18, 23, color='#EF4444', width=2.5, style='->')
    ax.text(12, 27, "IL-1β / TNF-α (+)", color='#F87171', fontsize=8.5, fontweight='bold')

    # 2 (4-HNE) -> 5 (pRb & POMC): K_ATP & CDK4/6
    draw_arrow(75, 60, 52, 23, color='#F59E0B', width=2, style='->', connectionstyle="arc3,rad=0.1")
    ax.text(66, 32, "4-HNE / CDK4/6 -> pRb-P", color='#FBBF24', fontsize=8.5, fontweight='bold')

    # Footer note
    ax.text(50, 1.5, "Referanslar: Thaler 2012 (JCI), Valdearcos 2017 (Cell Metab), Douglass 2017 (Cell Metab), Böttcher 2020 (Nat Metab), Yoo 2020, Hall 2015, Léon 2024, Zemer 2025",
            ha='center', va='center', fontsize=8, color='#64748B')

    # Save to PDF and PNG
    import pathlib
    out_dir = str(pathlib.Path(__file__).resolve().parents[1] / "cikti")
    os.makedirs(out_dir, exist_ok=True)
    
    pdf_path = os.path.join(out_dir, "hipotalamik_devre_semasi.pdf")
    png_path = os.path.join(out_dir, "hipotalamik_devre_semasi.png")
    
    plt.tight_layout()
    plt.savefig(pdf_path, format='pdf', bbox_inches='tight', dpi=300)
    plt.savefig(png_path, format='png', bbox_inches='tight', dpi=300)
    plt.close()
    
    print(f"Grafik basariyla kaydedildi:\nPDF: {pdf_path}\nPNG: {png_path}")

if __name__ == '__main__':
    create_diagram()
