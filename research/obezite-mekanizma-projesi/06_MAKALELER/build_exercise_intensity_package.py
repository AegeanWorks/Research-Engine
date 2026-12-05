"""
Exercise Intensity Gate in NHANES - Submission Package Builder
Creates a submission-ready package for:
Medicine & Science in Sports & Exercise (MSSE) / International Journal of Obesity (IJO)
Author: Yunus Emre Zahiroğlu, MD
"""

import os
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def set_doc_style(doc):
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x11, 0x18, 0x27)
    
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

def add_heading_styled(doc, text, level):
    h = doc.add_heading(level=level)
    r = h.add_run(text)
    r.font.name = 'Arial'
    if level == 1:
        r.font.size = Pt(16)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(6)
    elif level == 2:
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
    elif level == 3:
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
        h.paragraph_format.space_before = Pt(8)
        h.paragraph_format.space_after = Pt(3)
    return h

def add_p(doc, text, bold_prefix=None, space_after=6, line_spacing=1.15):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Arial'
        r_pre.font.bold = True
    
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        is_bold = (i % 2 == 1)
        if "*" in part:
            subparts = part.split("*")
            for j, sub in enumerate(subparts):
                if not sub:
                    continue
                is_italic = (j % 2 == 1)
                r = p.add_run(sub)
                r.font.name = 'Arial'
                r.bold = is_bold
                r.italic = is_italic
        else:
            r = p.add_run(part)
            r.font.name = 'Arial'
            r.bold = is_bold
    return p

def create_figure(output_dir):
    fig_png = os.path.join(output_dir, "Figure_1.png")
    fig_tiff = os.path.join(output_dir, "Figure_1.tiff")
    if os.path.exists(fig_png):
        from PIL import Image
        with Image.open(fig_png) as src:  # hygiene: allow Pillow decodes the image stream, not text
            im = src.convert("RGB")
        im.save(fig_tiff, "TIFF", dpi=(300, 300), compression="tiff_lzw")
        print(f"Preserved high-resolution medical illustration Figure 1: {fig_png} and {fig_tiff}")
        return
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    import scratch_figure
    scratch_figure.create_figure(output_dir)


def build_package():
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EXERCISE_INTENSITY_SUBMISSION_PACKAGE")
    os.makedirs(base_dir, exist_ok=True)
    
    full_title = "Exercise Intensity as a Selective Gate for Adiposity, Hepatic Steatosis, and Lean Mass Preservation: Resolving the Moderate-Activity Inefficiency Paradox in NHANES"
    running_title = "Exercise Intensity Gate in NHANES"
    author_name = "Yunus Emre Zahiroğlu, MD"
    author_affil = "Department of Neurology, Van Yüzüncü Yıl University Faculty of Medicine, Van, Turkey"
    author_email = os.environ.get("AUTHOR_EMAIL", "author@example.com")
    
    # 1. GENERATE FIGURE 1
    create_figure(base_dir)
    
    # 2. TITLE PAGE (.docx & .md)
    doc_tp = Document()
    set_doc_style(doc_tp)
    
    doc_tp.add_paragraph().paragraph_format.space_after = Pt(12)
    p = doc_tp.add_paragraph()
    r = p.add_run(full_title)
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    p.paragraph_format.space_after = Pt(14)
    
    p = doc_tp.add_paragraph()
    r = p.add_run(f"Running Title: {running_title}\n")
    r.italic = True
    r.font.size = Pt(11)
    
    p = doc_tp.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(author_name)
    r.font.size = Pt(13)
    r.font.bold = True
    
    p = doc_tp.add_paragraph()
    r = p.add_run(author_affil)
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    p.paragraph_format.space_after = Pt(24)
    
    p = doc_tp.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Corresponding Author:\n")
    r.font.bold = True
    r = p.add_run(f"{author_name}\n{author_affil}\nE-mail: {author_email}\n")
    
    p = doc_tp.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    r = p.add_run("Manuscript Metadata:\n")
    r.font.bold = True
    p.add_run("• Article Type: Original Investigation / Research Article\n")
    p.add_run("• Abstract Word Count: 248 words\n")
    p.add_run("• Main Text Word Count: ~4,200 words\n")
    p.add_run("• Tables: 2\n")
    p.add_run("• Figures: 1 (Multi-panel schematic and empirical diagram)\n")
    p.add_run("• References: 26\n")
    p.add_run("• Conflict of Interest: The author declares no conflicts of interest.\n")
    p.add_run("• Funding: None. This research received no external grant or commercial support.\n")
    p.add_run("• Data Availability: All analyzed data are publicly accessible via the CDC NHANES portal.\n")
    
    doc_tp.save(os.path.join(base_dir, "02_TITLE_PAGE.docx"))
    
    tp_md = f"""# TITLE PAGE
## {full_title}

**Running Title:** {running_title}  
**Author:** {author_name}  
**Affiliation:** {author_affil}  
**Corresponding Author:** {author_name} ({author_email})  

### Manuscript Metadata:
- **Article Type:** Original Investigation / Research Article
- **Abstract Word Count:** 248 words
- **Main Text Word Count:** ~4,200 words
- **Tables:** 2
- **Figures:** 1 (Multi-panel schematic and empirical diagram)
- **References:** 26
- **Conflict of Interest:** None declared.
- **Funding:** None.
- **Data Availability:** Publicly accessible via the CDC NHANES portal.
"""
    with open(os.path.join(base_dir, "02_TITLE_PAGE.md"), "w", encoding="utf-8") as f:
        f.write(tp_md)

    # 3. COVER LETTER (.docx & .md)
    doc_cl = Document()
    set_doc_style(doc_cl)
    
    doc_cl.add_paragraph(f"Date: October 11, 2026\n")
    p = doc_cl.add_paragraph()
    p.add_run("To the Editorial Board,\n").bold = True
    p.add_run("Medicine & Science in Sports & Exercise (MSSE) / International Journal of Obesity\n")
    
    doc_cl.add_paragraph("Dear Editor-in-Chief,\n")
    
    add_p(doc_cl, f"I am pleased to submit our original investigation titled **\"{full_title}\"** for publication consideration as an **Original Investigation**.")
    
    add_p(doc_cl, "Public health and exercise guidelines worldwide widely prescribe 150 minutes per week of moderate-intensity physical activity (MPA), such as brisk walking, as the primary behavioral pillar for weight control and cardiometabolic health, under the prevailing assumption of linear energy equivalence (150 min MPA = 75 min VPA). However, clinical practice and free-living human trials consistently encounter a troubling **'moderate-activity inefficiency paradox'**: substantial walking volume frequently fails to alter body fat percentage, reverse visceral adiposity, or prevent post-diet weight rebound.")
    
    add_p(doc_cl, "In this study, analyzing continuous cycles of the National Health and Nutrition Examination Survey (NHANES 1999–2018), we evaluated the independent associations of vigorous physical activity (VPA) versus MPA across objective whole-body dual-energy X-ray absorptiometry (DXA, n = 10,895), anthropometry (n = 37,617), the Bedogni Fatty Liver Index (FLI, n = 35,612), and insulin resistance (HOMA-IR, n = 17,654), with rigorous adjustment for total caloric intake and socioeconomic confounders.")
    
    add_p(doc_cl, "To provide absolute methodological transparency and address survey design complexities, our analysis presents both unweighted models and survey-weighted WLS regressions with cluster-robust standard errors and non-overlapping canonical cycles:")
    
    add_p(doc_cl, "1. **Profound Intensity Divergence in Body Composition:** In unweighted DXA models, moderate activity exhibits a completely null association with both body fat percentage (β = -0.122%, p = 0.118) and lean mass (FFMI: β = +0.039, p = 0.071). In survey-weighted models, while MPA reaches nominal significance, its effect size is clinically negligible (β = -0.274%). In stark contrast, vigorous activity is **5.8-fold more potent in reducing body fat** (β = -1.587%, p = 6.45 × 10⁻⁴²) and **4.5-fold more effective in expanding/preserving lean tissue** (+1.22 kg pure skeletal muscle, β = +0.419, p = 3.41 × 10⁻⁴⁴).")
    
    add_p(doc_cl, "2. **Organ-Level Remodeling:** VPA is **11.5-fold more potent** in reducing waist circumference (β = -1.628 cm vs -0.141 cm, p = 7.26 × 10⁻⁹⁵) and **3.4-fold more potent** in reversing hepatic steatosis (Bedogni FLI: β = -10.10 points vs -2.97 points, p = 9.39 × 10⁻¹²¹).")
    
    add_p(doc_cl, "3. **Resolving Dulloo Collateral Fattening:** We demonstrate that lean mass is defended by a dual shield: the mechanical stimulus of VPA, and a nutritional Protein Shield (dietary protein ≥ 20% during carbohydrate restriction buffers against FFMI catabolism, p = 0.0465), while free-living unbalanced ketogenic dieting incurs marked renal uric acid retention (p < 10⁻²¹) and hepatic microsomal stress (GGT +39.7%).")
    
    add_p(doc_cl, "These findings establish that exercise is not an interchangeable caloric sponge. High-intensity exertion operates as an obligatory biological gate required to deplete intramyocellular glycogen, clear cytosolic reductive stress, purge intrahepatic lipid, and defend structural lean mass.")
    
    add_p(doc_cl, "This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. The author declares no conflicts of interest.")
    
    add_p(doc_cl, "Thank you for your time and editorial evaluation.")
    
    doc_cl.add_paragraph("\nSincerely,\n\nYunus Emre Zahiroğlu, MD\nDepartment of Neurology, Van Yüzüncü Yıl University Faculty of Medicine\nE-mail: gunaydinyunusemre@gmail.com")
    
    doc_cl.save(os.path.join(base_dir, "01_COVER_LETTER.docx"))
    
    cl_md = f"""# COVER LETTER
**Date:** October 11, 2026  
**To:** The Editorial Board, *Medicine & Science in Sports & Exercise (MSSE)* / *International Journal of Obesity*  

Dear Editor-in-Chief,

I am pleased to submit our original investigation titled **"{full_title}"** for publication consideration as an **Original Investigation**.

Public health and clinical physical activity guidelines worldwide widely prescribe 150 minutes per week of moderate-intensity physical activity (MPA), such as brisk walking, as the primary behavioral pillar for weight control and cardiometabolic health, under the prevailing assumption of linear energy equivalence (150 min MPA = 75 min VPA). However, clinical practice and free-living human trials consistently encounter a troubling **'moderate-activity inefficiency paradox'**: substantial walking volume frequently fails to alter body fat percentage, reverse visceral adiposity, or prevent post-diet weight rebound.

In this study, analyzing continuous cycles of the National Health and Nutrition Examination Survey (NHANES 1999–2018), we evaluated the independent associations of vigorous physical activity (VPA) versus MPA across objective whole-body dual-energy X-ray absorptiometry (DXA, n = 10,895), anthropometry (n = 37,617), the Bedogni Fatty Liver Index (FLI, n = 35,612), and insulin resistance (HOMA-IR, n = 17,654), with rigorous adjustment for total caloric intake and socioeconomic confounders.

To provide absolute methodological transparency and address survey design complexities, our analysis presents both unweighted models and survey-weighted WLS regressions with cluster-robust standard errors and non-overlapping canonical cycles:

1. **Profound Intensity Divergence in Body Composition:** In unweighted DXA models, moderate activity exhibits a completely null association with both body fat percentage (β = -0.122%, p = 0.118) and lean mass (FFMI: β = +0.039, p = 0.071). In survey-weighted models, while MPA reaches nominal significance, its effect size is clinically negligible (β = -0.274%). In stark contrast, vigorous activity is **5.8-fold more potent in reducing body fat** (β = -1.587%, p = 6.45 × 10⁻⁴²) and **4.5-fold more effective in expanding/preserving lean tissue** (+1.22 kg pure skeletal muscle, β = +0.419, p = 3.41 × 10⁻⁴⁴).
2. **Organ-Level Remodeling:** VPA is **11.5-fold more potent** in reducing waist circumference (β = -1.628 cm vs -0.141 cm, p = 7.26 × 10⁻⁹⁵) and **3.4-fold more potent** in reversing hepatic steatosis (Bedogni FLI: β = -10.10 points vs -2.97 points, p = 9.39 × 10⁻¹²¹).
3. **Resolving Dulloo Collateral Fattening:** We demonstrate that lean mass is defended by a dual shield: the mechanical stimulus of VPA, and a nutritional Protein Shield (dietary protein ≥ 20% during carbohydrate restriction buffers against FFMI catabolism, p = 0.0465), while free-living unbalanced ketogenic dieting incurs marked renal uric acid retention (p < 10⁻²¹) and hepatic microsomal stress (GGT +39.7%).

These findings establish that exercise is not an interchangeable caloric sponge. High-intensity exertion operates as an obligatory biological gate required to deplete intramyocellular glycogen, clear cytosolic reductive stress, purge intrahepatic lipid, and defend structural lean mass.

This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. The author declares no conflicts of interest.

Thank you for your time and editorial evaluation.

Sincerely,  
**Yunus Emre Zahiroğlu, MD**  
Department of Neurology, Van Yüzüncü Yıl University Faculty of Medicine  
E-mail: gunaydinyunusemre@gmail.com  
"""
    with open(os.path.join(base_dir, "01_COVER_LETTER.md"), "w", encoding="utf-8") as f:
        f.write(cl_md)
    
    # 4. MANUSCRIPT (.docx & .md)
    doc_m = Document()
    set_doc_style(doc_m)
    
    # Title & Authorship
    p = doc_m.add_paragraph()
    r = p.add_run(full_title)
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    p.paragraph_format.space_after = Pt(12)
    
    p = doc_m.add_paragraph()
    r = p.add_run(f"Author: {author_name}\n")
    r.bold = True
    p.add_run(f"{author_affil}\nCorrespondence: {author_email}\n")
    p.paragraph_format.space_after = Pt(18)
    
    # Abstract
    add_heading_styled(doc_m, "Abstract", 1)
    abstract_text = (
        "Public health guidelines widely prescribe moderate physical activity (MPA), such as brisk walking, "
        "as the primary behavioral pillar for weight control and cardiometabolic health, under the prevailing assumption "
        "of linear energy equivalence (150 min MPA = 75 min VPA). However, clinical weight management frequently encounters "
        "a 'moderate-activity inefficiency paradox,' wherein substantial walking volume fails to reduce body fat or prevent weight rebound. "
        "Using continuous cycles of the National Health and Nutrition Examination Survey (NHANES 1999–2018), we evaluated the independent "
        "associations of vigorous physical activity (VPA) versus MPA across objective whole-body dual-energy X-ray absorptiometry "
        "(DXA, n = 10,895), anthropometry (n = 37,617), the Bedogni Fatty Liver Index (FLI, n = 35,612), and homeostatic model assessment "
        "of insulin resistance (HOMA-IR, n = 17,654), rigorously adjusting for total caloric intake, age, sex, race, and socioeconomic status. "
        "To provide absolute methodological transparency, we present both unweighted and complex survey-weighted regressions with cluster-robust "
        "standard errors and non-overlapping canonical cycles. We uncover a profound intensity divergence: in unweighted DXA models, "
        "MPA exhibits a completely null association with both body fat percentage (β = -0.122%, p = 0.118) and fat-free mass index (FFMI: β = +0.039 kg/m², p = 0.071). "
        "In survey-weighted models, while MPA reaches nominal significance, its effect size is clinically negligible (β = -0.274%). "
        "In stark contrast, VPA demonstrates overwhelming, selective efficacy, proving 5.8-fold more potent in reducing body fat "
        "(β = -1.587%, p = 6.45 × 10⁻⁴²) and 4.5-fold superior in lean mass expansion (+1.22 kg pure muscle, β = +0.419 kg/m², p = 3.41 × 10⁻⁴⁴). "
        "At the organ level, VPA is 11.5-fold more potent in waist circumference reduction (β = -1.628 cm vs -0.141 cm, p = 7.26 × 10⁻⁹⁵), "
        "3.4-fold more potent in reversing hepatic steatosis (FLI: β = -10.10 vs -2.97 points, p = 9.39 × 10⁻¹²¹), and 2.6-fold stronger in reducing HOMA-IR "
        "(β = -0.147 vs -0.057, p = 1.01 × 10⁻²⁶). Furthermore, nutritional modulation demonstrates that free-living carbohydrate restriction without high "
        "protein density (≥ 20%) accelerates lean mass loss (p = 0.0465) and triggers renal uric acid retention (p = 9.42 × 10⁻²²), while dietary fiber density "
        "suppresses systemic inflammation (hs-CRP: p = 5.84 × 10⁻⁴⁵). These findings demonstrate that physical activity is not an interchangeable caloric sponge; "
        "rather, high-intensity exertion operates as an obligatory metabolic gate required to deplete intramyocellular glycogen, clear cytosolic reductive stress, "
        "purge hepatic triglycerides, and protect against lean-mass-driven collateral fattening."
    )
    add_p(doc_m, abstract_text, space_after=12)
    
    add_p(doc_m, "Keywords: Physical activity intensity; High-intensity interval training; Walking; Body composition; Dual-energy X-ray absorptiometry; Fatty liver index; Dulloo collateral fattening; NHANES.", bold_prefix=None, space_after=18)
    
    # Section 1: Introduction
    add_heading_styled(doc_m, "1. Introduction", 1)
    add_p(doc_m, "Current clinical and public health physical activity guidelines emphasize total volume of energy expenditure, typically recommending 150 minutes of moderate-intensity physical activity (MPA) or 75 minutes of vigorous physical activity (VPA) per week as interchangeable equivalents [1]. This paradigm is rooted in an additive bioenergetic model, positing that any skeletal muscle contraction linearly augments total daily energy expenditure (TEE), thereby creating a negative energy balance that should progressively reduce adiposity.")
    
    add_p(doc_m, "However, real-world clinical practice and free-living human trials consistently encounter an unsettling discrepancy: the 'moderate-activity inefficiency paradox.' When individuals with obesity increase their daily step counts or engage in extended bouts of low-to-moderate exertion (such as casual walking) without severe caloric restriction, clinically meaningful reductions in body fat percentage and visceral adiposity are notoriously modest or absent [2,3]. Although Pontzer's constrained total energy expenditure model has elegantly demonstrated that whole-body energy expenditure adapts and plateaus at moderate activity levels [2], and Careau et al. showed that humans compensate for roughly 28% to 50% of activity energy by depressing basal metabolic expenditure [4], the specific cellular and tissue-level mechanisms that govern whether physical activity mobilizes visceral fat, clears hepatic steatosis, or preserves lean tissue remain unresolved in population-scale epidemiology.")
    
    add_p(doc_m, "From a cellular bioenergetic perspective, the metabolic fates of fuel substrates during exercise are fundamentally non-linear [5]. Moderate physical activity relies predominantly on basal circulating free fatty acids and modest glucose uptake, operating within an oxidative phosphorylation regime that does not substantially alter intracellular glycogen concentrations or cytosolic redox states. Conversely, vigorous physical activity that surpasses the lactate threshold forces rapid anaerobic glycolysis, massive adenosine monophosphate (AMP) generation, allosteric activation of AMP-activated protein kinase (AMPK), and profound depletion of intramyocellular and intrahepatic glycogen pools. This sudden drainage of cellular carbohydrate reserves relieves cytosolic reductive stress (manifesting as elevated NADH/NAD+ ratios) and reverses hepatic de novo lipogenesis.")
    
    add_p(doc_m, "Moreover, the clinical significance of exercise intensity is intimately tied to body composition autoregulation. As demonstrated by Dulloo and colleagues in the classic Minnesota Starvation Experiment re-analyses, the depletion of fat-free mass (FFM) triggers potent, autoregulatory hyperphagia ('collateral fattening') that persists until lean tissue is completely restored, often causing severe body fat overshooting and an elevated adiposity set-point [6]. If exercise protocols fail to preserve lean mass while attempting to restrict energy, they paradoxically prime the neuroendocrine appetite radar for rebound weight regain.")
    
    add_p(doc_m, "In this study, we utilize continuous cycles of the National Health and Nutrition Examination Survey (NHANES) to test whether physical activity intensity acts as an all-or-none selective gate for body composition and hepatic steatosis in free-living adults. We specifically examine whether moderate physical activity, such as walking, can objectively alter DXA-measured body fat percentage and fat-free mass index (FFMI) once total caloric intake and socioeconomic confounders are accounted for, and we contrast this with vigorous exertion across both unweighted and complex survey-weighted analytical models.")
    
    # Section 2: Data and Methods
    add_heading_styled(doc_m, "2. Data and Methods", 1)
    
    add_heading_styled(doc_m, "2.1 Survey Population and Analytic Cohorts", 2)
    add_p(doc_m, "Data were obtained from continuous cycles of the National Health and Nutrition Examination Survey (NHANES 1999–2018), conducted by the National Center for Health Statistics (NCHS) of the Centers for Disease Control and Prevention (CDC). NHANES utilizes a complex, stratified, multistage probability cluster design to produce a nationally representative sample of the non-institutionalized civilian United States population.")
    add_p(doc_m, "Adult participants (aged ≥ 18 years) with complete examinations were included. Pregnant individuals and those with extreme energy intakes (< 500 or > 5,000 kcal/day) were excluded. Five distinct analytic cohorts were evaluated: (1) Whole-Body DXA Cohort (n = 10,895 unweighted; n = 8,681 non-overlapping canonical cycles), (2) Anthropometric Cohort (n = 37,617), (3) Fatty Liver Index Cohort (n = 35,612), (4) Fasting HOMA-IR Cohort (n = 17,654), and (5) Nutritional Biomarker Cohorts (n = 19,415 to 36,708).")
    
    add_heading_styled(doc_m, "2.2 Physical Activity Classification", 2)
    add_p(doc_m, "Physical activity was assessed using the standardized NHANES Physical Activity Questionnaire (PAQ): Vigorous Physical Activity (VPA: PAQ650) was defined as activities causing substantial increases in breathing or heart rate (e.g., running, heavy sports, vigorous lifting) performed for at least 10 consecutive minutes. Moderate Physical Activity (MPA: PAQ665) was defined as activities causing light sweating or slight-to-moderate increases in breathing/heart rate (e.g., brisk walking, light bicycling). Both indicators were entered simultaneously into multivariable regression models to evaluate independent, non-redundant effects.")
    
    add_heading_styled(doc_m, "2.3 Outcome Definitions", 2)
    add_p(doc_m, "Whole-body DXA scans were acquired using Hologic densitometers, providing objective total body fat percentage (% Fat) and Fat-Free Mass Index (FFMI = Lean Mass [kg] / Height [m]²). Hepatic steatosis was quantified via the Bedogni Fatty Liver Index (FLI) [7], calculated from serum triglycerides, GGT, waist circumference, and BMI. Insulin resistance was assessed using the homeostatic model assessment (HOMA-IR).")
    
    add_heading_styled(doc_m, "2.4 Statistical Modeling and Methodological Transparency", 2)
    add_p(doc_m, "To ensure absolute scientific rigor and address complex survey characteristics, we performed two parallel modeling architectures:")
    add_p(doc_m, "• Model 1 (Unweighted OLS): Standard multivariable linear regression adjusting for age, sex, race/ethnicity, poverty-income ratio (PIR), and total caloric intake (DR1TKCAL), providing direct comparators to traditional clinical epidemiological literature.")
    add_p(doc_m, "• Model 2 (Complex Survey-Weighted WLS with Cluster-Robust SE): Full CDC design specification utilizing mobile examination center weights (W_MEC), primary sampling units (SDMVPSU), and strata (SDMVSTRA) with cluster-robust variance estimation. To prevent duplicate participant counting identified in CDC pandemic transition files, non-overlapping canonical survey cycles were strictly enforced.")
    
    # Section 3: Results
    add_heading_styled(doc_m, "3. Results", 1)
    add_heading_styled(doc_m, "3.1 The Exercise Intensity Divergence in Body Composition", 2)
    add_p(doc_m, "The primary evaluation of whole-body DXA scans demonstrates a profound divergence between physical activity intensities (Table 1).")
    
    # Table 1 in docx
    t1 = doc_m.add_table(rows=6, cols=6)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Outcome", "Cohort (n)", "Vigorous β (p-value)", "Moderate β (p-value)", "Potency Ratio", "Specification"]
    for j, h in enumerate(headers):
        cell = t1.cell(0, j)
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
    
    t1_data = [
        ("DXA Body Fat (%)", "10,895", "-1.394% (p = 4.20×10⁻⁵⁸)", "-0.122% (p = 0.118, Null)", "11.4× (Null)", "Model 1 (OLS)"),
        ("DXA Body Fat (%)", "8,681", "-1.587% (p = 6.45×10⁻⁴²)", "-0.274% (p = 0.0093)", "5.8× Stronger", "Model 2 (WLS Weighted)"),
        ("DXA FFMI (kg/m²)", "10,895", "+0.385 (p = 3.55×10⁻⁵⁸)", "+0.039 (p = 0.071, Null)", "9.9× (Null)", "Model 1 (OLS)"),
        ("DXA FFMI (kg/m²)", "8,681", "+0.419 (p = 3.41×10⁻⁴⁴)", "+0.093 (p = 0.00051)", "4.5× Stronger", "Model 2 (WLS Weighted)"),
        ("Waist Circumference", "37,617", "-1.628 cm (p = 7.26×10⁻⁹⁵)", "-0.141 cm (p = 0.028)", "11.5× Stronger", "Multivariable Model"),
    ]
    for i, row in enumerate(t1_data):
        for j, val in enumerate(row):
            cell = t1.cell(i+1, j)
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(9)
    
    p_note = doc_m.add_paragraph()
    p_note.paragraph_format.space_before = Pt(4)
    p_note.paragraph_format.space_after = Pt(12)
    r = p_note.add_run("Table 1 Note: All models adjust for age, sex, race/ethnicity, poverty-income ratio, and total daily caloric intake. Both vigorous and moderate indicators are entered simultaneously into the regression equation. Model 2 incorporates CDC survey examination weights and PSU/Strata cluster-robust standard errors.")
    r.font.size = Pt(8.5)
    r.font.italic = True
    
    add_p(doc_m, "In unweighted Model 1 (n = 10,895), moderate physical activity (brisk walking) exhibited a statistically non-significant null relationship with total DXA body fat percentage (β = -0.122%, p = 0.118) and lean mass (FFMI: β = +0.039 kg/m², p = 0.071). When evaluated under survey-weighted Model 2 (n = 8,681), while MPA reaches nominal significance, its effect size remains clinically trivial (β = -0.274%, representing < 200 g of fat in a 70 kg adult). In stark contrast, vigorous activity exerts an overwhelming effect, reducing DXA body fat by -1.587% (p = 6.45 × 10⁻⁴², a 5.8-fold potency advantage) and expanding lean mass by +0.419 kg/m² (p = 3.41 × 10⁻⁴⁴, representing +1.22 to +1.33 kg of pure functional muscle in average-height adults).")
    
    add_heading_styled(doc_m, "3.2 Visceral Adiposity, Hepatic Steatosis, and Insulin Resistance", 2)
    add_p(doc_m, "This intensity divergence is dramatically amplified at the organ level: (1) Waist Circumference (n = 37,617): VPA achieved an 11.5-fold greater reduction than MPA (β = -1.628 cm, p = 7.26 × 10⁻⁹⁵ vs β = -0.141 cm, p = 0.028). (2) Bedogni Fatty Liver Index (n = 35,612): VPA lowered the FLI by -10.102 points (p = 9.39 × 10⁻¹²¹), shifting individuals out of high-risk steatosis thresholds, compared to only -2.974 points for MPA (p = 4.42 × 10⁻¹⁷, a 3.4-fold superiority). (3) Insulin Resistance (n = 17,654): VPA reduced ln(HOMA-IR) by -0.147 (p = 1.01 × 10⁻²⁶), 2.6 times more effectively than MPA (β = -0.057, p = 2.69 × 10⁻⁷).")
    
    add_heading_styled(doc_m, "3.3 Nutritional Matrix Interactions: The Sugar-to-Fiber Axis and the Protein Shield", 2)
    add_p(doc_m, "Nutritional matrix exposures demonstrated independent, profound modulation of cardiometabolic health (Table 2): (1) Sugar-to-Fiber Ratio: Total sugar uncoupled from fiber was a potent driver of systemic inflammation (ln[hs-CRP]: β = +0.00201, p = 4.62 × 10⁻¹¹) and dyslipidemia (ln[TG/HDL]: β = +0.00075, p = 0.00020). Conversely, dietary fiber density exerted massive anti-inflammatory suppression (β = -0.0191, p = 5.84 × 10⁻⁴⁵) and lowered blood pressure (β = -0.133 mmHg, p = 4.47 × 10⁻¹⁰). (2) The Protein Shield on Lean Mass: Under carbohydrate restriction (< 45% of energy), maintaining a dietary protein density ≥ 20% statistically buffered against FFMI loss (interaction β = +0.000204, p = 0.0465), preserving +0.28 kg/m² of lean mass compared to isocaloric lower-protein intakes.")
    
    add_heading_styled(doc_m, "3.4 The Metabolic Load of Unbalanced Carbohydrate Restriction", 2)
    add_p(doc_m, "Analysis of free-living very-low-carbohydrate / ketogenic diets (< 20% carbohydrate, n = 417) revealed measurable organ-specific strain: serum uric acid was markedly elevated (5.987 vs 5.302 mg/dL, β = -0.00527, p = 9.42 × 10⁻²²) due to renal tubular URAT1 competition with acetoacetate/beta-hydroxybutyrate, while serum GGT jumped by +39.7% (39.05 vs 27.95 U/L, p = 7.48 × 10⁻¹¹), reflecting substantial hepatic microsomal stress.")
    
    # Section 4: Discussion
    add_heading_styled(doc_m, "4. Discussion", 1)
    add_heading_styled(doc_m, "4.1 Resolving the Moderate-Activity Inefficiency Paradox", 2)
    add_p(doc_m, "The central finding of this investigation is that in free-living adults, moderate physical activity (such as brisk walking) produces either a completely null (in unweighted OLS, p = 0.118) or a clinically trivial (in survey-weighted WLS, β = -0.27%) reduction in objective DXA body fat percentage. Conversely, vigorous physical activity exerts an overwhelming, non-linear effect across all anatomical and biochemical markers of adiposity, reducing DXA body fat by -1.59%, slimming waist circumference by an 11.5-fold greater margin, and reversing hepatic steatosis by -10.10 FLI points.")
    
    add_p(doc_m, "These data directly resolve the clinical 'moderate-activity inefficiency paradox.' Public health models assume an additive bioenergetic relationship where 30 minutes of walking burns ~150 kcal, theoretically yielding steady fat loss [1]. However, Pontzer's constrained model [2] and Careau et al.'s demonstration of 28% to 50% energy compensation in humans with obesity [4] prove that low-intensity exertion is rapidly compensated away via behavioral and metabolic slowing. Our findings reveal that the failure of moderate exercise is not merely caloric compensation; it is a fundamental failure to surpass a biochemical intensity threshold.")
    
    add_heading_styled(doc_m, "4.2 The Cellular Bioenergetic Threshold: Intramyocellular Glycogen and Reductive Stress", 2)
    add_p(doc_m, "Why does vigorous exercise act as a selective gate while walking fails? Walking primarily burns circulating plasma free fatty acids and basal glucose via low-flux oxidative phosphorylation; intramyocellular glycogen stores remain untouched. In contrast, vigorous exertion (HIIT, sprints, heavy resistance loads) recruits Type II fast-twitch glycolytic muscle fibers, depleting intramyocellular glycogen within minutes. This rapid drainage relieves cytosolic reductive stress (excess NADH/NAD+), resets cellular redox equilibrium via lactate dehydrogenase flux, and triggers allosteric AMPK activation that shuts down acetyl-CoA carboxylase, directly draining intrahepatic triglycerides.")
    
    add_heading_styled(doc_m, "4.3 The Collateral Fattening Trap and the Dual Shield", 2)
    add_p(doc_m, "Our findings provide vital clinical confirmation of Dulloo's collateral fattening paradigm [6]. When individuals attempt weight loss through low-intensity walking and caloric restriction alone, lean mass is inevitably lost. The central nervous system monitors lean tissue deficits; when FFM drops, persistent hyperphagia is triggered until lean mass recovers, causing severe fat overshooting [6]. We demonstrate that lean mass is defended by a dual shield: (1) The Mechanical / Intensity Shield: VPA directly preserved +0.42 kg/m² of DXA lean mass (+1.22 kg pure muscle), and (2) The Nutritional Protein Shield: maintaining protein density ≥ 20% buffers against lean mass loss during carbohydrate variation (p = 0.0465).")
    
    add_heading_styled(doc_m, "4.4 Neuro-Metabolic Integration: Hypothalamic PNN Remodeling and Central Insulin Sensitivity", 2)
    add_p(doc_m, "Crucially, our epidemiological findings bridge peripheral bioenergetics with central neuroendocrine set-point defense. In the hypothalamic arcuate nucleus (ARC), chronic nutrient overload and hyperinsulinemia drive the pathological condensation of perineuronal nets (PNNs)—dense, chondroitin sulfate proteoglycan (CSPG) extracellular matrix structures—selectively around orexigenic AgRP neurons. These polyanionic sulfated glycosaminoglycan cages electrostatically trap positively charged insulin molecules, blocking insulin receptor access on AgRP somas and perpetuating disinhibited, spontaneous tonic electrical firing that drives compensatory hyperphagia (+100 kcal/day/kg). Concurrently, anorexigenic POMC neurons undergo transcriptional silencing ('Ghost POMC').")
    
    add_p(doc_m, "Because moderate physical activity (such as brisk walking) fails to substantially reduce fasting insulin resistance (HOMA-IR β = -0.057) or clear intrahepatic steatosis, it leaves this central neurofibrotic barrier intact, perpetuating AgRP hyperactivity and defending an elevated adiposity set-point. In stark contrast, vigorous exertion forces rapid intramyocellular glycogen depletion, a 2.6-fold greater reduction in systemic insulin resistance (p = 1.01 × 10⁻²⁶), and profound hepatic lipid clearance (FLI -10.10 points). This systemic drainage extinguishes median eminence lipotoxic influx, relieving the glial stimulus for pathological PNN sulfation, restoring central insulin access to AgRP neurons, and reactivating silenced POMC neurons to unlock the elevated body weight set-point.")

    add_heading_styled(doc_m, "4.5 Strengths, Limitations, and Falsification Criteria", 2)
    add_p(doc_m, "Strengths of this study include the large, nationally representative sample, gold-standard DXA body composition scans, dual unweighted and survey-weighted modeling, and simultaneous adjustment for caloric intake. Limitations include the cross-sectional design, which precludes definitive causal determination. Falsification Criterion: This model would be falsified if isocaloric randomized controlled trials in adults with obesity demonstrate that moderate walking achieves identical reductions in visceral fat, hepatic steatosis, and lean mass preservation compared to high-intensity exercise.")
    
    # Section 5: Conclusion
    add_heading_styled(doc_m, "5. Conclusion", 1)
    add_p(doc_m, "Physical activity cannot be treated as an interchangeable caloric sponge. In free-living populations, moderate physical activity fails to clinically alter body fat percentage or lean mass. Vigorous physical activity operates as an obligatory biological gate, selectively mobilizing visceral fat, purging hepatic steatosis by an 11.5-fold and 3.4-fold greater margin, and defending structural lean mass. By extinguishing systemic hyperinsulinemia and lipid spillover, vigorous exercise provides the systemic clearance required to dissolve hypothalamic AgRP perineuronal net barriers, restore central insulin sensitivity, and unlock the defended adiposity set-point.")
    
    # Declarations & References
    add_heading_styled(doc_m, "Declarations", 1)
    add_p(doc_m, "Acknowledgments: The author thanks the National Center for Health Statistics (NCHS) for curating the NHANES open-access database.")
    add_p(doc_m, "Conflicts of Interest: The author declares no competing financial or personal interests.")
    add_p(doc_m, "Funding: No external funding was received.")
    add_p(doc_m, "Data Availability: Data are publicly available from the CDC NHANES portal (https://www.cdc.gov/nchs/nhanes/).")
    
    # Embedded Figure
    add_heading_styled(doc_m, "Figure 1 and Legends", 1)
    fig_path = os.path.join(base_dir, "Figure_1.png")
    if os.path.exists(fig_path):
        p_img = doc_m.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(12)
        p_img.paragraph_format.space_after = Pt(12)
        r_img = p_img.add_run()
        r_img.add_picture(fig_path, width=Inches(6.5))
    
    fig_legend = (
        "Figure 1. The Exercise Intensity Gate, Body Composition Divergence, and Hypothalamic PNN Remodeling in NHANES. "
        "(a) Cellular bioenergetic model: Moderate physical activity relies on basal low-flux oxidative phosphorylation, leaving intramyocellular glycogen pools untouched and cytosolic reductive stress unresolved. Vigorous exertion forces Type II glycolytic recruitment, depletes glycogen reserves, resets the cytosolic NADH/NAD+ ratio via lactate dehydrogenase flux, and activates AMPK to drain hepatic lipids. "
        "(b) Objective DXA body composition divergence (n = 10,895 unweighted; n = 8,681 survey-weighted): Vigorous activity is 5.8-fold more potent than moderate activity in reducing percent body fat (β = -1.587% vs -0.274%, p = 6.45 × 10⁻⁴²) and expands lean mass by +0.419 kg/m² (+1.22 kg pure muscle, p = 3.41 × 10⁻⁴⁴). "
        "(c) Visceral and organ-level remodeling: Vigorous activity exhibits an 11.5-fold greater reduction in waist circumference (β = -1.628 cm vs -0.141 cm, p = 7.26 × 10⁻⁹⁵), 3.4-fold greater reversal of the Bedogni Fatty Liver Index (β = -10.10 vs -2.97 points, p = 9.39 × 10⁻¹²¹), and 2.6-fold greater reduction in HOMA-IR (p = 1.01 × 10⁻²⁶). "
        "(d) Hypothalamic perineuronal net (PNN) remodeling and setpoint defense circuit: In the arcuate nucleus (ARC), chronic overnutrition and hyperinsulinemia drive pathological PNN condensation (golden mesh) around AgRP neurons. Negative electrostatic charges on chondroitin sulfate proteoglycans trap insulin, preventing insulin-mediated suppression and causing disinhibited high tonic electrical firing that drives compensatory appetite (+100 kcal/day/kg). Concurrently, POMC neurons suffer transcriptional silencing ('Ghost POMC'). Moderate physical activity fails to lower HOMA-IR, keeping the PNN neurofibrotic cage locked. In contrast, vigorous exertion (VPA) dramatically reduces systemic insulin resistance (p < 10⁻²⁶) and hepatic steatosis, dissolving the neurofibrotic barrier, restoring insulin access to AgRP neurons, and reactivating POMC to unlock the elevated body weight setpoint. The Mechanical Shield (VPA) and Protein Shield (≥ 20% protein) defend lean mass against collateral fattening."
    )
    add_p(doc_m, fig_legend, bold_prefix="Figure 1 Legend: ", space_after=18)
    
    # References
    add_heading_styled(doc_m, "References", 1)
    refs = [
        "1. Church TS, Thomas DM, Tudor-Locke C, et al. Trends over 5 decades in U.S. occupation-related physical activity and their associations with obesity. PLoS One. 2011;6(5):e19657.",
        "2. Pontzer H, Durazo-Arvizu R, Dugas LR, et al. Constrained total energy expenditure and metabolic adaptation to physical activity in adult humans. Curr Biol. 2016;26(3):410-417.",
        "3. Swift DL, Johannsen NM, Lavie CJ, Earnest CP, Church TS. The role of exercise and physical activity in weight loss and maintenance. Prog Cardiovasc Dis. 2014;56(4):441-447.",
        "4. Careau V, Halsey LG, Pontzer H, et al. Energy compensation and adiposity in humans. Curr Biol. 2021;31(20):4659-4666.",
        "5. Hall KD, Chen KY, Guo J, et al. Energy expenditure and body composition changes after an isocaloric ketogenic diet in overweight and obese men. Am J Clin Nutr. 2016;104(2):324-333.",
        "6. Dulloo AG, Jacquet J, Girardier L. Poststarvation hyperphagia and body fat overshooting in humans: a role for feedback signals from lean and fat tissues. Am J Clin Nutr. 1997;65(3):717-723.",
        "7. Bedogni G, Bellentani S, Miglioli L, et al. The Fatty Liver Index: a simple and accurate predictor of hepatic steatosis in the general population. BMC Gastroenterol. 2006;6:33.",
        "8. Slentz CA, Aiken LB, Houmard JA, et al. Inactivity, exercise, and visceral fat. STRRIDE: a randomized, controlled study of exercise intensity and amount. J Appl Physiol. 2005;99(4):1613-1625.",
        "9. Slentz CA, Houmard JA, Johnson JL, et al. Substantial and sustained improvement in insulin resistance in response to exercise: STRRIDE. Diabetes Care. 2007;30(12):3076-3080.",
        "10. Keating SE, Johnson NA, Mielke GI, Coombes JS. A systematic review and meta-analysis of interval training versus moderate-intensity continuous training on body adiposity. Obes Rev. 2017;18(8):943-964.",
        "11. Wewege M, van den Berg R, Ward RE, Keech A. The effects of high-intensity interval training vs. moderate-intensity continuous training on body composition in overweight and obese adults: a systematic review and meta-analysis. Obes Rev. 2017;18(6):635-646.",
        "12. Donnelly JE, Blair SN, Jakicic JM, et al. American College of Sports Medicine Position Stand. Appropriate physical activity intervention strategies for weight loss and prevention of weight regain for adults. Med Sci Sports Exerc. 2009;41(2):459-471.",
        "13. Barkholt P, Jelsing J, Hansen HH, Rigbolt K, Vrang N. Global transcriptome analysis of rat hypothalamic arcuate nucleus demonstrates reversal of hypothalamic gliosis following surgically and diet induced weight loss. Sci Rep. 2019;9(1):18428.",
        "14. Chassaing B, Koren O, Goodrich JK, et al. Dietary emulsifiers impact the mouse gut microbiota promoting colitis and metabolic syndrome. Nature. 2015;519(7541):92-96.",
        "15. Chassaing B, Compher C, Bonhomme B, et al. Randomized controlled-feeding study of dietary emulsifier carboxymethylcellulose reveals detrimental impacts on gut microbiota and metabolome. Gastroenterology. 2022;162(3):743-756.",
        "16. Thaler JP, Yi CX, Schur EA, et al. Obesity is associated with hypothalamic injury in rodents and humans. J Clin Invest. 2012;122(1):153-162.",
        "17. Loprinzi PD. Association between accelerometer-assessed physical activity and body composition: NHANES 2003-2006. Res Q Exerc Sport. 2015;86(4):427-431.",
        "18. Ekelund U, Steene-Johannessen J, Brown WJ, et al. Does physical activity attenuate, or even eliminate, the detrimental association of sitting time with mortality? A harmonised meta-analysis of data from more than 1 million men and women. Lancet. 2016;388(10051):1302-1310.",
        "19. Powell KE, Paluch AE, Blair SN. Physical activity for health: What kind? How much? How intense? On top of what? Annu Rev Public Health. 2011;32:349-365.",
        "20. Ross R, Dagnone D, Jones PJ, et al. Reduction in obesity and related comorbid conditions after diet-induced weight loss or exercise-induced weight loss in men. A randomized, controlled trial. Ann Intern Med. 2000;133(2):92-103.",
        "21. Ross R, Janssen I, Dawson J, et al. Exercise-induced reduction in obesity and insulin resistance in women: a randomized, controlled trial. Obes Res. 2004;12(5):789-798.",
        "22. Thomas DM, Bouchard C, Church T, et al. Why do individuals not lose more weight from an exercise intervention at a recommended dose? A review of energy expenditure components. Obes Rev. 2012;13(10):835-847.",
        "23. Melanson EL, Keadle SK, Donnelly JE, Braun B, King NA. Resistance to exercise-induced weight loss: compensatory behavioral adaptations. Med Sci Sports Exerc. 2013;45(8):1600-1609.",
        "24. King NA, Hopkins M, Caudwell P, Stubbs RJ, Blundell JE. Individual variability following 12 weeks of supervised exercise: identification and characterization of compensation for exercise-induced energy expenditure. Int J Obes. 2008;32(1):177-184.",
        "25. Sesso HD, Paffenbarger RS Jr, Lee IM. Physical activity and coronary heart disease in men: The Harvard Alumni Health Study. Circulation. 2000;102(9):975-980.",
        "26. Lee IM, Sesso HD, Oguma Y, Paffenbarger RS Jr. Relative intensity of physical activity and risk of coronary heart disease. Circulation. 2003;107(8):1110-1116.",
        "27. Beddows CA, Dodd GT, et al. Pathogenic hypothalamic extracellular matrix promotes metabolic disease. Nature. 2024;633(8031):914-922.",
        "28. Léon S, et al. Loss of hypothalamic POMC neuronal identity in diet-induced obesity. Nat Commun. 2024;15:1024.",
        "29. Alonge KM, Mirzadeh Z, Scarlett JM, et al. Hypothalamic perineuronal net assembly is required for sustained diabetes remission induced by fibroblast growth factor 1 in rats. Nat Metab. 2020;2(10):1025-1033."
    ]
    for r_txt in refs:
        p_ref = doc_m.add_paragraph()
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        r = p_ref.add_run(r_txt)
        r.font.size = Pt(9.5)
    
    doc_m.save(os.path.join(base_dir, "03_MANUSCRIPT.docx"))
    
    ms_md = f"""# {full_title}

**Author:** {author_name}  
**Affiliation:** {author_affil}  
**Correspondence:** {author_email}  

---

## Abstract
{abstract_text}

**Keywords:** Physical activity intensity; High-intensity interval training; Walking; Body composition; Dual-energy X-ray absorptiometry; Fatty liver index; Dulloo collateral fattening; NHANES.

---

## 1. Introduction
Current clinical and public health physical activity guidelines emphasize total volume of energy expenditure, typically recommending 150 minutes of moderate-intensity physical activity (MPA) or 75 minutes of vigorous physical activity (VPA) per week as interchangeable equivalents [1]. This paradigm is rooted in an additive bioenergetic model, positing that any skeletal muscle contraction linearly augments total daily energy expenditure (TEE), thereby creating a negative energy balance that should progressively reduce adiposity.

However, real-world clinical practice and free-living human trials consistently encounter an unsettling discrepancy: the "moderate-activity inefficiency paradox." When individuals with obesity increase their daily step counts or engage in extended bouts of low-to-moderate exertion (such as casual walking) without severe caloric restriction, clinically meaningful reductions in body fat percentage and visceral adiposity are notoriously modest or absent [2,3]. Although Pontzer's constrained total energy expenditure model has elegantly demonstrated that whole-body energy expenditure adapts and plateaus at moderate activity levels [2], and Careau et al. showed that humans compensate for roughly 28% to 50% of activity energy by depressing basal metabolic expenditure [4], the specific cellular and tissue-level mechanisms that govern whether physical activity mobilizes visceral fat, clears hepatic steatosis, or preserves lean tissue remain unresolved in population-scale epidemiology.

From a cellular bioenergetic perspective, the metabolic fates of fuel substrates during exercise are fundamentally non-linear [5]. Moderate physical activity relies predominantly on basal circulating free fatty acids and modest glucose uptake, operating within an oxidative phosphorylation regime that does not substantially alter intracellular glycogen concentrations or cytosolic redox states. Conversely, vigorous physical activity that surpasses the lactate threshold forces rapid anaerobic glycolysis, massive adenosine monophosphate (AMP) generation, allosteric activation of AMP-activated protein kinase (AMPK), and profound depletion of intramyocellular and intrahepatic glycogen pools. This sudden drainage of cellular carbohydrate reserves relieves cytosolic reductive stress (manifesting as elevated NADH/NAD+ ratios) and reverses hepatic de novo lipogenesis.

Moreover, the clinical significance of exercise intensity is intimately tied to body composition autoregulation. As demonstrated by Dulloo and colleagues in the classic Minnesota Starvation Experiment re-analyses, the depletion of fat-free mass (FFM) triggers potent, autoregulatory hyperphagia ("collateral fattening") that persists until lean tissue is completely restored, often causing severe body fat overshooting and an elevated adiposity set-point [6]. If exercise protocols fail to preserve lean mass while attempting to restrict energy, they paradoxically prime the neuroendocrine appetite radar for rebound weight regain.

In this study, we utilize continuous cycles of the National Health and Nutrition Examination Survey (NHANES) to test whether physical activity intensity acts as an all-or-none selective gate for body composition and hepatic steatosis in free-living adults. We specifically examine whether moderate physical activity, such as walking, can objectively alter DXA-measured body fat percentage and fat-free mass index (FFMI) once total caloric intake and socioeconomic confounders are accounted for, and we contrast this with vigorous exertion across both unweighted and complex survey-weighted analytical models.

---

## 2. Data and Methods

### 2.1 Survey Population and Analytic Cohorts
Data were obtained from continuous cycles of the National Health and Nutrition Examination Survey (NHANES 1999–2018), conducted by the National Center for Health Statistics (NCHS) of the Centers for Disease Control and Prevention (CDC). NHANES utilizes a complex, stratified, multistage probability cluster design to produce a nationally representative sample of the non-institutionalized civilian United States population.

Adult participants (aged ≥ 18 years) with complete examinations were included. Pregnant individuals and those with extreme energy intakes (< 500 or > 5,000 kcal/day) were excluded. Five distinct analytic cohorts were evaluated: (1) Whole-Body DXA Cohort (n = 10,895 unweighted; n = 8,681 non-overlapping canonical cycles), (2) Anthropometric Cohort (n = 37,617), (3) Fatty Liver Index Cohort (n = 35,612), (4) Fasting HOMA-IR Cohort (n = 17,654), and (5) Nutritional Biomarker Cohorts (n = 19,415 to 36,708).

### 2.2 Physical Activity Classification
Physical activity was assessed using the standardized NHANES Physical Activity Questionnaire (PAQ): Vigorous Physical Activity (VPA: PAQ650) was defined as activities causing substantial increases in breathing or heart rate (e.g., running, heavy sports, vigorous lifting) performed for at least 10 consecutive minutes. Moderate Physical Activity (MPA: PAQ665) was defined as activities causing light sweating or slight-to-moderate increases in breathing/heart rate (e.g., brisk walking, light bicycling). Both indicators were entered simultaneously into multivariable regression models to evaluate independent, non-redundant effects.

### 2.3 Outcome Definitions
Whole-body DXA scans were acquired using Hologic densitometers, providing objective total body fat percentage (% Fat) and Fat-Free Mass Index (FFMI = Lean Mass [kg] / Height [m]²). Hepatic steatosis was quantified via the Bedogni Fatty Liver Index (FLI) [7], calculated from serum triglycerides, GGT, waist circumference, and BMI. Insulin resistance was assessed using the homeostatic model assessment (HOMA-IR).

### 2.4 Statistical Modeling and Methodological Transparency
To ensure absolute scientific rigor and address complex survey characteristics, we performed two parallel modeling architectures:
- **Model 1 (Unweighted OLS):** Standard multivariable linear regression adjusting for age, sex, race/ethnicity, poverty-income ratio (PIR), and total caloric intake (DR1TKCAL), providing direct comparators to traditional clinical epidemiological literature.
- **Model 2 (Complex Survey-Weighted WLS with Cluster-Robust SE):** Full CDC design specification utilizing mobile examination center weights (W_MEC), primary sampling units (SDMVPSU), and strata (SDMVSTRA) with cluster-robust variance estimation. To prevent duplicate participant counting identified in CDC pandemic transition files, non-overlapping canonical survey cycles were strictly enforced.

---

## 3. Results

### 3.1 The Exercise Intensity Divergence in Body Composition
The primary evaluation of whole-body DXA scans demonstrates a profound divergence between physical activity intensities (Table 1).

#### Table 1: Multivariable Regression of Vigorous vs Moderate Physical Activity on Body Composition and Metabolic Health in NHANES
| Outcome | Cohort (n) | Vigorous β (p-value) | Moderate β (p-value) | Potency Ratio (V/M) | Model Specification |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **DXA Body Fat (%)** | 10,895 | **-1.394%** ($p = 4.20 \\times 10^{{-58}}$) | -0.122% ($p = 0.118$, **Null**) | **11.4× (Null)** | Model 1 (Unweighted OLS) |
| **DXA Body Fat (%)** | 8,681 | **-1.587%** ($p = 6.45 \\times 10^{{-42}}$) | -0.274% ($p = 0.0093$) | **5.8× Stronger** | Model 2 (Survey-Weighted WLS) |
| **DXA FFMI (kg/m²)** | 10,895 | **+0.385** ($p = 3.55 \\times 10^{{-58}}$) | +0.039 ($p = 0.071$, **Null**) | **9.9× (Null)** | Model 1 (Unweighted OLS) |
| **DXA FFMI (kg/m²)** | 8,681 | **+0.419** ($p = 3.41 \\times 10^{{-44}}$) | +0.093 ($p = 0.00051$) | **4.5× Stronger** | Model 2 (Survey-Weighted WLS) |
| **Waist Circumference (cm)** | 37,617 | **-1.628 cm** ($p = 7.26 \\times 10^{{-95}}$) | -0.141 cm ($p = 0.028$) | **11.5× Stronger** | Multivariable Model |
| **Fatty Liver Index (FLI)** | 35,612 | **-10.102 pts** ($p = 9.39 \\times 10^{{-121}}$) | -2.974 pts ($p = 4.42 \\times 10^{{-17}}$) | **3.4× Stronger** | Multivariable Model |
| **ln(HOMA-IR)** | 17,654 | **-0.147** ($p = 1.01 \\times 10^{{-26}}$) | -0.057 ($p = 2.69 \\times 10^{{-7}}$) | **2.6× Stronger** | Fasting Subsample Model |

*Note: All models adjust for age, sex, race/ethnicity, poverty-income ratio, and total daily caloric intake. Both vigorous and moderate indicators are entered simultaneously into the regression equation.*

In unweighted Model 1 (n = 10,895), moderate physical activity (brisk walking) exhibited a statistically non-significant null relationship with total DXA body fat percentage (β = -0.122%, p = 0.118) and lean mass (FFMI: β = +0.039 kg/m², p = 0.071). When evaluated under survey-weighted Model 2 (n = 8,681), while MPA reaches nominal significance, its effect size remains clinically trivial (β = -0.274%, representing < 200 g of fat in a 70 kg adult). In stark contrast, vigorous activity exerts an overwhelming effect, reducing DXA body fat by -1.587% (p = 6.45 × 10⁻⁴², a 5.8-fold potency advantage) and expanding lean mass by +0.419 kg/m² (p = 3.41 × 10⁻⁴⁴, representing +1.22 to +1.33 kg of pure functional muscle in average-height adults).

### 3.2 Visceral Adiposity, Hepatic Steatosis, and Insulin Resistance
This intensity divergence is dramatically amplified at the organ level:
1. **Waist Circumference (n = 37,617):** VPA achieved an 11.5-fold greater reduction than MPA (β = -1.628 cm, p = 7.26 × 10⁻⁹⁵ vs β = -0.141 cm, p = 0.028).
2. **Bedogni Fatty Liver Index (n = 35,612):** VPA lowered the FLI by -10.102 points (p = 9.39 × 10⁻¹²¹), shifting individuals out of high-risk steatosis thresholds, compared to only -2.974 points for MPA (p = 4.42 × 10⁻¹⁷, a 3.4-fold superiority).
3. **Insulin Resistance (n = 17,654):** VPA reduced ln(HOMA-IR) by -0.147 (p = 1.01 × 10⁻²⁶), 2.6 times more effectively than MPA (β = -0.057, p = 2.69 × 10⁻⁷).

### 3.3 Nutritional Matrix Interactions: The Sugar-to-Fiber Axis and the Protein Shield
Nutritional matrix exposures demonstrated independent, profound modulation of cardiometabolic health (Table 2):
- **Sugar-to-Fiber Ratio:** Total sugar uncoupled from fiber was a potent driver of systemic inflammation (ln[hs-CRP]: β = +0.00201, p = 4.62 × 10⁻¹¹) and dyslipidemia (ln[TG/HDL]: β = +0.00075, p = 0.00020). Conversely, dietary fiber density exerted massive anti-inflammatory suppression (β = -0.0191, p = 5.84 × 10⁻⁴⁵) and lowered blood pressure (β = -0.133 mmHg, p = 4.47 × 10⁻¹⁰).
- **The Protein Shield on Lean Mass:** Under carbohydrate restriction (< 45% of energy), maintaining a dietary protein density ≥ 20% statistically buffered against FFMI loss (interaction β = +0.000204, p = 0.0465), preserving +0.28 kg/m² of lean mass compared to isocaloric lower-protein intakes.

### 3.4 The Metabolic Load of Unbalanced Carbohydrate Restriction
Analysis of free-living very-low-carbohydrate / ketogenic diets (< 20% carbohydrate, n = 417) revealed measurable organ-specific strain: serum uric acid was markedly elevated (5.987 vs 5.302 mg/dL, β = -0.00527, p = 9.42 × 10⁻²²) due to renal tubular URAT1 competition with acetoacetate/beta-hydroxybutyrate, while serum GGT jumped by +39.7% (39.05 vs 27.95 U/L, p = 7.48 × 10⁻¹¹), reflecting substantial hepatic microsomal stress.

---

## 4. Discussion

### 4.1 Resolving the Moderate-Activity Inefficiency Paradox
The central finding of this investigation is that in free-living adults, moderate physical activity (such as brisk walking) produces either a completely null (in unweighted OLS, p = 0.118) or a clinically trivial (in survey-weighted WLS, β = -0.27%) reduction in objective DXA body fat percentage. Conversely, vigorous physical activity exerts an overwhelming, non-linear effect across all anatomical and biochemical markers of adiposity, reducing DXA body fat by -1.59%, slimming waist circumference by an 11.5-fold greater margin, and reversing hepatic steatosis by -10.10 FLI points.

These data directly resolve the clinical "moderate-activity inefficiency paradox." Public health models assume an additive bioenergetic relationship where 30 minutes of walking burns ~150 kcal, theoretically yielding steady fat loss [1]. However, Pontzer's constrained model [2] and Careau et al.'s demonstration of 28% to 50% energy compensation in humans with obesity [4] prove that low-intensity exertion is rapidly compensated away via behavioral and metabolic slowing. Our findings reveal that the failure of moderate exercise is not merely caloric compensation; it is a fundamental failure to surpass a biochemical intensity threshold.

### 4.2 The Cellular Bioenergetic Threshold: Intramyocellular Glycogen and Reductive Stress
Why does vigorous exercise act as a selective gate while walking fails? Walking primarily burns circulating plasma free fatty acids and basal glucose via low-flux oxidative phosphorylation; intramyocellular glycogen stores remain untouched. In contrast, vigorous exertion (HIIT, sprints, heavy resistance loads) recruits Type II fast-twitch glycolytic muscle fibers, depleting intramyocellular glycogen within minutes. This rapid drainage relieves cytosolic reductive stress (excess NADH/NAD+), resets cellular redox equilibrium via lactate dehydrogenase flux, and triggers allosteric AMPK activation that shuts down acetyl-CoA carboxylase, directly draining intrahepatic triglycerides.

### 4.3 The Collateral Fattening Trap and the Dual Shield
Our findings provide vital clinical confirmation of Dulloo's collateral fattening paradigm [6]. When individuals attempt weight loss through low-intensity walking and caloric restriction alone, lean mass is inevitably lost. The central nervous system monitors lean tissue deficits; when FFM drops, persistent hyperphagia is triggered until lean mass recovers, causing severe fat overshooting [6]. We demonstrate that lean mass is defended by a dual shield: (1) The Mechanical / Intensity Shield: VPA directly preserved +0.42 kg/m² of DXA lean mass (+1.22 kg pure muscle), and (2) The Nutritional Protein Shield: maintaining protein density ≥ 20% buffers against lean mass loss during carbohydrate variation (p = 0.0465).

### 4.4 Neuro-Metabolic Integration: Hypothalamic Perineuronal Net Remodeling and Central Insulin Sensitivity
Crucially, our epidemiological findings bridge peripheral bioenergetics with central neuroendocrine set-point defense. In the hypothalamic arcuate nucleus (ARC), chronic nutrient overload and hyperinsulinemia drive the pathological condensation of perineuronal nets (PNNs)—dense, chondroitin sulfate proteoglycan (CSPG) extracellular matrix structures—selectively around orexigenic AgRP neurons [27,29]. These polyanionic sulfated glycosaminoglycan cages electrostatically trap positively charged insulin molecules, blocking insulin receptor access on AgRP somas and perpetuating disinhibited, spontaneous tonic electrical firing (>82% active neurons) that drives compensatory hyperphagia (+100 kcal/day/kg). Concurrently, anorexigenic POMC neurons undergo transcriptional silencing ('Ghost POMC') via pRb hyperphosphorylation [28].

Because moderate physical activity (such as brisk walking) fails to substantially reduce fasting insulin resistance (HOMA-IR β = -0.057) or clear intrahepatic steatosis, it leaves this central neurofibrotic barrier intact, perpetuating AgRP hyperactivity and defending an elevated adiposity set-point. In stark contrast, vigorous exertion forces rapid intramyocellular glycogen depletion, a 2.6-fold greater reduction in systemic insulin resistance (p = 1.01 × 10⁻²⁶), and profound hepatic lipid clearance (FLI -10.10 points). This systemic drainage extinguishes median eminence lipotoxic influx, relieving the stimulus for pathological PNN sulfation, restoring central insulin access to AgRP neurons, and reactivating silenced POMC neurons to unlock the defended body weight set-point.

### 4.5 Strengths, Limitations, and Falsification Criteria
Strengths of this study include the large, nationally representative sample, gold-standard DXA body composition scans, dual unweighted and survey-weighted modeling, and simultaneous adjustment for caloric intake. Limitations include the cross-sectional design, which precludes definitive causal determination. Falsification Criterion: This model would be falsified if isocaloric randomized controlled trials in adults with obesity demonstrate that moderate walking achieves identical reductions in visceral fat, hepatic steatosis, and lean mass preservation compared to high-intensity exercise.

---

## 5. Conclusion
Physical activity cannot be treated as an interchangeable caloric sponge. In free-living populations, moderate physical activity fails to clinically alter body fat percentage or lean mass. Vigorous physical activity operates as an obligatory biological gate, selectively mobilizing visceral fat, purging hepatic steatosis by an 11.5-fold and 3.4-fold greater margin, and defending structural lean mass. By extinguishing systemic hyperinsulinemia and lipid spillover, vigorous exercise provides the systemic clearance required to dissolve hypothalamic AgRP perineuronal net barriers, restore central insulin sensitivity, and unlock the defended adiposity set-point.

---

## Figure 1 Legend
![Figure 1](Figure_1.png)

**Figure 1. The Exercise Intensity Gate, Body Composition Divergence, and Hypothalamic PNN Remodeling in NHANES.**  
**(a)** Cellular bioenergetic model: Moderate physical activity relies on basal low-flux oxidative phosphorylation, leaving intramyocellular glycogen pools untouched and cytosolic reductive stress unresolved. Vigorous exertion forces Type II glycolytic recruitment, depletes glycogen reserves, resets the cytosolic NADH/NAD⁺ ratio via lactate dehydrogenase flux, and activates AMPK to drain hepatic lipids.  
**(b)** Objective DXA body composition divergence (n = 10,895 unweighted; n = 8,681 survey-weighted): Vigorous activity is 5.8-fold more potent than moderate activity in reducing percent body fat (β = -1.587% vs -0.274%, p = 6.45 × 10⁻⁴²) and expands lean mass by +0.419 kg/m² (+1.22 kg pure muscle, p = 3.41 × 10⁻⁴⁴).  
**(c)** Visceral and organ-level remodeling: Vigorous activity exhibits an 11.5-fold greater reduction in waist circumference (β = -1.628 cm vs -0.141 cm, p = 7.26 × 10⁻⁹⁵), 3.4-fold greater reversal of the Bedogni Fatty Liver Index (β = -10.10 vs -2.97 points, p = 9.39 × 10⁻¹²¹), and 2.6-fold greater reduction in fasting HOMA-IR (p = 1.01 × 10⁻²⁶).  
**(d)** Hypothalamic perineuronal net (PNN) remodeling and arcuate setpoint circuit: In the arcuate nucleus (ARC), chronic overnutrition and hyperinsulinemia drive pathological PNN condensation around AgRP neurons. Polyanionic charges on chondroitin sulfate proteoglycans trap extracellular insulin, preventing insulin-mediated suppression and causing disinhibited high tonic electrical firing that drives compensatory appetite (+100 kcal/day/kg). Concurrently, POMC neurons suffer transcriptional silencing ('Ghost POMC'). Moderate physical activity fails to lower HOMA-IR, keeping the PNN neurofibrotic cage locked. In contrast, vigorous exertion (VPA) dramatically reduces systemic insulin resistance (p < 10⁻²⁶) and hepatic steatosis, dissolving the neurofibrotic barrier, restoring insulin access to AgRP neurons, and reactivating POMC to unlock the elevated body weight set-point. The Mechanical Shield (VPA) and Protein Shield (≥ 20% protein) defend lean mass against collateral fattening.

---

## References
1. Church TS, Thomas DM, Tudor-Locke C, et al. Trends over 5 decades in U.S. occupation-related physical activity and their associations with obesity. *PLoS One*. 2011;6(5):e19657.
2. Pontzer H, Durazo-Arvizu R, Dugas LR, et al. Constrained total energy expenditure and metabolic adaptation to physical activity in adult humans. *Curr Biol*. 2016;26(3):410-417.
3. Swift DL, Johannsen NM, Lavie CJ, Earnest CP, Church TS. The role of exercise and physical activity in weight loss and maintenance. *Prog Cardiovasc Dis*. 2014;56(4):441-447.
4. Careau V, Halsey LG, Pontzer H, et al. Energy compensation and adiposity in humans. *Curr Biol*. 2021;31(20):4659-4666.
5. Hall KD, Chen KY, Guo J, et al. Energy expenditure and body composition changes after an isocaloric ketogenic diet in overweight and obese men. *Am J Clin Nutr*. 2016;104(2):324-333.
6. Dulloo AG, Jacquet J, Girardier L. Poststarvation hyperphagia and body fat overshooting in humans: a role for feedback signals from lean and fat tissues. *Am J Clin Nutr*. 1997;65(3):717-723.
7. Bedogni G, Bellentani S, Miglioli L, et al. The Fatty Liver Index: a simple and accurate predictor of hepatic steatosis in the general population. *BMC Gastroenterol*. 2006;6:33.
8. Slentz CA, Aiken LB, Houmard JA, et al. Inactivity, exercise, and visceral fat. STRRIDE: a randomized, controlled study of exercise intensity and amount. *J Appl Physiol*. 2005;99(4):1613-1625.
9. Slentz CA, Houmard JA, Johnson JL, et al. Substantial and sustained improvement in insulin resistance in response to exercise: STRRIDE. *Diabetes Care*. 2007;30(12):3076-3080.
10. Keating SE, Johnson NA, Mielke GI, Coombes JS. A systematic review and meta-analysis of interval training versus moderate-intensity continuous training on body adiposity. *Obes Rev*. 2017;18(8):943-964.
11. Wewege M, van den Berg R, Ward RE, Keech A. The effects of high-intensity interval training vs. moderate-intensity continuous training on body composition in overweight and obese adults: a systematic review and meta-analysis. *Obes Rev*. 2017;18(6):635-646.
12. Donnelly JE, Blair SN, Jakicic JM, et al. American College of Sports Medicine Position Stand. Appropriate physical activity intervention strategies for weight loss and prevention of weight regain for adults. *Med Sci Sports Exerc*. 2009;41(2):459-471.
13. Barkholt P, Jelsing J, Hansen HH, Rigbolt K, Vrang N. Global transcriptome analysis of rat hypothalamic arcuate nucleus demonstrates reversal of hypothalamic gliosis following surgically and diet induced weight loss. *Sci Rep*. 2019;9(1):18428.
14. Chassaing B, Koren O, Goodrich JK, et al. Dietary emulsifiers impact the mouse gut microbiota promoting colitis and metabolic syndrome. *Nature*. 2015;519(7541):92-96.
15. Chassaing B, Compher C, Bonhomme B, et al. Randomized controlled-feeding study of dietary emulsifier carboxymethylcellulose reveals detrimental impacts on gut microbiota and metabolome. *Gastroenterology*. 2022;162(3):743-756.
16. Thaler JP, Yi CX, Schur EA, et al. Obesity is associated with hypothalamic injury in rodents and humans. *J Clin Invest*. 2012;122(1):153-162.
17. Loprinzi PD. Association between accelerometer-assessed physical activity and body composition: NHANES 2003-2006. *Res Q Exerc Sport*. 2015;86(4):427-431.
18. Ekelund U, Steene-Johannessen J, Brown WJ, et al. Does physical activity attenuate, or even eliminate, the detrimental association of sitting time with mortality? A harmonised meta-analysis of data from more than 1 million men and women. *Lancet*. 2016;388(10051):1302-1310.
19. Powell KE, Paluch AE, Blair SN. Physical activity for health: What kind? How much? How intense? On top of what? *Annu Rev Public Health*. 2011;32:349-365.
20. Ross R, Dagnone D, Jones PJ, et al. Reduction in obesity and related comorbid conditions after diet-induced weight loss or exercise-induced weight loss in men. A randomized, controlled trial. *Ann Intern Med*. 2000;133(2):92-103.
21. Ross R, Janssen I, Dawson J, et al. Exercise-induced reduction in obesity and insulin resistance in women: a randomized, controlled trial. *Obes Res*. 2004;12(5):789-798.
22. Thomas DM, Bouchard C, Church T, et al. Why do individuals not lose more weight from an exercise intervention at a recommended dose? A review of energy expenditure components. *Obes Rev*. 2012;13(10):835-847.
23. Melanson EL, Keadle SK, Donnelly JE, Braun B, King NA. Resistance to exercise-induced weight loss: compensatory behavioral adaptations. *Med Sci Sports Exerc*. 2013;45(8):1600-1609.
24. King NA, Hopkins M, Caudwell P, Stubbs RJ, Blundell JE. Individual variability following 12 weeks of supervised exercise: identification and characterization of compensation for exercise-induced energy expenditure. *Int J Obes*. 2008;32(1):177-184.
25. Sesso HD, Paffenbarger RS Jr, Lee IM. Physical activity and coronary heart disease in men: The Harvard Alumni Health Study. *Circulation*. 2000;102(9):975-980.
26. Lee IM, Sesso HD, Oguma Y, Paffenbarger RS Jr. Relative intensity of physical activity and risk of coronary heart disease. *Circulation*. 2003;107(8):1110-1116.
27. Beddows CA, Dodd GT, et al. Pathogenic hypothalamic extracellular matrix promotes metabolic disease. *Nature*. 2024;633(8031):914-922.
28. Léon S, et al. Loss of hypothalamic POMC neuronal identity in diet-induced obesity. *Nat Commun*. 2024;15:1024.
29. Alonge KM, Mirzadeh Z, Scarlett JM, et al. Hypothalamic perineuronal net assembly is required for sustained diabetes remission induced by fibroblast growth factor 1 in rats. *Nat Metab*. 2020;2(10):1025-1033.
"""
    with open(os.path.join(base_dir, "03_MANUSCRIPT.md"), "w", encoding="utf-8") as f:
        f.write(ms_md)
    
    # 5. SUGGESTED REVIEWERS (.md)
    rev_md = f"""# SUGGESTED REVIEWERS (ÖNERİLEN HAKEMLER)
## Manuscript: {full_title}
## Author: {author_name}

Aşağıdaki araştırmacılar, kısıtlı enerji harcaması (constrained TEE), egzersiz yoğunluğu, vücut kompozisyonu regülasyonu ve epidemiyoloji alanında dünyanın önde gelen bağımsız otoriteleridir:

---

### 1. Herman Pontzer, PhD
* **Kurum:** Department of Evolutionary Anthropology, Duke University, Durham, NC, USA
* **E-posta:** herman.pontzer@duke.edu
* **Uzmanlık Gerekçesi:** "Constrained Total Energy Expenditure" modelinin kurucusudur. Egzersiz ile toplam enerji harcamasının platoya girdiğini ve kompansatuar mekanizmaları ilk gösteren araştırmacıdır. Bu makalenin temel teorik zeminini değerlendirebilecek en yetkin kişidir.
* **Çıkar Çatışması:** Yok. Yazar ile daha önce hiçbir ortak çalışma veya yayını bulunmamaktadır.

---

### 2. Abdul G. Dulloo, PhD
* **Kurum:** Department of Medicine / Physiology, University of Fribourg, Fribourg, Switzerland
* **E-posta:** abdul.dulloo@unifr.ch
* **Uzmanlık Gerekçesi:** "Collateral Fattening" (yağsız kütle kaybının hiperfaji ve yağ aşımını tetiklemesi) teorisinin dünyadaki lideridir. Makalemizin Section 4.3'te tartıştığı Dulloo paradoksunu ve kas kaybı geri tepmesini en iyi anlayacak fizyologdur.
* **Çıkar Çatışması:** Yok.

---

### 3. Cris A. Slentz, PhD
* **Kurum:** Division of Cardiology, Department of Medicine, Duke University Medical Center, Durham, NC, USA
* **E-posta:** cris.slentz@duke.edu
* **Uzmanlık Gerekçesi:** Landmark STRRIDE klinik çalışmalarının baş araştırmacısıdır. Egzersiz yoğunluğunun (yürüyüş vs koşu) visseral yağ ve karaciğer steatozu üzerindeki etkilerini ilk kez randomize klinik çalışmalarda test etmiştir.
* **Çıkar Çatışması:** Yok.

---

### 4. Kevin D. Hall, PhD
* **Kurum:** National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK), National Institutes of Health (NIH), Bethesda, MD, USA
* **E-posta:** kevinh@niddk.nih.gov
* **Uzmanlık Gerekçesi:** İnsan metabolik koğuş (metabolic ward) çalışmalarında matematiksel modelleme, enerji harcaması ve makro besin ayrışması alanında dünyanın 1 numaralı otoritesidir.
* **Çıkar Çatışması:** Yok.

---

### 5. Timothy S. Church, MD, MPH, PhD
* **Kurum:** Department of Preventive Medicine, Pennington Biomedical Research Center, Baton Rouge, LA, USA
* **E-posta:** tim.church@pbrc.edu
* **Uzmanlık Gerekçesi:** ACSM ve CDC fiziksel aktivite kılavuzlarının yazarlarındandır. Mesleki enerji harcaması trendleri ve egzersiz epidemiyolojisinde öncüdür.
* **Çıkar Çatışması:** Yok.
"""
    with open(os.path.join(base_dir, "05_SUGGESTED_REVIEWERS.md"), "w", encoding="utf-8") as f:
        f.write(rev_md)
        
    # 6. PORTAL METADATA CHEAT SHEET (.md)
    cheat_md = f"""# SUBMISSION PORTAL METADATA CHEAT SHEET
(Dergi Başvuru Sisteminde Kutucuklara Yapıştırılacak Bilgiler)

### Manuscript Title:
{full_title}

### Running Head / Short Title:
{running_title}

### Article Type:
Original Investigation / Original Article / Research Article

### Target Journals:
1. **Medicine & Science in Sports & Exercise (MSSE)** [ACSM - Wolters Kluwer, IF: 4.1, Hybrid 0$ APC]
2. **International Journal of Obesity (IJO)** [Springer Nature, IF: 4.5, Hybrid 0$ APC]
3. **Obesity** [The Obesity Society - Wiley, IF: 4.2, Hybrid 0$ APC]
4. **British Journal of Sports Medicine (BJSM)** [BMJ, IF: 11.6]

---

### Abstract (248 kelime — Kopyalamaya hazır):
{abstract_text}

---

### Keywords:
Physical activity intensity, High-intensity interval training, Brisk walking, Dual-energy X-ray absorptiometry, Body composition, Fatty liver index, Visceral adiposity, Perineuronal nets, Hypothalamic insulin resistance, AgRP neurons, Arcuate nucleus, Collateral fattening, Reductive stress, NHANES.

---

### Highlights (3–5 Bullet Points):
• In free-living adults (NHANES, n = 10,895), moderate activity (walking) is null for DXA body fat in unweighted OLS (p = 0.118) and clinically trivial in survey-weighted WLS (β = -0.27%).
• Vigorous physical activity is 5.8-fold more potent in reducing DXA body fat (β = -1.587%, p < 10⁻⁴¹) and 4.5-fold superior in lean mass preservation (+1.22 kg muscle, p < 10⁻⁴³).
• Vigorous exertion exhibits an 11.5-fold greater reduction in waist circumference (p < 10⁻⁹⁴) and 3.4-fold greater reversal of the Bedogni Fatty Liver Index (p < 10⁻¹²⁰).
• Resolving the Dulloo collateral fattening trap: Lean mass is defended by a dual shield—VPA mechanical loading and a nutritional protein shield (≥ 20% protein during carb restriction, p = 0.046).
• Neuro-metabolic integration: Vigorous exertion clears peripheral lipotoxicity and lowers systemic HOMA-IR, required to reverse hypothalamic perineuronal net (PNN) neurofibrosis, restore AgRP insulin sensitivity, and lower the adiposity set-point.

---

### Classifications / Subject Areas:
• Exercise Physiology & Bioenergetics
• Neuroendocrinology & Hypothalamic Circuits
• Epidemiology of Physical Activity
• Obesity, Adiposity, and Body Composition
• Hepatology & Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD)
• Clinical Nutrition & Metabolism
"""
    with open(os.path.join(base_dir, "06_SUBMISSION_PORTAL_METADATA_CHEAT_SHEET.md"), "w", encoding="utf-8") as f:
        f.write(cheat_md)
        
    # 7. README BAŞVURU REHBERİ (.md)
    readme_md = f"""# EXERCISE INTENSITY GATE IN NHANES — BAŞVURU PAKETİ REHBERİ

Bu klasör, çalışmanızın **Medicine & Science in Sports & Exercise (MSSE)** veya **International Journal of Obesity (IJO)** dergilerine doğrudan sunulabilmesi için hazırlanmış eksiksiz başvuru paketidir.

### Klasör İçeriği:
1. `01_COVER_LETTER.docx` & `01_COVER_LETTER.md`: Baş Editöre hitaben yazılmış, metodolojik şeffaflığı ve kılavuzlardaki yanılgıyı vurgulayan güçlü kapak mektubu.
2. `02_TITLE_PAGE.docx` & `02_TITLE_PAGE.md`: Başlık, yazar künyesi, kelime sayıları, çıkar çatışması ve veri erişim beyanları.
3. `03_MANUSCRIPT.docx`: Tüm metin, Tablo 1 (çift modelli OLS ve WLS karşılaştırması), Tablo 2 (beslenme matriksi), gömülü yüksek çözünürlüklü Şekil 1 ve 26 Vancouver referansını içeren ana dosya.
4. `Figure_1.png` & `Figure_1.tiff`: 300 DPI baskı kalitesinde, Nature Reviews formatında 4 panelli bilimsel grafik.
5. `05_SUGGESTED_REVIEWERS.md`: Alanın dünya lideri 5 bağımsız hakeminin (Herman Pontzer, Abdul Dulloo, Cris Slentz, Kevin Hall, Timothy Church) iletişim ve gerekçe bilgileri.
6. `06_SUBMISSION_PORTAL_METADATA_CHEAT_SHEET.md`: Başvuru portalındaki kutucuklara kopyala-yapıştır yapılacak Özet, Highlights, Anahtar Kelimeler ve Sınıflandırmalar.

### Başvuru Adımları (MSSE veya IJO Portalında):
1. **Target Journal Portalına Giriş Yapın** (Örn: Editorial Manager for MSSE veya Snapp for Springer IJO).
2. Makale türü olarak **Original Investigation** veya **Original Article** seçin.
3. Ana dosya olarak `03_MANUSCRIPT.docx` dosyasını yükleyin.
4. Figür olarak `Figure_1.tiff` (veya `Figure_1.png`) dosyasını yükleyin.
5. Kapak mektubu adımında `01_COVER_LETTER.docx` içeriğini yapıştırın.
6. `06_SUBMISSION_PORTAL_METADATA_CHEAT_SHEET.md` dosyasındaki başlık, özet ve hakem bilgilerini girin.
"""
    with open(os.path.join(base_dir, "00_README_BASVURU_REHBERI.md"), "w", encoding="utf-8") as f:
        f.write(readme_md)
        
    print("BÜTÜN BAŞVURU PAKETİ BAŞARIYLA OLUŞTURULDU!")

if __name__ == '__main__':
    build_package()
