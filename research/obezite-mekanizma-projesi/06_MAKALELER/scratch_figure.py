"""
Script to generate high-resolution Figure 1 for the Exercise Intensity Gate paper.
Integrates Peripheral Exercise Bioenergetics, DXA Divergence, Organ Remodeling,
and Hypothalamic Perineuronal Net (PNN) / Insulin Resistance Arcuate Circuitry.
Generates 300 DPI PNG and TIFF formats.
Author: Yunus Emre Zahiroğlu, MD
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np

def create_figure(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # Publication-grade typography and style
    plt.rcParams.update({
        'font.sans-serif': 'Arial',
        'font.family': 'sans-serif',
        'font.size': 9.5,
        'axes.labelsize': 10,
        'axes.titlesize': 11.5,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'legend.fontsize': 9,
        'figure.titlesize': 14
    })
    
    fig = plt.figure(figsize=(15.5, 12.5), dpi=300)
    gs = fig.add_gridspec(2, 2, hspace=0.34, wspace=0.28, left=0.06, right=0.96, top=0.94, bottom=0.05)
    
    # =============================================================
    # PANEL A: The Biochemical Intensity Gate & Cellular Redox Reset
    # =============================================================
    ax_a = fig.add_subplot(gs[0, 0])
    ax_a.set_title(r"$\bf{a}$  The Biochemical Intensity Gate: Glycogen Flux, Redox Reset & Hepatic Drainage", loc='left', pad=10)
    ax_a.set_xlim(0, 10)
    ax_a.set_ylim(0, 10)
    ax_a.axis('off')
    
    # Outer container
    bg_a = FancyBboxPatch((0.15, 0.15), 9.7, 9.7, boxstyle="round,pad=0.15", 
                          fc='#F8FAFC', ec='#CBD5E1', lw=1.2)
    ax_a.add_patch(bg_a)
    
    # --- Top Sub-box: Moderate Physical Activity (Walking) ---
    box_mod = FancyBboxPatch((0.35, 5.15), 9.3, 4.45, boxstyle="round,pad=0.15", 
                             fc='#FFFFFF', ec='#94A3B8', lw=1.3)
    ax_a.add_patch(box_mod)
    ax_a.text(0.6, 9.15, "MODERATE PHYSICAL ACTIVITY (Brisk Walking / Low-Flux)", fontsize=10, fontweight='bold', color='#1E293B')
    
    # Muscle fiber details
    ax_a.text(0.6, 8.45, "• Fiber Type: Type I Slow-Twitch (Oxidative)", fontsize=8.2, fontweight='bold', color='#334155')
    ax_a.text(0.6, 7.95, "• Fuel Source: Circulating Plasma FFA & Basal Glucose", fontsize=8.0, color='#475569')
    ax_a.text(0.6, 7.45, "• Myocellular Glycogen: UNTOUCHED (100% pool remains)", fontsize=8.0, fontweight='bold', color='#0284C7')
    ax_a.text(0.6, 6.95, "• Pontzer Energy Compensation: ~28–50% offset", fontsize=8.0, color='#DC2626')
    ax_a.text(0.6, 6.45, "• Net Caloric Deficit: Neutralized by metabolic slowing", fontsize=8.0, color='#64748B')
    
    # Untouched glycogen visual cluster
    np.random.seed(42)
    gx = np.random.uniform(5.5, 6.3, 20)
    gy = np.random.uniform(6.6, 8.5, 20)
    ax_a.scatter(gx, gy, s=32, c='#0284C7', alpha=0.85, edgecolors='#0369A1', lw=0.6, zorder=3)
    ax_a.text(5.9, 6.2, "Glycogen\nUntouched", fontsize=7.5, ha='center', color='#0369A1', fontweight='bold')
    
    # Arrow to Redox state
    arr_m = FancyArrowPatch((6.6, 7.5), (7.0, 7.5), arrowstyle='->', mutation_scale=12, color='#64748B', lw=1.5)
    ax_a.add_patch(arr_m)
    
    # Redox box for Moderate
    redox_mod = FancyBboxPatch((7.1, 5.4), 2.35, 3.9, boxstyle="round,pad=0.15", 
                               fc='#FEF2F2', ec='#F87171', lw=1.2)
    ax_a.add_patch(redox_mod)
    ax_a.text(7.25, 8.95, "Redox Status", fontsize=8.2, fontweight='bold', color='#991B1B')
    ax_a.text(7.25, 8.35, "• NADH/NAD$^+$:\n  HIGH (Stalled)", fontsize=7.8, fontweight='bold', color='#B91C1C')
    ax_a.text(7.25, 7.45, "• Reductive Stress:\n  UNRESOLVED", fontsize=7.8, color='#7F1D1D')
    ax_a.text(7.25, 6.55, "• Liver Lipids:\n  RETAINED", fontsize=7.8, color='#7F1D1D')
    ax_a.text(7.25, 5.75, "• HOMA-IR:\n  Unchanged", fontsize=7.8, fontweight='bold', color='#991B1B')
    
    # --- Bottom Sub-box: Vigorous Physical Activity (High-Flux) ---
    box_vig = FancyBboxPatch((0.35, 0.4), 9.3, 4.45, boxstyle="round,pad=0.15", 
                             fc='#EFF6FF', ec='#3B82F6', lw=1.3)
    ax_a.add_patch(box_vig)
    ax_a.text(0.6, 4.4, "VIGOROUS PHYSICAL ACTIVITY (Above Lactate Threshold / High-Flux)", fontsize=10, fontweight='bold', color='#1E3A8A')
    
    # Muscle fiber details
    ax_a.text(0.6, 3.75, "• Fiber Type: Type II Fast-Twitch (Glycolytic)", fontsize=8.2, fontweight='bold', color='#1E40AF')
    ax_a.text(0.6, 3.25, "• Intramyocellular Glycogen: RAPID DEPLETION", fontsize=8.2, fontweight='bold', color='#D97706')
    ax_a.text(0.6, 2.75, "• Massive AMP Surge → Allosteric AMPK Activation", fontsize=8.0, fontweight='bold', color='#047857')
    ax_a.text(0.6, 2.25, "• Shuts down Acetyl-CoA Carboxylase 1 (Acc1)", fontsize=8.0, color='#047857')
    ax_a.text(0.6, 1.75, "• Drains Hepatic Triglycerides (FLI -10.10 pts)", fontsize=8.0, fontweight='bold', color='#047857')
    ax_a.text(0.6, 1.25, "• Immune & Visceral Remodeling (Waist -1.63 cm)", fontsize=8.0, color='#1E40AF')
    
    # Depleted glycogen visual (sparse open circles)
    ax_a.scatter([5.7, 6.1, 5.9], [3.2, 3.6, 2.4], s=35, facecolors='none', edgecolors='#94A3B8', linestyle='--', lw=1.2, zorder=3)
    ax_a.text(5.9, 1.5, "Glycogen\nDepleted!", fontsize=7.5, ha='center', color='#D97706', fontweight='bold')
    
    # Arrow to Redox state
    arr_v = FancyArrowPatch((6.6, 2.5), (7.0, 2.5), arrowstyle='->', mutation_scale=12, color='#2563EB', lw=1.5)
    ax_a.add_patch(arr_v)
    
    # Redox box for Vigorous (positioned safely below title)
    redox_vig = FancyBboxPatch((7.1, 0.55), 2.35, 3.65, boxstyle="round,pad=0.15", 
                               fc='#F0FDF4', ec='#4ADE80', lw=1.2)
    ax_a.add_patch(redox_vig)
    ax_a.text(7.25, 3.85, "Redox Status", fontsize=8.2, fontweight='bold', color='#14532D')
    ax_a.text(7.25, 3.3, r"• LDH: NADH$\rightarrow$NAD$^+$" + "\n  REDOX RESET", fontsize=7.8, fontweight='bold', color='#047857')
    ax_a.text(7.25, 2.45, "• Reductive Stress:\n  DISCHARGED", fontsize=7.8, color='#15803D')
    ax_a.text(7.25, 1.6, "• FLI Reversal:\n  -10.10 pts", fontsize=7.8, fontweight='bold', color='#047857')
    ax_a.text(7.25, 0.8, r"• HOMA-IR: 2.6$\times$" + "\n  Drop ($p < 10^{-26}$)", fontsize=7.8, fontweight='bold', color='#15803D')
    
    # =============================================================
    # PANEL B: Objective DXA Body Composition Divergence (NHANES)
    # =============================================================
    ax_b = fig.add_subplot(gs[0, 1])
    ax_b.set_title(r"$\bf{b}$  Objective DXA Body Composition Divergence (NHANES n = 10,895)", loc='left', pad=10)
    
    categories = ['DXA Body Fat (%)\n[Lower is better]', 'DXA FFMI (kg/m²)\n[Higher is better]']
    x = np.arange(len(categories))
    width = 0.32
    
    mod_vals = [-0.274, +0.093]
    mod_errs = [0.105, 0.026]
    vig_vals = [-1.587, +0.419]
    vig_errs = [0.117, 0.030]
    
    ax_b.bar(x - width/2, mod_vals, width, yerr=mod_errs, label='Moderate Physical Activity', 
             color='#94A3B8', edgecolor='#475569', linewidth=1.2, capsize=4)
    ax_b.bar(x + width/2, vig_vals, width, yerr=vig_errs, label='Vigorous Physical Activity', 
             color='#2563EB', edgecolor='#1D4ED8', linewidth=1.2, capsize=4)
    
    ax_b.axhline(0, color='black', linewidth=0.8, linestyle='--')
    ax_b.set_ylabel(r'Multivariable Regression Coefficient ($\beta$)')
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(categories, fontweight='bold')
    ax_b.legend(frameon=True, loc='lower left', framealpha=0.95)
    ax_b.grid(axis='y', linestyle=':', alpha=0.6)
    
    # Annotations
    ax_b.annotate(r"$\bf{5.8\times\ More\ Potent}$" + "\n" + r"$\beta = -1.587\%\ (p = 6.45 \times 10^{-42})$", 
                 xy=(x[0]+width/2, -1.587), xytext=(x[0]+0.04, -1.25),
                 arrowprops=dict(arrowstyle="->", color='#1E3A8A', lw=1.2),
                 fontsize=8.5, color='#1E3A8A')
    
    ax_b.annotate(r"$\bf{4.5\times\ Greater\ Lean\ Mass}$" + "\n" + r"+1.22 kg Pure Muscle ($p = 3.41 \times 10^{-44}$)", 
                 xy=(x[1]+width/2, +0.419), xytext=(x[1]-0.25, +0.56),
                 arrowprops=dict(arrowstyle="->", color='#1E3A8A', lw=1.2),
                 fontsize=8.5, color='#1E3A8A')
    
    ax_b.text(x[0]-width/2, -0.52, r"$\beta = -0.274\%$" + "\n(Null in OLS: p=0.118)", ha='center', fontsize=7.8, color='#475569')
    ax_b.text(x[1]-width/2, +0.18, r"$\beta = +0.093$" + "\n(p=0.071 in OLS)", ha='center', fontsize=7.8, color='#475569')
    ax_b.set_ylim(-2.0, 0.82)
    
    # =============================================================
    # PANEL C: Visceral Adiposity, Hepatic Steatosis & Insulin Resistance
    # =============================================================
    # Use GridSpec sub-division for Panel C to handle scale differences cleanly
    gs_c = gs[1, 0].subgridspec(1, 2, wspace=0.35)
    
    # Subplot C1: Waist Circumference & HOMA-IR (Close scales)
    ax_c1 = fig.add_subplot(gs_c[0, 0])
    ax_c1.set_title(r"$\bf{c1}$  Waist & Fasting Insulin", loc='left', pad=8, fontsize=10.5)
    
    c1_metrics = ['Waist (cm)\n(n=37,617)', 'ln(HOMA-IR)\n(n=17,654)']
    x_c1 = np.arange(len(c1_metrics))
    w_c = 0.32
    
    ax_c1.bar(x_c1 - w_c/2, [-0.141, -0.057], w_c, label='Moderate', color='#CBD5E1', edgecolor='#64748B', lw=1.1)
    ax_c1.bar(x_c1 + w_c/2, [-1.628, -0.147], w_c, label='Vigorous', color='#0D9488', edgecolor='#0F766E', lw=1.1)
    
    ax_c1.axhline(0, color='black', lw=0.8, linestyle='--')
    ax_c1.set_ylabel(r'Adjusted Coefficient ($\beta$)', fontsize=9)
    ax_c1.set_xticks(x_c1)
    ax_c1.set_xticklabels(c1_metrics, fontweight='bold', fontsize=8.5)
    ax_c1.grid(axis='y', linestyle=':', alpha=0.6)
    ax_c1.set_ylim(-2.2, 0.2)
    
    ax_c1.annotate(r"$\bf{11.5\times\ Drop}$" + "\n" + r"$p < 10^{-94}$", xy=(x_c1[0]+w_c/2, -1.628), xytext=(x_c1[0]-0.15, -1.0),
                   arrowprops=dict(arrowstyle="->", color='#0F766E', lw=1.1), fontsize=8, color='#0F766E')
    ax_c1.annotate(r"$\bf{2.6\times\ Drop}$" + "\n" + r"$p < 10^{-26}$", xy=(x_c1[1]+w_c/2, -0.147), xytext=(x_c1[1]-0.25, -0.7),
                   arrowprops=dict(arrowstyle="->", color='#0F766E', lw=1.1), fontsize=8, color='#0F766E')
    
    # Subplot C2: Fatty Liver Index (Large scale)
    ax_c2 = fig.add_subplot(gs_c[0, 1])
    ax_c2.set_title(r"$\bf{c2}$  Bedogni Fatty Liver Index", loc='left', pad=8, fontsize=10.5)
    
    c2_metrics = ['Fatty Liver Index (pts)\n(n=35,612)']
    x_c2 = np.arange(len(c2_metrics))
    
    ax_c2.bar(x_c2 - w_c/2, [-2.974], w_c, label='Moderate Physical Activity', color='#CBD5E1', edgecolor='#64748B', lw=1.1)
    ax_c2.bar(x_c2 + w_c/2, [-10.102], w_c, label='Vigorous Physical Activity', color='#0D9488', edgecolor='#0F766E', lw=1.1)
    
    ax_c2.axhline(0, color='black', lw=0.8, linestyle='--')
    ax_c2.set_ylabel('FLI Reduction (Points)', fontsize=9)
    ax_c2.set_xticks(x_c2)
    ax_c2.set_xticklabels(c2_metrics, fontweight='bold', fontsize=8.5)
    ax_c2.legend(frameon=True, loc='upper right', fontsize=8)
    ax_c2.grid(axis='y', linestyle=':', alpha=0.6)
    ax_c2.set_ylim(-12.5, 0.5)
    
    ax_c2.annotate(r"$\bf{3.4\times\ Greater\ Reversal}$" + "\n" + r"$\beta = -10.10\ (p < 10^{-120})$", 
                   xy=(x_c2[0]+w_c/2, -10.102), xytext=(x_c2[0]-0.22, -6.5),
                   arrowprops=dict(arrowstyle="->", color='#0F766E', lw=1.2), fontsize=8.2, color='#0F766E')
    ax_c2.text(x_c2[0]-w_c/2, -3.8, r"$\beta = -2.97$" + "\n" + r"($p = 4.4 \times 10^{-17}$)", ha='center', fontsize=7.8, color='#475569')
    
    # =============================================================
    # PANEL D: Hypothalamic PNN Remodeling, Insulin Entrapment & ARC Circuit
    # =============================================================
    ax_d = fig.add_subplot(gs[1, 1])
    ax_d.set_title(r"$\bf{d}$  Hypothalamic Perineuronal Net (PNN) Remodeling & Arcuate Circuitry", loc='left', pad=10)
    ax_d.set_xlim(0, 10)
    ax_d.set_ylim(0, 10)
    ax_d.axis('off')
    
    # Outer container representing Hypothalamic Arcuate Nucleus (ARC)
    bg_d = FancyBboxPatch((0.15, 0.15), 9.7, 9.7, boxstyle="round,pad=0.15", 
                          fc='#FFFDF5', ec='#F59E0B', lw=1.3)
    ax_d.add_patch(bg_d)
    ax_d.text(0.4, 9.5, "HYPOTHALAMIC ARCUATE NUCLEUS (ARC) SET-POINT CIRCUIT", fontsize=10, fontweight='bold', color='#78350F')
    
    # Left Compartment: AgRP Neuron + PNN Mesh
    box_agrp = FancyBboxPatch((0.35, 3.85), 5.5, 5.4, boxstyle="round,pad=0.15", 
                              fc='#FFFFFF', ec='#D97706', lw=1.2)
    ax_d.add_patch(box_agrp)
    ax_d.text(0.55, 8.95, "AgRP Neuron (Orexigenic / Hunger Drive)", fontsize=9, fontweight='bold', color='#92400E')
    
    # AgRP soma
    agrp_soma = Circle((2.1, 6.7), radius=0.85, fc='#FEF3C7', ec='#B45309', lw=1.5, zorder=3)
    ax_d.add_patch(agrp_soma)
    ax_d.text(2.1, 6.7, "AgRP\nSoma", fontsize=8.5, fontweight='bold', color='#92400E', ha='center', va='center', zorder=4)
    
    # Perineuronal Net (PNN) golden mesh
    for r in [1.1, 1.35]:
        pnn_ring = Circle((2.1, 6.7), radius=r, fc='none', ec='#D97706', lw=1.4, linestyle='--', zorder=5)
        ax_d.add_patch(pnn_ring)
    for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
        x1 = 2.1 + 0.85 * np.cos(angle)
        y1 = 6.7 + 0.85 * np.sin(angle)
        x2 = 2.1 + 1.45 * np.cos(angle)
        y2 = 6.7 + 1.45 * np.sin(angle)
        ax_d.plot([x1, x2], [y1, y2], color='#B45309', lw=1.1, linestyle=':', zorder=5)
        ax_d.text(x2, y2, "$-$", fontsize=8, fontweight='bold', color='#B45309', ha='center', va='center', zorder=6)
        
    ax_d.text(2.1, 5.0, "Pathological PNN Neurofibrosis\nPolyanionic Charges ($-$ CS-GAGs)", fontsize=7.5, fontweight='bold', color='#B45309', ha='center')
    
    # Trapped Insulin molecules
    for pos in [(0.9, 7.8), (3.3, 7.7), (3.4, 6.1), (0.9, 5.8)]:
        ins_dot = Circle(pos, radius=0.17, fc='#3B82F6', ec='#1D4ED8', lw=1, zorder=7)
        ax_d.add_patch(ins_dot)
        ax_d.text(pos[0], pos[1], r"Ins$^+$", fontsize=6.2, color='#FFFFFF', fontweight='bold', ha='center', va='center', zorder=8)
    
    ax_d.text(4.25, 8.4, "Insulin Trapped\nby CS-GAGs!", fontsize=8, fontweight='bold', color='#1D4ED8', ha='center')
    ax_d.text(4.25, 7.5, "• Blocked from IR\n• Blunted inhibition\n• Firing disinhibited", fontsize=7.2, color='#334155', ha='center')
    
    # Spike train diagram
    ax_d.text(0.55, 4.65, "Spontaneous High Tonic Firing (>82% active):", fontsize=7.6, fontweight='bold', color='#DC2626')
    ax_d.plot([0.55, 5.2], [4.15, 4.15], color='#DC2626', lw=0.8)
    for sp_x in np.linspace(0.8, 5.0, 11):
        ax_d.plot([sp_x, sp_x], [4.15, 4.55], color='#DC2626', lw=1.2)
    
    # Right Compartment: POMC Neuron
    box_pomc = FancyBboxPatch((6.0, 5.7), 3.65, 3.55, boxstyle="round,pad=0.15", 
                              fc='#FFFFFF', ec='#94A3B8', lw=1.2)
    ax_d.add_patch(box_pomc)
    ax_d.text(6.2, 8.95, "POMC Neuron (Anorexigenic)", fontsize=9, fontweight='bold', color='#475569')
    
    pomc_soma = Circle((7.8, 7.4), radius=0.75, fc='#F1F5F9', ec='#94A3B8', lw=1.3, linestyle='--', zorder=3)
    ax_d.add_patch(pomc_soma)
    ax_d.text(7.8, 7.4, "Ghost\nPOMC", fontsize=8, color='#64748B', fontweight='bold', ha='center', va='center')
    ax_d.text(7.8, 6.3, "• Spared from PNN\n• Epigenetic pRb Silencing\n• Satiety Output Lost", fontsize=7.3, color='#475569', ha='center')
    
    # Bottom Compartment: The Exercise Intensity Resolution
    box_res = FancyBboxPatch((0.35, 0.35), 9.3, 3.3, boxstyle="round,pad=0.15", 
                             fc='#FFFFFF', ec='#10B981', lw=1.3)
    ax_d.add_patch(box_res)
    ax_d.text(0.55, 3.35, "HOW EXERCISE INTENSITY GOVERNS THE HYPOTHALAMIC SET-POINT:", fontsize=8.6, fontweight='bold', color='#065F46')
    
    ax_d.text(0.55, 2.9, "• MODERATE (Walking):", fontsize=7.8, fontweight='bold', color='#DC2626')
    ax_d.text(2.6, 2.9, r"HOMA-IR unchanged ($\beta = -0.057$) $\rightarrow$ PNN cage stays locked $\rightarrow$ AgRP hyperactive", fontsize=7.2, color='#334155')
    ax_d.text(2.6, 2.65, r"Appetite drive persists (+100 kcal/d/kg rebound) $\rightarrow$ Dulloo collateral fat overshoot.", fontsize=7.1, color='#64748B')
    
    ax_d.text(0.55, 2.2, "• VIGOROUS (VPA):", fontsize=7.8, fontweight='bold', color='#047857')
    ax_d.text(2.6, 2.2, r"Cuts HOMA-IR 2.6$\times$ ($p < 10^{-26}$) & clears FLI (-10.10) $\rightarrow$ Drains median eminence lipotoxicity", fontsize=7.2, color='#15803D', fontweight='bold')
    ax_d.text(2.6, 1.95, r"Dissolves neurofibrotic PNN barrier $\rightarrow$ Restores AgRP insulin access & reactivates silenced POMC.", fontsize=7.1, color='#15803D')
    
    ax_d.text(0.55, 1.5, "• THE DUAL SHIELD:", fontsize=7.8, fontweight='bold', color='#1E40AF')
    ax_d.text(2.6, 1.5, r"Mechanical loading (+0.42 FFMI, +1.22 kg muscle) + Protein ($\geq$20%) protects structural lean mass.", fontsize=7.2, color='#1E40AF', fontweight='bold')
    ax_d.text(2.6, 1.25, r"Locks lower adiposity set-point and prevents hyperphagic weight rebound.", fontsize=7.1, color='#1E40AF')
    
    ax_d.text(0.55, 0.65, "Outcome: Re-sensitizes hypothalamic feeding circuits, suppresses hyperphagia, and unlocks the defended set-point.", fontsize=7.4, color='#047857', fontweight='bold')
    
    # Save outputs
    png_path = os.path.join(output_dir, "Figure_1.png")
    tiff_path = os.path.join(output_dir, "Figure_1.tiff")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(tiff_path, dpi=300, bbox_inches='tight', pil_kwargs={"compression": "tiff_lzw"})
    plt.close()
    print(f"Generated Publication Figure 1: {png_path} and {tiff_path}")

if __name__ == '__main__':
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EXERCISE_INTENSITY_SUBMISSION_PACKAGE")
    create_figure(target)
