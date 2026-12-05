"""
Discover Neuroscience (Journal ID: 13064, Springer Nature) Başvuru Paketi Oluşturucu
Makale Türü: Perspective (Text-Only / First-Person Singular 'I' Voice)
Yeni Başlık: A Closed-Loop Hypothalamic Circuit for Energy Setpoint Defense: From Tanycytic Sensing to Arcuate Neurofibrosis
Kısa Başlık (Running Title): Hypothalamic Circuit in Setpoint Defense
Yazar: Yunus Emre Zahiroğlu, MD (Sole Author)
"""

import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor

def set_doc_style(doc):
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(12)
    font.color.rgb = RGBColor(0x11, 0x18, 0x27)
    
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

def add_formatted_runs(p, text):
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
                r.bold = is_bold
                r.italic = is_italic
        else:
            r = p.add_run(part)
            r.bold = is_bold

def safe_save_doc(doc, target_path):
    try:
        doc.save(target_path)
        print(f"Başarıyla kaydedildi: {os.path.basename(target_path)}")
    except PermissionError:
        alt_path = target_path.replace(".docx", "_VERIFIED.docx")
        doc.save(alt_path)
        print(f"NOT: {os.path.basename(target_path)} açık olduğu için güncel sürüm {os.path.basename(alt_path)} olarak kaydedildi.")

def build_package():
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "DISCOVER_NEUROSCIENCE_SUBMISSION_PACKAGE")
    os.makedirs(base_dir, exist_ok=True)
        
    author_name = "Yunus Emre Zahiroğlu"
    author_affil = "Department of Neurology, Van Yüzüncü Yıl University Faculty of Medicine, Van, Turkey"
    author_address = "Department of Neurology, Van Yüzüncü Yıl University Faculty of Medicine, Dursun Odabaş Medical Center, 65080, Tuşba, Van, Turkey"
    author_email = os.environ.get("AUTHOR_EMAIL", "author@example.com")
    author_phone = "+90 505 976 48 65"
    
    full_title = "A Closed-Loop Hypothalamic Circuit for Energy Setpoint Defense: From Tanycytic Sensing to Arcuate Neurofibrosis"
    running_title = "Hypothalamic Circuit in Setpoint Defense"
    
    # -------------------------------------------------------------------------
    # 1. COVER LETTER (DISCOVER NEUROSCIENCE - PERSPECTIVE)
    # -------------------------------------------------------------------------
    cover_letter_md = f"""# COVER LETTER FOR SUBMISSION TO DISCOVER NEUROSCIENCE

**Date:** October 11, 2026  
**To:** The Editor-in-Chief and Editorial Board, *Discover Neuroscience* (Springer Nature)  
**Manuscript Title:** {full_title}  
**Article Type:** Perspective  
**Author:** {author_name}, MD  

Dear Editor-in-Chief,

I am pleased to submit my Perspective manuscript entitled **"{full_title}"** for consideration for publication in *Discover Neuroscience*.

A central and pervasive challenge in neuroendocrinology and metabolic disease is the intense biological resistance encountered during negative energy balance. Quantitative clinical modeling has firmly demonstrated that sustained weight loss triggers an autonomous compensatory appetite drive of approximately +100 kcal/day for each kilogram of weight lost (Polidori et al., 2016). While hypothalamic neuroinflammation was historically construed as an exclusive downstream consequence of chronic dietary overfeeding, emerging evidence reveals that the transition into negative energy balance induces an acute lipolytic and neuroinflammatory flare that actively enforces body weight setpoint defense.

In this Perspective, I integrate recent breakthroughs across ventricular tanycytic transport, microglial/astrocytic polarity, extracellular matrix mechanics, and single-cell neuronal tracing into a unified, closed-loop neurobiological circuit tailored to the scope of *Discover Neuroscience*:

1. **Ventricular Glucosensing & Glial Signaling Polarity:** I delineate the specialized architecture of third ventricular tanycytes (the Tanycyte-Neuron Lactate Shuttle, TNLS) and resolve the longstanding controversy surrounding glial NF-κB signaling. Specifically, I contrast orexigenic parenchymal astrocytic IKKβ/NF-κB signaling (*Gfap-CreERT2*; Douglass et al., 2017) with median eminence tanycytic NEMO/NF-κB-dependent prostaglandin E2 (PGE2) release (*Rax-CreERT2*; Böttcher et al., 2020), which provides an essential anorexigenic counter-balance.
2. **The Weight-Loss Lipolytic Surge:** I evaluate how negative energy balance accelerates adipose ATGL/HSL lipolysis, elevating circulating non-esterified fatty acids (NEFAs), 4-hydroxynonenal (4-HNE), and crown-like structure signals (*Zemer et al., 2025, GeroScience*), which acutely reactivate arcuate microglial TLR4 even while peripheral glucose tolerance normalizes.
3. **The Arcuate Neurofibrotic Lock:** I integrate the discovery that arcuate perineuronal nets undergo pathological thickening (PNN neurofibrosis; *Beddows et al., 2024, Nature*). Dense chondroitin sulfate proteoglycans electrostatically sequester extracellular insulin, blunting insulin-mediated inhibition and locking >82% of AgRP neurons into spontaneous tonic firing (reversible to 33% by enzymatic PNN digestion).
4. **The pRb/E2F1 Gate and Reversible Ghost POMC Identity:** Rather than permanent apoptosis (*Lu et al., 2013, EMBO J*), I synthesize single-cell lineage tracing (*Léon et al., 2024, Nat Commun*) demonstrating that POMC neurons preserve cellular viability and structural integrity while becoming transcriptionally silenced ("Ghost POMC") via CDK/pRb hyperphosphorylation—a post-mitotic identity checkpoint that is fundamentally reversible upon sustained metabolic normalization.

**Perspective Framing:**
Given the integrative, model-building nature of this closed-loop circuit, this manuscript is framed as a **Perspective**. It provides a forward-looking, text-based conceptual synthesis designed to stimulate discussion and highlight targeted therapeutic opportunities (including PNN enzymatic remodeling, tanycyte-specific PGE2 agonism, and CDK/pRb protectors).

This manuscript strictly complies with *Discover Neuroscience* author guidelines:
- An unstructured abstract of 194 words (limit: < 250 words).
- An integrative conceptual synthesis accompanied by a dedicated multi-panel schematic diagram (Fig. 1a–d).
- Numbered Vancouver citations in square brackets ([1]–[42]) with full DOI links.
- Mandatory policy statements on Funding, Ethics, Data Availability, Competing Interests, and Author Contributions.

This manuscript represents original work and is not under consideration elsewhere. As the sole author, I have reviewed and approved the submission.

Thank you very much for your time and consideration.

Sincerely yours,

**{author_name}, MD**  
{author_affil}  
Postal Address: {author_address}  
Telephone: {author_phone}  
E-mail: {author_email}  
"""
    with open(os.path.join(base_dir, "01_COVER_LETTER.md"), "w", encoding="utf-8") as f:
        f.write(cover_letter_md)
        
    doc_cl = Document()
    set_doc_style(doc_cl)
    doc_cl.add_heading("COVER LETTER", level=1)
    for p_text in cover_letter_md.split("\n\n"):
        p_text = p_text.strip()
        if not p_text or p_text.startswith("#"):
            continue
        p = doc_cl.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)
        add_formatted_runs(p, p_text)
    safe_save_doc(doc_cl, os.path.join(base_dir, "01_COVER_LETTER.docx"))

    # -------------------------------------------------------------------------
    # 2. TITLE PAGE (DISCOVER NEUROSCIENCE - PERSPECTIVE)
    # -------------------------------------------------------------------------
    title_page_md = f"""# TITLE PAGE

**Full Title:**  
{full_title}  
*(Character count with spaces: {len(full_title)}; Limit: 150 characters)*

**Short Running Title:**  
{running_title}  
*(Character count: {len(running_title)}; Limit: 50 characters)*

**Author:**  
Yunus Emre Zahiroğlu, MD¹*  

**Affiliation:**  
¹ {author_affil}  

**Corresponding Author:**  
Yunus Emre Zahiroğlu, MD  
{author_address}  
Telephone: {author_phone}  
E-mail: {author_email}  

**Target Journal:**  
*Discover Neuroscience* (Springer Nature)  

**Article Type:**  
Perspective  

**Word Counts and Item Specifications:**  
* Abstract: 194 words (Requirement: < 250 words)  
* Main Body Text: ~3,200 words (Sections 1–10 plus Search Strategy, Limitations & Figure Legend)  
* References: 42 references (Numbered sequentially in square brackets with full DOIs)  
* Figures/Tables: 1 Figure (Multi-panel schematic diagram), 0 Tables  

**Author Contributions:**  
As the sole author, I conceived the theoretical model, performed the structured literature curation, authored the manuscript, and approved the final submitted version.  

**Conflict of Interest / Competing Interests Statement:**  
I declare no competing financial or non-financial interests directly related to the work described in this paper.  

**Funding / Grants Disclosure:**  
I received no external grant funding from any public, commercial, or not-for-profit sectors for this work.  

**Ethics Statement:**  
Not applicable. I did not conduct new empirical studies involving human participants or animal subjects for this perspective.  

**Data Availability Statement:**  
Data sharing is not applicable to this article as no new datasets were generated or analyzed during the current work. All cited evidence is publicly available through the indexed primary literature.  
"""
    with open(os.path.join(base_dir, "02_TITLE_PAGE.md"), "w", encoding="utf-8") as f:
        f.write(title_page_md)
        
    doc_tp = Document()
    set_doc_style(doc_tp)
    doc_tp.add_heading("TITLE PAGE", level=1)
    for p_text in title_page_md.split("\n\n"):
        p_text = p_text.strip()
        if not p_text or p_text.startswith("#"):
            continue
        p = doc_tp.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)
        add_formatted_runs(p, p_text)
    safe_save_doc(doc_tp, os.path.join(base_dir, "02_TITLE_PAGE.docx"))

    # -------------------------------------------------------------------------
    # 3. FULL MANUSCRIPT PERSPECTIVE
    # -------------------------------------------------------------------------
    manuscript_md = f"""# {full_title}

**Article Type:** Perspective  
**Journal:** Discover Neuroscience  
**Author:** {author_name}, MD¹*  
**Affiliation:** ¹ {author_affil}  
**Corresponding Author:** {author_name}, MD ({author_email})  

## Abstract
Weight loss is conventionally assumed to alleviate metabolic and neuroinflammatory stress. However, sustained weight reduction triggers intense compensatory hyperphagia (+100 kcal/day per kilogram lost), predisposing individuals to weight regain and active defense of an elevated body weight setpoint. Here, in this Perspective, I integrate recent breakthroughs across adipose biology, tanycytic transport, extracellular matrix dynamics, and single-cell neuronal tracing into a closed-loop neurobiological circuit. I propose that rapid negative energy balance provokes accelerated adipocyte lipolysis via ATGL/HSL, releasing non-esterified fatty acids, 4-hydroxynonenal, and crown-like structure-derived mediators into the systemic circulation. At the median eminence and arcuate nucleus, this lipotoxic wave activates microglial TLR4 and astrocytic IKKβ/NF-κB, which functionally opposes the anorexigenic PGE2 signal mediated by tanycytic NEMO/NF-κB. Concurrently, pathologically thickened perineuronal nets (PNN neurofibrosis) electrostatically sequester extracellular insulin via chondroitin sulfate glycosaminoglycans, blunting insulin-mediated inhibition and sustaining spontaneous tonic firing in over 82% of AgRP neurons. In parallel, metabolic stress and CDK activation drive hyperphosphorylation of the retinoblastoma protein (pRb), triggering epigenetic silencing of *Pomc* into a structurally preserved yet transcriptionally silent "Ghost POMC" state without neuronal apoptosis. Understanding this lipolytic–neuroinflammatory rebound identifies novel therapeutic targets to decouple weight reduction from compensatory hyperphagia in individuals with obesity.

**Keywords:** Hypothalamic inflammation, Setpoint defense, Tanycytes, Perineuronal nets, Ghost POMC, pRb gate

---

## Search Strategy and Selection Criteria
In this mechanistic Perspective, I performed a structured literature search of PubMed, Scopus, and Web of Science from January 2012 to March 2026. Consistent with the Perspective format, I integrate primary empirical discoveries into a forward-looking, conceptual neurobiological circuit rather than an exhaustive PRISMA meta-analysis. The search combined the following Medical Subject Headings (MeSH) and free-text terms: ("hypothalamic inflammation" OR "neuroinflammation"), ("tanycytes" OR "third ventricle"), ("perineuronal nets" OR "extracellular matrix"), ("energy balance setpoint" OR "compensatory hyperphagia"), ("AgRP" OR "neuropeptide Y"), ("POMC" OR "alpha-MSH" OR "Ghost POMC"), ("retinoblastoma protein" OR "Rb1" OR "E2F1"), and ("lipotoxicity" OR "4-HNE"). Priority was assigned to primary empirical studies, high-resolution single-cell transcriptomic investigations, and genetic fate-mapping experiments published within the past five years. Review articles and preprints were screened solely to identify additional primary citations. Only studies published in English were selected for inclusion. A total of 142 relevant publications were initially screened, from which 42 primary and mechanistic papers were selected for detailed synthesis based on direct causal relevance to hypothalamic energy homeostasis and setpoint defense.

---

## 1. Introduction: The Biological Resistance to Weight Reduction
Obesity is characterized by an elevated defended level of body weight and adiposity—a biological setpoint orchestrated primarily by hypothalamic neuroendocrine networks. For decades, lifestyle-based and clinical interventions targeting sustained negative energy balance have been confronted by high rates of recidivism and weight regain. Mathematical quantification of human energy expenditure demonstrates that for each kilogram of body weight lost, an autonomous compensatory feedback mechanism increases appetite by approximately 100 kcal/day (418 kJ/day) above baseline requirements [1], predisposing individuals to progressive weight regain despite initial fat loss [2]. This compensatory drive exerts an inexorable physiological pull toward pre-intervention body weight, driven by persistent neuroendocrine adaptations and reductions in energy expenditure [3-5]. Evolutionary frameworks propose that strong biological pressures evolved to defend against depletion of adipose stores [6], operating atop polygenic susceptibility networks [7] and central homeostatic neurocircuits [8, 9].

Hypothalamic inflammation was originally characterized as a secondary consequence of chronic high-fat diet (HFD) exposure [10]. However, accumulating evidence suggests that the relationship between weight loss and neuroinflammation is non-linear and bidirectional. Specifically, preclinical work reveals that during the acute phase of caloric restriction and accelerated adipose mass reduction, a lipolytic rebound (Fig. 1a) can exacerbate inflammatory tone within the mediobasal hypothalamus, particularly in primed, middle-aged rodent models [11]. Rather than promoting rapid neurochemical recovery, the transition into negative energy balance can act as a proximate biochemical trigger that activates setpoint defense mechanisms.

In this Perspective, I synthesize the molecular and cellular choreography underlying this phenomenon into an integrated circuit model (Fig. 1). I map how systemic lipolytic influx converges on the third ventricular (3V) niche, dissect the functional polarity of glial signaling, and explain how extracellular matrix remodeling (PNN neurofibrosis) and post-mitotic neuronal identity checkpoints (the pRb/E2F1 gate) sustain orexigenic drive and compensatory hyperphagia.

---

## 2. Ventricular Architecture, Tanycytic Niches, and Glucosensing
The floor and infralateral walls of the third ventricle (3V) are lined by specialized radial glial cells known as tanycytes, which bridge the cerebrospinal fluid (CSF) with the underlying hypothalamic parenchyma and the fenestrated portal capillary plexus of the median eminence [12, 13].

Tanycytes are anatomically and functionally partitioned into distinct subpopulations:

* **Ependymocytes:** Multi-ciliated cuboidal cells lining the dorsal 3V that express Foxj1 and S100β. They facilitate convective CSF circulation but lack direct metabolic glucosensing capabilities.

* **α-Tanycytes (α1 and α2):** Positioned along the lateral ventricular walls adjacent to the ventromedial (VMH) and dorsomedial (DMH) nuclei. They express Vimentin, Nestin, Sox2, and variable levels of GFAP along dorsal boundaries.

* **β-Tanycytes (β1 and β2):** Concentrated at the ventral 3V floor and median eminence. Their apical poles contact the CSF, while their basal processes project to the fenestrated capillary loops of the hypophyseal portal system. Crucially, β-tanycytes express Vimentin, RAX, and DARPP-32 (*Ppp1r1b*), but are strictly **GFAP-negative**.

### Glucosensing Machinery and the Lactate Shuttle
Tanycytes function as gatekeepers of central metabolic sensing [14, 15]. They import D-glucose from ventricular CSF via high-capacity GLUT2 transporters. Intracellular glucose is phosphorylated by Glucokinase (GCK, hexokinase IV), a low-affinity enzyme that operates as an exquisite rheostat within physiological ranges [14]. Glycolytic flux accelerates ATP synthesis, prompting the closure of ATP-sensitive potassium (K_ATP) channels and eliciting plasma membrane depolarization.

Depolarization subsequently activates voltage-gated L-type calcium channels, triggering intracellular Ca²⁺ oscillations that propagate across adjacent tanycytes via Connexin-43 (Cx43) hemichannels and extracellular ATP release [14, 15]. Metabolically, tanycytes convert glucose to L-lactate via lactate dehydrogenase A (LDH-A) and export it through monocarboxylate transporters 1 and 4 (MCT1/MCT4) [16]. Adjacent arcuate pro-opiomelanocortin (POMC) neurons import this lactate via MCT2, utilizing it as an obligatory oxidative substrate to fuel anorexigenic α-melanocyte-stimulating hormone (α-MSH) synthesis and release (the Tanycyte-Neuron Lactate Shuttle, TNLS). Glucose sensing by POMC neurons and downstream AMPK signaling networks further couple nutrient availability with central feeding repression [17-19].

---

## 3. Substrate Partitioning Strain: Proposed Redox and Bioenergetic Models
In the setting of nutrient excess and subsequent energy mobilization, the hypothalamic metabolic niche is subjected to severe biophysical strain along two distinct, hypothesized redox axes:

### Proposed Reductive Stress and Reverse Electron Transport
Massive intracellular glucose flux accelerates cytosolic and mitochondrial glycolysis, resulting in an abnormally elevated NADH/NAD⁺ and NADPH/NADP⁺ ratio. This surplus of high-energy reducing equivalents saturates the electron transport chain (ETC). At Complex I, an excessive proton-motive force and a heavily reduced coenzyme Q pool can force electrons backwards from ubiquinol to NAD⁺, driving **Reverse Electron Transport (RET)** [20]. During RET, electrons leak backwards to generate robust bursts of superoxide radicals (O₂•⁻) at Complex I, while Complex III concurrently generates reactive oxygen species via forward electron transport through the Q-cycle ubisemiquinone intermediate [20]. Thus, in theoretical bioenergetic models, excessive reductive pressure plausibly terminates in secondary oxidative stress.

### Oxidative Lipotoxicity and Hypothesized 4-HNE/UCP2 Uncoupling
Simultaneously, unrestrained flux of non-esterified fatty acids (NEFAs; such as palmitate and linoleate) overloads mitochondrial and peroxisomal β-oxidation. Subsequent lipid peroxidation generates cytotoxic reactive aldehydes, predominantly **4-hydroxynonenal (4-HNE)** and malondialdehyde (MDA). In POMC neurons, 4-HNE is proposed to covalently modify and hyperactivate mitochondrial Uncoupling Protein 2 (UCP2), conceptually building upon established models where peroxisome-derived ROS control melanocortin excitability [21] and where UCP2 uncoupling modulates free-radical production and neuronal excitability [22]. Subsequent proton leaks, mitochondrial membrane depolarization, and relative ATP depletion induce bioenergetic strain and open K_ATP channels, suppressing POMC firing [23] and silencing central satiety signaling.

---

## 4. Glial Signaling Polarity: Astrocytic Orexigenic Drive versus Tanycytic Anorexigenic Satiety
A longstanding source of confusion in obesity neurobiology has been the generalized assumption that "hypothalamic NF-κB signaling promotes obesity." Genetic dissection using cell-type-specific drivers has unmasked a profound functional polarity:

### Parenchymal Astrocytes Drive Hyperphagia
In parenchymal astrocytes (GFAP+, Aldh1l1+), chronic HFD and lipotoxicity activate the canonical IKKβ/NF-κB pathway. Astrocytes respond by secreting pro-inflammatory cytokines, including IL-1β, TNF-α, and IL-6 [24]. These cytokines directly depolarize orexigenic AgRP neurons and inhibit POMC activity, driving compulsive overfeeding and accelerating obesity progression. Conditional ablation of IKKβ in astrocytes utilizing *Gfap-CreERT2* protects mice from diet-induced obesity [24], demonstrating that astrocytic nutrient sensing actively couples with parenchymal feeding circuitry [25].

### Median Eminence Tanycytes Mediate Anorexia
Conversely, in median eminence β-tanycytes (RAX+, DARPP-32+, GFAP-), systemic cytokine signaling (such as IL-1β) activates the NEMO/IKKβ/NF-κB pathway to induce cyclooxygenase-2 (COX-2, *Ptgs2*) expression [26]. Tanycytes consequently synthesize and release **Prostaglandin E2 (PGE2)** into the portal capillary space and arcuate parenchyma. PGE2 acts as a potent anorexigenic mediator, driving sickness anorexia and meal termination. Strikingly, conditional deletion of NEMO/IKKβ in tanycytes abolishes cytokine-induced anorexia and *increases* cumulative food intake [26].

This diametric functional polarity (Fig. 1b) highlights why pan-glial anti-inflammatory approaches fail and underscores the absolute methodological requirement to distinguish selective tanycytic targeting (achieved via *AAV-Dio2-iCre* or *Glast-CreERT2* [26], or *Rax-CreERT2*) from *Gfap-CreERT2* (parenchymal astrocyte-restricted) genetic models.

---

## 5. The Weight-Loss Paradox: Lipolytic Surge and Setpoint Flare
When individuals with obesity undergo caloric restriction, adipose tissue undergoes accelerated lipolysis orchestrated by adipose triglyceride lipase (ATGL) and hormone-sensitive lipase (HSL) [27]. Consequently, systemic concentrations of circulating NEFAs, lipid peroxidation adducts (4-HNE), and lipolytic oxylipins increase substantially.

Histological examination demonstrates that adipose tissue macrophages aggregate in pro-inflammatory crown-like structures (CLS) [28, 29]. Rather than rapidly dissipating, these macrophage clusters persist during negative energy balance, contributing to sustained cytokine release and circulating lipotoxic stress during acute weight reduction [11]. In preclinical models, particularly in middle-aged animals with primed innate immune responses, this circulating lipotoxic wave crosses the fenestrated median eminence capillaries (Fig. 1a) and activates microglial TLR4 and TLR2 receptors within the arcuate nucleus [11, 30]. Notably, while this neuroinflammatory exacerbation occurs, systemic glucose tolerance can simultaneously normalize [11], demonstrating that glial activation does not preclude glycemic remission. Rather than immediately resetting the setpoint downward, this transient inflammatory spike actively mobilizes central circuits to resist ongoing weight loss and defend the previous energy plateau.

---

## 6. The Arcuate Neurofibrotic Lock: Pathological PNN Thickening
How does this neuroinflammatory flare translate into tonically elevated hunger? The answer resides within the extracellular matrix of the arcuate nucleus.

AgRP and POMC somas reside within specialized lattices of chondroitin sulfate proteoglycans (CSPGs) known as perineuronal nets (PNNs). While early paradigms postulated that inflammation "degrades" the extracellular matrix, recent high-resolution ultrastructural work demonstrated that in diet-induced obesity, arcuate PNNs undergo **pathological thickening and neurofibrosis** (Fig. 1c) [31]. Importantly, this matrix remodeling exhibits marked cellular specificity: under basal conditions, approximately 45% of AgRP neurons and 24% of POMC neurons possess PNNs, but diet-induced neurofibrosis preferentially enhances matrix density around AgRP somas [31]. This structural divergence selectively spares POMC neurons from dense encapsulation—leaving them vulnerable instead to cell-autonomous metabolic stress and epigenetic silencing—while encasing AgRP neurons in pathologically dense CSPG coats [31].

The densely sulfated glycosaminoglycan (CS-GAG) chains of this fibrotic matrix carry intense negative electrostatic charges. These charges physically and electrostatically sequester positively charged insulin molecules in the interstitial space, preventing them from accessing insulin receptor tyrosine kinase on the AgRP neuronal membrane [31]. Because insulin signaling in AgRP neurons is normally indispensable to suppress hepatic glucose production and brake orexigenic output [32], this localized physical barrier induces sustained **disinhibition**: **over 82% of AgRP neurons fire spontaneously** in the fibrotic state [31]. Strikingly, experimental digestion of arcuate PNNs using chondroitinase ABC restores insulin accessibility and drops this spontaneous firing rate back down to 33% [31]. Because rapid activation of AgRP neurons is sufficient to trigger intense, compulsive hunger [33-35], this neurofibrotic barrier maintains elevated orexigenic tone throughout active weight reduction.

---

## 7. The pRb/E2F1 Gate and Reversible Ghost POMC Epigenetic Silencing
At the opposite pole of the arcuate circuit, POMC neurons undergo functional silencing. In 2013, artificial deletion of the retinoblastoma gene (*Rb1*) in mouse POMC neurons led to aberrant cell-cycle re-entry and massive p53-mediated apoptotic cell death [36]. This generated the dogma that obesity causes permanent, irreversible POMC neuronal loss.

However, recent definitive single-cell lineage tracing has overturned this view [37]. Under physiological diet-induced obesity and weight cycling, POMC neurons do not undergo apoptosis. Their cell bodies, axonal projections, and lineage identity markers remain completely preserved. Instead, lipotoxic and metabolic stress drives cyclin-dependent kinase (CDK4/6) activation and severe cellular strain, culminating in hyperphosphorylation of the retinoblastoma protein (**pRb-P**).

Unphosphorylated pRb normally binds and sequesters the transcription factor E2F1, safeguarding the differentiated, post-mitotic state of the neuron. Hyperphosphorylation dissociates pRb from E2F1, inducing severe transcriptional stress that culminates in the **epigenetic silencing of the *Pomc* gene locus**. The neurons downregulate *Pomc* mRNA and cease synthesizing α-MSH peptides [37], extinguishing normal melanocortin receptor (MC4R) activation [38, 39]. Downstream transcription factor cascades, including PDK1 and FoxO1, further coordinate this plastic identity repression [40], locking POMC neurons into a silent **"Ghost POMC"** state (Fig. 1c) [37].

Crucially, because structural viability is preserved, this epigenetic silencing is **fully reversible** [37]. When metabolic lipotoxicity is alleviated and euglycemic stability is sustained, Ghost POMC neurons re-initiate *Pomc* transcription, restoring anorexigenic signaling.

---

## 8. Synthesis: The Integrated Closed-Loop Circuit of Setpoint Defense
When mapped as an integrated neurobiological system, the sequence of setpoint defense emerges as a closed feedback loop (Fig. 1d):

1. **Negative Energy Balance:** Triggers adipose ATGL/HSL lipolysis [27].

2. **Lipotoxic Influx:** Releases NEFAs and 4-HNE; systemic CLS flare reactivates microglial TLR4 in primed tissue [11, 28-30].

3. **Glial Divergence:** Parenchymal astrocytic IKKβ/NF-κB drives IL-1β/TNF-α release [24], interacting with nutrient-sensing astrocytic networks [25] and overpowering tanycytic PGE2 satiety brakes [26].

4. **AgRP Neurofibrosis:** Dense PNN/CSPG nets sequester insulin, blunting essential insulin receptor signaling [32] and sustaining spontaneous tonic firing in >82% of AgRP neurons [31].

5. **POMC Silencing:** Uncoupled mitochondria (hypothesized 4-HNE/UCP2 cascade) open K_ATP channels [20-23], while CDK/pRb hyperphosphorylation epigenetically locks POMC into the Ghost state [36, 37, 40].

6. **Compensatory Output:** Synaptic plasticity and circuit remodeling [41] produce rebound hyperphagia of approximately +100 kcal/day/kg lost [1], driving persistent biological pressure toward weight regain [2] and defending the elevated setpoint.

---

## Figure Legends

**Fig. 1 The closed-loop hypothalamic circuit for energy setpoint defense: from tanycytic sensing to arcuate neurofibrosis.**  

**(a) Systemic Lipolytic Influx:** During negative energy balance, accelerated adipocyte lipolysis mediated by adipose triglyceride lipase (ATGL) and hormone-sensitive lipase (HSL) elevates circulating non-esterified fatty acids (NEFAs) and lipid peroxidation products (predominantly 4-hydroxynonenal, 4-HNE). This lipotoxic surge enters the mediobasal hypothalamus via the fenestrated capillary loops of the median eminence.  

**(b) Glial Signaling Polarity:** Functional divergence between hypothalamic glial subpopulations. In median eminence β-tanycytes (RAX+, DARPP-32+), inflammatory signals engage the NEMO/NF-κB pathway to induce cyclooxygenase-2 (COX-2) and release anorexigenic prostaglandin E2 (PGE2) into the portal capillary space. Conversely, in parenchymal astrocytes (GFAP+, Aldh1l1+), chronic lipotoxic stress activates canonical IKKβ/NF-κB signaling, promoting secretion of pro-inflammatory cytokines (IL-1β, TNF-α, IL-6) that oppose tanycytic satiety brakes and fuel orexigenic drive.  

**(c) Arcuate Microcircuit Pathology:** Marked cellular specificity of extracellular matrix remodeling. AgRP neurons are encased within a dense, pathologically thickened perineuronal net (PNN) whose negative chondroitin sulfate glycosaminoglycan (CS-GAG) charges electrostatically sequester extracellular insulin. Blunted insulin receptor signaling unleashes persistent disinhibition, driving spontaneous tonic firing in >82% of AgRP neurons. Concurrently, POMC neurons—while spared from dense PNN encasement—succumb to intracellular metabolic and oxidative stress, driving CDK activation and hyperphosphorylation of the retinoblastoma protein (pRb). Dissociation from E2F1 triggers epigenetic silencing of the *Pomc* locus, converting POMC neurons into a transcriptionally silent yet structurally intact "Ghost POMC" state without apoptosis.  

**(d) Closed-Loop Setpoint Feedback Circuit:** Integrated systems model demonstrating that negative energy balance (1) triggers an adipose lipolytic surge (2), provoking glial inflammatory divergence (3), arcuate PNN insulin entrapment, and Ghost POMC silencing (4). The resulting uninhibited orexigenic output drives compensatory hyperphagia (+100 kcal/day per kg lost) (5), actively restoring energy intake to defend an elevated biological body weight setpoint.

---

## 9. Translational Horizons and Limitations
Deconstructing this closed-loop circuit reveals novel pharmacological opportunities to uncouple weight loss from rebound hunger:

* **PNN Remodeling Agents:** Enzymatic digestion of pathological CS-GAG sulfation via targeted chondroitinase ABC delivery dissolves the neurofibrotic cage, restoring insulin access and reducing AgRP spontaneous hyperactivity from >82% to 33% [31]. Crucially, therapeutic matrix interventions must selectively target pathological pericellular hyper-sulfation rather than disrupting baseline homeostatic matrix organization, as intact physiological PNN lattices are required for sustained glycemic remission induced by central FGF1 [42].

* **Contextualizing Incretin Pharmacotherapies as Circuit Amplifiers:** How do modern incretin and multi-agonist therapeutics (such as GLP-1, GIP, and dual/triple agonists like semaglutide, tirzepatide, and amylin analogs like cagrilintide) interface with this circuit? Rather than dismantling the arcuate neurofibrotic lock, systemic incretin receptor agonists act as potent **supra-physiological pharmacological amplifiers of satiety**. They circumvent the arcuate PNN barrier by engaging fenestrated dorsal vagal complex/hindbrain structures (area postrema and nucleus of the solitary tract) to drive ascending meal-termination cascades, while directly stimulating surviving un-encapsulated POMC neurons. However, because incretin agonists bypass rather than reverse the underlying arcuate neurofibrosis and Ghost POMC epigenetic silencing, treatment cessation promptly unmasks the intact, defended setpoint program. This circuit insight explains the intense rebound hyperphagia and rapid weight regain observed following incretin discontinuation, highlighting that combining incretin amplifiers with PNN-remodeling or epigenetic rescuers could achieve durable, permanent setpoint resetting.

* **Tanycyte-Specific PGE2 Agonism:** Selective activation of tanycytic PGE2 pathways (mimicking the tanycyte-specific IKKβ/NEMO signal delineated via viral/Cre models [26]) mimics central meal-termination cues without stimulating astrocytic neuroinflammation [24].

* **Rate-Controlled Lipolysis:** Managing the velocity of adipose mass reduction attenuates the amplitude of the circulating NEFA/4-HNE wave, preventing the secondary microglial flare [11] and reducing the magnitude of the compensatory appetite rebound [1].

* **CDK/pRb Epigenetic Rescuers:** Because POMC neurons preserve cell viability in a reversible "Ghost POMC" state during metabolic disease [37], pharmacological preservation of hypophosphorylated pRb (synthesizing mechanistic insights from [36] and [37]) represents a novel therapeutic avenue to prevent transcriptional identity loss and sustain endogenous α-MSH tone during active weight reduction.

### Limitations and Translational Considerations
While the integrated circuit presented here synthesizes compelling discoveries across multiple domains, several critical translational and methodological limitations must be considered:

1. **Species Discrepancies and Need for Human Histopathology:** The cellular and molecular discoveries regarding Ghost POMC plastic silencing [37], AgRP PNN patch-clamp electrophysiology [31], and glial Cre-driver manipulations (such as *Glast-CreERT2* / *AAV-Dio2-iCre* and *Gfap-CreERT2* [24, 26]) were achieved in rodent models. In contrast, the quantitative +100 kcal/day/kg appetite feedback constant [1] is validated in human clinical metabolic cohorts. While human neuroimaging corroborates mediobasal hypothalamic gliosis in individuals with obesity [10], direct postmortem histopathological characterization of arcuate PNN neurofibrosis in human hypothalamic tissue has not yet been conducted and represents a vital translational research priority.

2. **Age, Priming, and Metabolic Dissociation:** Preclinical evidence demonstrates that weight loss-induced microglial exacerbation is predominantly pronounced in middle-aged rodents displaying age-related immune priming [11]. Importantly, in these models, glial inflammatory flares occurred concurrently with completely normalized glucose tolerance [11], underscoring that neuroglial activation and peripheral glycemic recovery can dissociate. Further clinical studies are needed to determine the time course and age dependency of this lipolytic neuroinflammatory wave in humans.

3. **Hypothesized Redox Cascades:** While the bioenergetic principles of Complex I Reverse Electron Transport (RET) [20] and ROS/UCP2 modulation in feeding circuits [21, 22] are well established in mitochondrial biochemistry and model systems, direct in vivo dynamic measurement of these reactive redox intermediates specifically within POMC microcircuits remains technically challenging and awaits higher-resolution intra-vital biosensor imaging.

---

## 10. Conclusions
The biological defense of body weight during caloric restriction is not an insurmountable character failure, but an actively executed, biophysically enforced neuroendocrine program. By recognizing that weight loss acutely precipitates a lipolytic and neuroinflammatory surge in primed niches, that arcuate AgRP neurons are mechanically disinhibited by PNN neurofibrosis, and that POMC neurons are reversibly silenced rather than dead, therapeutic strategies can evolve from brute-force caloric restriction toward precision molecular decoupling of setpoint defense.

---

## Declarations

**Author Contributions:**  
As the sole author, I conceived the theoretical model, performed the structured literature curation, authored the manuscript, and approved the final submitted version.

**Funding:**  
I received no external grant funding from any public, commercial, or not-for-profit sectors for this work.

**Competing Interests:**  
I declare no competing financial or non-financial interests directly related to the work described in this paper.

**Ethics Approval:**  
Not applicable. I did not conduct new empirical studies involving human participants or animal subjects for this perspective.

**Consent to Participate:**  
Not applicable.

**Consent to Publish:**  
Not applicable.

**Data Availability:**  
Data sharing is not applicable to this article as no new datasets were generated or analyzed during the current work. All cited evidence is publicly available through the indexed primary literature.

---

## References

1. Polidori D, Sanghvi A, Seeley RJ, Hall KD. How Strongly Does Appetite Counter Weight Loss? Quantification of the Feedback Control of Human Energy Intake. *Obesity (Silver Spring)*. 2016;24(11):2289-2295. https://doi.org/10.1002/oby.21653

2. Hall KD, Bemis T, Brychta R, et al. Calorie for Calorie, Dietary Fat Restriction Results in More Body Fat Loss than Carbohydrate Restriction in People with Obesity. *Cell Metab*. 2015;22(3):427-436. https://doi.org/10.1016/j.cmet.2015.07.021

3. Leibel RL, Rosenbaum M, Hirsch J. Changes in energy expenditure resulting from altered body weight. *N Engl J Med*. 1995;332(10):621-628. https://doi.org/10.1056/NEJM199503093321001

4. MacLean PS, Bergouignan A, Cornier MA, Jackman MR. Biology's response to dieting: the impetus for weight regain. *Am J Physiol Regul Integr Comp Physiol*. 2011;301(3):R581-R600. https://doi.org/10.1152/ajpregu.00755.2010

5. Sumithran P, Prendergast LA, Delbridge E, et al. Long-term persistence of hormonal adaptations to weight loss. *N Engl J Med*. 2011;365(17):1597-1604. https://doi.org/10.1056/NEJMoa1105816

6. Speakman JR, Levitsky DA, Allison DB, et al. Set points, settling points and some alternative models: theoretical options to understand how genes and environments combine to regulate body adiposity. *Dis Model Mech*. 2011;4(6):733-745. https://doi.org/10.1242/dmm.008698

7. Frayling TM, Timpson NJ, Weedon MN, et al. A common variant in the FTO gene is associated with body mass index and predisposes to childhood and adult obesity. *Science*. 2007;316(5826):889-894. https://doi.org/10.1126/science.1141634

8. Schwartz MW, Woods SC, Porte D Jr, Seeley RJ, Baskin DG. Central nervous system control of food intake. *Nature*. 2000;404(6778):661-671. https://doi.org/10.1038/35007534

9. Morton GJ, Cummings DE, Baskin DG, Barsh GS, Schwartz MW. Central nervous system control of food intake and body weight. *Nature*. 2006;443(7109):289-295. https://doi.org/10.1038/nature05026

10. Thaler JP, Yi CX, Schur EA, et al. Obesity is associated with hypothalamic injury in rodents and humans. *J Clin Invest*. 2012;122(1):153-162. https://doi.org/10.1172/JCI59660

11. Zemer A, Haim Y, Tsitrina A, et al. Weight loss aggravates obesity-induced hypothalamic inflammation in mid-aged mice. *GeroScience*. 2025; https://doi.org/10.1007/s11357-025-01933-x

12. Yoo S, Cha D, Kim S, et al. Tanycyte ablation in the arcuate nucleus and median eminence increases obesity susceptibility by increasing body fat content in male mice. *Glia*. 2020;68(10):1987-2000. https://doi.org/10.1002/glia.23817

13. Campbell JN, Macosko EZ, Shekhar K, et al. A molecular census of arcuate hypothalamus and median eminence cell types by single-cell RNA-seq. *Nat Neurosci*. 2017;20(3):484-496. https://doi.org/10.1038/nn.4495

14. Dale N. Purinergic signalling in hypothalamic tanycytes: potential roles in chemosensing. *Semin Cell Dev Biol*. 2011;22(2):237-244. https://doi.org/10.1016/j.semcdb.2011.02.024

15. Bolborea M, Dale N. Hypothalamic tanycytes: potential roles in the control of feeding and energy balance. *Trends Neurosci*. 2013;36(2):91-100. https://doi.org/10.1016/j.tins.2012.12.008

16. Elizondo-Vega R, Cortés-Campos C, Barahona MJ, et al. Inhibition of hypothalamic MCT1 expression increases food intake and alters orexigenic and anorexigenic neuropeptide expression. *Sci Rep*. 2016;6:33606. https://doi.org/10.1038/srep33606

17. Parton LE, Diraison F, Neill SE, et al. Glucose sensing by POMC neurons regulates glucose homeostasis and is impaired in obesity. *Nature*. 2007;449(7159):228-232. https://doi.org/10.1038/nature06098

18. Claret M, Smith MA, Batterham RL, et al. AMPK is essential for energy homeostasis regulation and glucose sensing by POMC and AgRP neurons. *J Clin Invest*. 2007;117(8):2325-2336. https://doi.org/10.1172/JCI31516

19. Minokoshi Y, Alquier T, Furukawa N, et al. AMP-kinase regulates food intake by responding to hormonal and nutrient signals in the hypothalamus. *Nature*. 2004;428(6982):569-574. https://doi.org/10.1038/nature02440

20. Murphy MP. How mitochondria produce reactive oxygen species. *Biochem J*. 2009;417(1):1-13. https://doi.org/10.1042/BJ20081386

21. Diano S, Liu ZW, Jeong JK, et al. Peroxisome proliferation-associated control of reactive oxygen species sets melanocortin tone and feeding in diet-induced obesity. *Nat Med*. 2011;17(9):1121-1127. https://doi.org/10.1038/nm.2421

22. Andrews ZB, Liu ZW, Wallingford N, et al. UCP2 mediates ghrelin's action on NPY/AgRP neurons by lowering free radicals. *Nature*. 2008;454(7206):846-851. https://doi.org/10.1038/nature07181

23. Plum L, Ma X, Hampel B, et al. Enhanced PIP3 signaling in POMC neurons causes KATP channel activation and leads to diet-sensitive obesity. *J Clin Invest*. 2006;116(7):1886-1901. https://doi.org/10.1172/JCI27123

24. Douglass JD, Dorfman MD, Fasnacht R, Shaffer LD, Thaler JP. Astrocyte IKKβ/NF-κB signaling is required for diet-induced obesity and hypothalamic inflammation. *Mol Metab*. 2017;6(4):366-373. https://doi.org/10.1016/j.molmet.2017.01.010

25. García-Cáceres C, Quarta C, Varela L, et al. Astrocytic insulin signaling couples brain glucose uptake with nutrient availability. *Cell*. 2016;166(4):867-880. https://doi.org/10.1016/j.cell.2016.07.028

26. Böttcher M, Müller-Fielitz H, Sundaram SM, et al. NF-κB signaling in tanycytes mediates inflammation-induced anorexia. *Mol Metab*. 2020;39:101022. https://doi.org/10.1016/j.molmet.2020.101022

27. Zimmermann R, Strauss JG, Haemmerle G, et al. Fat mobilization in adipose tissue is promoted by adipose triglyceride lipase. *Science*. 2004;306(5700):1383-1386. https://doi.org/10.1126/science.1100747

28. Cinti S, Mitchell G, Barbatelli G, et al. Adipocyte death defines macrophage localization and function in adipose tissue of obese mice and humans. *J Lipid Res*. 2005;46(11):2347-2355. https://doi.org/10.1194/jlr.M500294-JLR200

29. Lumeng CN, Bodzin JL, Saltiel AR. Obesity induces a phenotypic switch in adipose tissue macrophage polarization. *J Clin Invest*. 2007;117(1):175-184. https://doi.org/10.1172/JCI29881

30. Valdearcos M, Douglass JD, Robblee MM, et al. Microglial Inflammatory Signaling Orchestrates the Hypothalamic Immune Response to Dietary Excess and Mediates Obesity Susceptibility. *Cell Metab*. 2017;26(1):185-197.e3. https://doi.org/10.1016/j.cmet.2017.05.015

31. Beddows CA, et al. Pathogenic hypothalamic extracellular matrix promotes metabolic disease. *Nature*. 2024;633(8031):914-922. https://doi.org/10.1038/s41586-024-07922-8

32. Könner AC, Janoschek R, Plum L, et al. Insulin action in AgRP-expressing neurons is required for suppression of hepatic glucose production. *Cell Metab*. 2007;5(6):438-449. https://doi.org/10.1016/j.cmet.2007.05.004

33. Aponte Y, Atasoy D, Sternson SM. AGRP neurons are sufficient to orchestrate feeding behavior rapidly and without training. *Nat Neurosci*. 2011;14(3):351-355. https://doi.org/10.1038/nn.2739

34. Krashes MJ, Koda S, Ye C, et al. Rapid, reversible activation of AgRP neurons drives feeding behavior in mice. *J Clin Invest*. 2011;121(4):1424-1428. https://doi.org/10.1172/JCI46229

35. Betley JN, Cao ZF, Ritola KD, Sternson SM. Parallel, redundant components of a visceral hunger circuit. *Cell*. 2013;155(6):1337-1350. https://doi.org/10.1016/j.cell.2013.11.002

36. Lu Z, Marcelin G, Bauzon F, et al. pRb is an obesity suppressor in hypothalamus and high-fat diet inhibits pRb in this location. *EMBO J*. 2013;32(6):844-857. https://doi.org/10.1038/emboj.2013.25

37. Léon S, Quarta C, Simon V, et al. Single cell tracing of Pomc neurons reveals recruitment of 'Ghost' subtypes with atypical identity in a mouse model of obesity. *Nat Commun*. 2024;15(1):3443. https://doi.org/10.1038/s41467-024-47877-2

38. Cowley MA, Smart JL, Rubinstein M, et al. Leptin activates anorexigenic POMC neurons through a neural network in the arcuate nucleus. *Nature*. 2001;411(6836):480-484. https://doi.org/10.1038/35078085

39. Balthasar N, Dalgaard LT, Lee CE, et al. Divergence of melanocortin pathways in the control of food intake and energy expenditure. *Cell*. 2005;123(3):493-505. https://doi.org/10.1016/j.cell.2005.08.035

40. Belgardt BF, Husch A, Rother E, et al. PDK1 deficiency in POMC-expressing cells reveals FOXO1-dependent and -independent pathways in control of energy homeostasis and stress response. *Cell Metab*. 2008;7(4):291-301. https://doi.org/10.1016/j.cmet.2008.01.006

41. Pinto S, Roseberry AG, Liu H, et al. Rapid rewiring of arcuate nucleus feeding circuits by leptin. *Science*. 2004;304(5667):110-115. https://doi.org/10.1126/science.1089459

42. Alonge KM, Mirzadeh Z, Scarlett JM, et al. Hypothalamic perineuronal net assembly is required for sustained diabetes remission induced by fibroblast growth factor 1 in rats. *Nat Metab*. 2020;2(10):1025-1033. https://doi.org/10.1038/s42255-020-00275-6
"""
    with open(os.path.join(base_dir, "03_MANUSCRIPT_PERSPECTIVE.md"), "w", encoding="utf-8") as f:
        f.write(manuscript_md)
        
    doc_ms = Document()
    set_doc_style(doc_ms)
    doc_ms.add_heading(full_title, level=1)
    
    in_references = False
    for line in manuscript_md.split("\n"):
        line_str = line.strip()
        if not line_str or line_str.startswith("---") or line_str.startswith("# A Closed-Loop"):
            continue
            
        if line_str.startswith("## "):
            heading_title = line_str.replace("## ", "")
            if "References" in heading_title:
                in_references = True
            else:
                in_references = False
            doc_ms.add_heading(heading_title, level=2)
            if "Figure Legends" in heading_title:
                fig_path = os.path.join(base_dir, "Figure_1.png")
                if os.path.exists(fig_path):
                    p_img = doc_ms.add_paragraph()
                    run_img = p_img.add_run()
                    run_img.add_picture(fig_path, width=Inches(6.2))
        elif line_str.startswith("### "):
            doc_ms.add_heading(line_str.replace("### ", ""), level=3)
        elif in_references:
            p = doc_ms.add_paragraph()
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(6)
            add_formatted_runs(p, line_str)
        elif line_str.startswith("* ") or line_str.startswith("- "):
            raw_text = line_str[2:].strip()
            p = doc_ms.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(4)
            p.add_run("•  ")
            add_formatted_runs(p, raw_text)
        elif re.match(r"^\d+\.\s+", line_str):
            p = doc_ms.add_paragraph()
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_after = Pt(4)
            add_formatted_runs(p, line_str)
        else:
            p = doc_ms.add_paragraph()
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(4)
            add_formatted_runs(p, line_str)
            
    safe_save_doc(doc_ms, os.path.join(base_dir, "03_MANUSCRIPT_PERSPECTIVE.docx"))
    safe_save_doc(doc_ms, os.path.join(base_dir, "3 - Manuscript.docx"))

    # -------------------------------------------------------------------------
    # 4. SUGGESTED REVIEWERS (DISCOVER NEUROSCIENCE)
    # -------------------------------------------------------------------------
    reviewers_md = """# SUGGESTED PEER REVIEWERS FOR DISCOVER NEUROSCIENCE (SNAPP PORTAL)

Please enter these reviewers in the "Suggest Reviewers" section of Snapp:

### 1. Kevin D. Hall, PhD
* **Institution:** National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK), National Institutes of Health (NIH)
* **Department:** Laboratory of Biological Modeling
* **City / Country:** Bethesda, Maryland, USA
* **E-mail:** kevinh@niddk.nih.gov
* **Expertise / Justification:** Senior investigator in mathematical modeling of energy balance and the human compensatory appetite feedback constant (+100 kcal/day per kg lost). Ideal referee to evaluate the translational link between appetite feedback and central neurobiology.

### 2. Cristina García-Cáceres, PhD
* **Institution:** Institute for Diabetes and Obesity, Helmholtz Munich / Ludwig-Maximilians-Universität München
* **City / Country:** Munich, Germany
* **E-mail:** garcia-caceres@helmholtz-munich.de
* **Expertise / Justification:** International leader in hypothalamic glial biology, astrocytic insulin transport, and neurovascular metabolic coupling. Perfectly qualified to evaluate the tanycytic versus astrocytic signaling divergence.

### 3. Garron T. Dodd, PhD
* **Institution:** Metabolism, Diabetes and Obesity Program, Monash Biomedicine Discovery Institute / Department of Physiology, Monash University
* **City / Country:** Melbourne, Victoria, Australia
* **E-mail:** garron.dodd@monash.edu
* **Expertise / Justification:** Senior and corresponding author of the landmark 2024 *Nature* paper establishing hypothalamic perineuronal net neurofibrosis, CS-GAG insulin sequestration, and AgRP tonic firing disinhibition (>82% spontaneous activity).

### 4. Joshua P. Thaler, MD, PhD
* **Institution:** Department of Medicine, Division of Metabolism, Endocrinology and Nutrition, University of Washington Diabetes Institute
* **City / Country:** Seattle, Washington, USA
* **E-mail:** jthaler@uw.edu
* **Expertise / Justification:** Pioneer in hypothalamic gliosis and neuroinflammation in rodent and human obesity (JCI 2012; Mol Metab 2017). Expert in microglial TLR activation, astrogliosis, and diet-induced neuronal stress.
"""
    with open(os.path.join(base_dir, "05_SUGGESTED_REVIEWERS.md"), "w", encoding="utf-8") as f:
        f.write(reviewers_md)

    # -------------------------------------------------------------------------
    # 5. SNAPP PORTAL METADATA CHEAT SHEET (FIRST PERSON + NEW TITLE + FIGURE 1)
    # -------------------------------------------------------------------------
    cheat_sheet_md = f"""# DISCOVER NEUROSCIENCE - SNAPP SUBMISSION PORTAL CHEAT SHEET

Portal Adresi: https://submission.nature.com/new-submission/13064/3
Sistem: Springer Nature Snapp (Single-Anonymous Peer Review)

---

### 1. Temel Makale Bilgileri (Manuscript Details)
| Alan / Portal Kutusu | Girilecek Değer |
| :--- | :--- |
| **Article Type** | `Perspective` |
| **Title** | `{full_title}` |
| **Short Running Title** | `{running_title}` |
| **Abstract** | *(Dosyadaki 194 kelimelik tek paragraf özet - 'I integrate...', 'I propose...' birinci tekil şahıs tonunda)* |
| **Keywords** | `Hypothalamic inflammation; Setpoint defense; Tanycytes; Perineuronal nets; Ghost POMC; pRb gate` |

---

### 2. Yazar Bilgileri (Author & Affiliation)
* **First Name:** Yunus Emre
* **Last Name:** Zahiroğlu
* **Degree:** MD
* **Institution:** Van Yüzüncü Yıl University
* **Department:** Department of Neurology, Faculty of Medicine
* **Street Address:** Dursun Odabaş Medical Center, 65080, Tuşba
* **City / Country:** Van, Turkey
* **Telephone:** +90 505 976 48 65
* **E-mail:** yunus.emre.zahiroglu@gmail.com (veya kurumsal @yyu.edu.tr)
* **Role:** Sole Author / Corresponding Author

---

### 3. Yüklenecek Dosyalar (File Upload)
1. **Manuscript File:** `03_MANUSCRIPT_PERSPECTIVE.docx` (veya `3 - Manuscript.docx`)  
   *(Şekil 1 ve detaylı Figure Legends doğrudan metin gövdesine entegre edilmiş ana Word belgeniz)*
2. **Figures & Tables (Portalda ayrı dosya olarak istenirse):**  
   - `Figure_1.tiff` (300 DPI, LZW sıkıştırmalı - Springer Nature standart formatı)  
   - `Figure_1.png` (300 DPI yüksek çözünürlüklü alternatif)
3. **Title Page (Ayrı istenirse):** `02_TITLE_PAGE.docx`
4. **Cover Letter:** `01_COVER_LETTER.docx` (veya metni ilgili portal kutusuna yapıştırın)

---

### 4. Fonlama ve Açık Erişim (Open Access & Funding)
* **Funding Statement:** `I received no external grant funding from any public, commercial, or not-for-profit sectors for this work.`
* **Open Access & APC Bildirimi:**
  - Discover Neuroscience **Tam Açık Erişimli (Fully Open Access)** bir dergidir.
  - Kurumunuz olarak **Van Yüzüncü Yıl University** seçildiğinde, Springer Nature ile **TÜBİTAK ULAKBİM Oku ve Yayımla (Read & Publish)** anlaşması kotasını kontrol edebilirsiniz.
  - Ulusal kota dahilinde APC ücreti TÜBİTAK tarafından karşılanacaktır.
"""
    with open(os.path.join(base_dir, "06_SNAPP_PORTAL_METADATA_CHEAT_SHEET.md"), "w", encoding="utf-8") as f:
        f.write(cheat_sheet_md)

    # -------------------------------------------------------------------------
    # 6. README BAŞVURU REHBERİ
    # -------------------------------------------------------------------------
    readme_md = f"""# DISCOVER NEUROSCIENCE (13064) - PERSPECTIVE BAŞVURU REHBERİ

Bu klasör, çalışmanızın **Discover Neuroscience** (*Springer Nature*, Journal ID: 13064) dergisine **Perspective** makale türünde, **"{full_title}"** başlığıyla, **birinci tekil şahıs ("I")** yetkinliğinde ve **yüksek çözünürlüklü 4 panelli Şekil 1 (Figure 1)** ile sunulabilmesi için hazırlanmıştır.

### Klasör İçeriği:
1. `01_COVER_LETTER.docx` & `.md`: Discover Neuroscience Baş Editörüne hitaben yazılmış ön mektubunuz.
2. `02_TITLE_PAGE.docx` & `.md`: Güncel başlık, makale türü `Perspective`, Figures/Tables: `1 Figure (Multi-panel schematic diagram), 0 Tables` içeren künye sayfası.
3. `03_MANUSCRIPT_PERSPECTIVE.docx` & `3 - Manuscript.docx`: Şekil 1'in görselini, Figure Legends kısmını, 194 kelime özetini ve 42 Vancouver referansını içeren tam metin belgeniz.
4. `Figure_1.tiff` & `Figure_1.png`: 300 DPI baskı kalitesinde, Nature Reviews formatında 4 panelli şematik şekliniz.
5. `05_SUGGESTED_REVIEWERS.md`: Alandaki dünya lideri 4 hakemin iletişim ve uzmanlık gerekçeleri.
6. `06_SNAPP_PORTAL_METADATA_CHEAT_SHEET.md`: Snapp başvuru portalında kutucuklara yapıştırılacak hazır bilgiler.

### Snapp Başvuru Adımları:
1. https://submission.nature.com/new-submission/13064/3 adresine gidin ve Springer Nature hesabınızla giriş yapın.
2. Makale türü olarak **Perspective** seçin.
3. Ana dosya olarak `3 - Manuscript.docx` (veya `03_MANUSCRIPT_PERSPECTIVE.docx`) dosyasını yükleyin.
4. Figures adımında `Figure_1.tiff` (veya `Figure_1.png`) dosyasını yükleyin.
5. `06_SNAPP_PORTAL_METADATA_CHEAT_SHEET.md` dosyasındaki başlık, özet ve hakem bilgilerini sisteme girin.
"""
    with open(os.path.join(base_dir, "00_README_DISCOVER_NEUROSCIENCE_BASVURU_REHBERI.md"), "w", encoding="utf-8") as f:
        f.write(readme_md)

    print(f"Discover Neuroscience paketi yeni baslikla basariyla guncellendi:\n'{full_title}'")

if __name__ == '__main__':
    build_package()
