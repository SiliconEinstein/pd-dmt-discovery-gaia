"""Results — Transcriptomic expression analysis, functional validation of TPP1
in alpha-synuclein aggregation, and structural modeling of TPP1-alpha-synuclein
interaction.

Covers Sections 3.3-3.7 of So et al. (2026).
"""

from gaia.lang import claim, setting, support, induction

from .motivation import alpha_syn_pathology, pff_model_definition
from .s2_methods import (
    tpp1_knockdown_50pct,
    pff_no_cytotoxicity,
    alphafold_multimer_method,
)

# =================================================================
# 3.3 snRNA-seq cell-type expression
# =================================================================

snrna_expression_setup = setting(
    "Single-nucleus RNA sequencing (snRNA-seq) data from the human substantia nigra "
    "(GSE178265) comprising eight control and seven PD samples was analyzed using the "
    "Seurat pipeline. Five major cell types were identified: astrocytes, microglia, "
    "neurons, oligodendrocytes, and oligodendrocyte precursor cells (OPCs).",
    title="snRNA-seq dataset and cell types",
)

tpp1_expression_elevated_all_pd_cells = claim(
    "Among the five predicted DMT target genes (EPRS1, TPP1, PTRH2, MYH9, LARP7), "
    "TPP1 showed consistently elevated expression across all PD cell types "
    "(astrocytes, microglia, neurons, oligodendrocytes, OPCs) compared to controls, "
    "whereas the other four genes displayed variable, cell type-dependent patterns. "
    "EPRS1 showed high expression in neurons but variable patterns in other cell types; "
    "MYH9 showed elevated expression mainly in astrocytes; PTRH2 and LARP7 showed "
    "inconsistent changes across cell types.",
    title="TPP1 elevated across all PD cell types (snRNA-seq)",
    background=[snrna_expression_setup],
    metadata={"figure": "artifacts/paper.pdf, Fig. 4B"},
)

# =================================================================
# 3.5 Transcriptional expression of TPP1 in late-stage PD
# =================================================================

deseq2_setup = setting(
    "Differential gene expression (DGE) analysis was performed using DESeq2 on bulk "
    "RNA-seq data from neuromelanin-positive (NM+) dopaminergic neurons isolated by "
    "laser capture microdissection from post-mortem human substantia nigra samples, "
    "comparing early-stage PD, late-stage PD, and age-matched healthy controls "
    "(Tiklova et al. dataset).",
    title="DESeq2 analysis setup for dopaminergic neurons",
)

tpp1_upregulated_late_pd = claim(
    "TPP1 was significantly upregulated in neuromelanin-positive dopaminergic neurons "
    "from late-stage PD patients compared to controls (adjusted p-value = 0.0026; "
    "log2 fold change = 0.35), as determined by DESeq2 analysis. No significant "
    "expression changes were observed for the other four candidate genes (EPRS1, "
    "PTRH2, MYH9, LARP7) in pairwise comparisons between late-stage PD and controls.",
    title="TPP1 significantly upregulated in late-stage PD neurons",
    background=[deseq2_setup],
    metadata={"figure": "artifacts/paper.pdf, Fig. 5A-B"},
)

tpp1_not_significant_early_pd = claim(
    "In early-stage PD dopaminergic neurons compared to controls, TPP1 did not show "
    "significant differential expression. No significant expression changes across "
    "either early or late PD were observed for the other four candidate genes (EPRS1, "
    "PTRH2, MYH9, LARP7), indicating that the transcriptomic signal for TPP1 is "
    "specific to late-stage disease.",
    title="TPP1 not significant in early-stage PD",
    background=[deseq2_setup, tpp1_upregulated_late_pd],
    metadata={"figure": "artifacts/paper.pdf, Supplementary Fig. 1"},
)

tpp1_upregulation_supports_dmt = claim(
    "The selective upregulation of TPP1 in late-stage PD dopaminergic neurons, "
    "combined with its consistent elevation across all PD cell types in snRNA-seq, "
    "supports TPP1 as a gene of interest whose expression changes correlate with "
    "disease progression, suggesting potential relevance as a disease-modifying "
    "therapeutic target.",
    title="TPP1 expression pattern supports DMT relevance",
)

# Induction: two independent transcriptomic observations support TPP1 disease-relevance.
# Direction: law predicts each observation (law -> obs).
s_expr_deseq2 = support(
    [tpp1_upregulation_supports_dmt],
    tpp1_upregulated_late_pd,
    reason=(
        "If TPP1 is genuinely relevant to PD disease progression "
        "(@tpp1_upregulation_supports_dmt), we would expect to see TPP1 upregulated "
        "in the most disease-affected neurons. DESeq2 bulk RNA-seq analysis of "
        "neuromelanin-positive dopaminergic neurons from late-stage PD confirms this "
        "prediction (adj. p = 0.0026, log2FC = 0.35)."
    ),
    prior=0.85,
    background=[deseq2_setup],
)

s_expr_snrna = support(
    [tpp1_upregulation_supports_dmt],
    tpp1_expression_elevated_all_pd_cells,
    reason=(
        "If TPP1 expression changes correlate with PD disease progression "
        "(@tpp1_upregulation_supports_dmt), we would expect elevated TPP1 across "
        "PD-affected cell types. snRNA-seq from substantia nigra shows TPP1 is "
        "consistently elevated across all five PD cell types (astrocytes, microglia, "
        "neurons, oligodendrocytes, OPCs), unlike the cell-type-variable patterns "
        "of the other four candidates."
    ),
    prior=0.80,
    background=[snrna_expression_setup],
)

strat_expression_induction = induction(
    s_expr_deseq2,
    s_expr_snrna,
    law=tpp1_upregulation_supports_dmt,
    reason=(
        "Two independent transcriptomic analyses converge on TPP1: "
        "(1) DESeq2 bulk RNA-seq shows TPP1 is significantly upregulated in late-stage "
        "PD dopaminergic neurons while the other four candidates show no change; "
        "(2) snRNA-seq from substantia nigra shows TPP1 is consistently elevated across "
        "all PD cell types. The two datasets use different technologies (bulk vs. "
        "single-nucleus), different samples, and different analytical pipelines, "
        "making them genuinely independent observations."
    ),
)

# =================================================================
# 3.6 alpha-synuclein aggregation modulation by TPP1 (PFF model)
# =================================================================

tpp1_kd_increases_aggregation = claim(
    "In the A53T alpha-synuclein-EGFP SH-SY5Y PFF seeding model, TPP1 knockdown "
    "(via siRNA, ~50% reduction) significantly increased the number of "
    "alpha-synuclein aggregates per cell compared to control siRNA-transfected cells "
    "after 24-hour PFF treatment (250 nM), as quantified by confocal fluorescence "
    "imaging (p < 0.01, mean +/- SEM from three independent experiments).",
    title="TPP1 knockdown increases alpha-synuclein aggregation (confocal)",
    background=[pff_model_definition],
    metadata={"figure": "artifacts/paper.pdf, Fig. 6A-B"},
)

tpp1_kd_increases_insoluble_fraction = claim(
    "Sequential fractionation of TPP1-knockdown SH-SY5Y cells treated with PFFs "
    "(250 nM, 24 h) revealed a significant increase in Triton X-100-insoluble "
    "alpha-synuclein compared to control cells, as quantified by immunoblot "
    "densitometry (p < 0.05). The insoluble fraction represents aggregated "
    "alpha-synuclein species resistant to mild detergent extraction.",
    title="TPP1 knockdown increases insoluble alpha-synuclein (fractionation)",
    background=[pff_model_definition],
    metadata={"figure": "artifacts/paper.pdf, Fig. 6C-D"},
)

tpp1_modulates_aggregation = claim(
    "TPP1 modulates alpha-synuclein aggregation in the PFF seeding model: its "
    "knockdown enhances both the formation of visible alpha-synuclein aggregates "
    "(confocal imaging) and the accumulation of detergent-insoluble alpha-synuclein "
    "species (biochemical fractionation), providing experimental support for a "
    "protective role of TPP1 in alpha-synuclein homeostasis.",
    title="TPP1 modulates alpha-synuclein aggregation (combined evidence)",
)

# Induction: two independent experimental readouts confirm TPP1 modulates aggregation.
s_agg_confocal = support(
    [tpp1_modulates_aggregation],
    tpp1_kd_increases_aggregation,
    reason=(
        "If TPP1 modulates alpha-synuclein aggregation (@tpp1_modulates_aggregation), "
        "then knocking down TPP1 should increase aggregate formation. Confocal "
        "fluorescence imaging of A53T alpha-synuclein-EGFP SH-SY5Y cells treated "
        "with PFFs shows significantly more alpha-synuclein aggregates per cell "
        "upon TPP1 knockdown vs. control (p < 0.01)."
    ),
    prior=0.85,
    background=[pff_model_definition, tpp1_knockdown_50pct, pff_no_cytotoxicity],
)

s_agg_fractionation = support(
    [tpp1_modulates_aggregation],
    tpp1_kd_increases_insoluble_fraction,
    reason=(
        "If TPP1 modulates alpha-synuclein aggregation (@tpp1_modulates_aggregation), "
        "then knocking down TPP1 should increase insoluble alpha-synuclein species. "
        "Sequential biochemical fractionation and immunoblot shows significantly "
        "increased Triton X-100-insoluble alpha-synuclein in TPP1-knockdown cells "
        "(p < 0.05)."
    ),
    prior=0.85,
    background=[pff_model_definition, tpp1_knockdown_50pct, pff_no_cytotoxicity],
)

strat_aggregation_induction = induction(
    s_agg_confocal,
    s_agg_fractionation,
    law=tpp1_modulates_aggregation,
    reason=(
        "Two independent experimental readouts in the same PFF seeding model confirm "
        "TPP1's role in alpha-synuclein aggregation: confocal imaging (aggregate count) "
        "and biochemical fractionation (insoluble species). These readouts use different "
        "detection methods (fluorescence microscopy vs. immunoblot) and measure different "
        "aspects of aggregation, providing genuinely independent confirmation. "
        "The shared experimental system (same cell line, same TPP1 knockdown, same PFF "
        "treatment) is an explicit dependency already captured via background references "
        "to @tpp1_knockdown_50pct and @pff_no_cytotoxicity."
    ),
)

# =================================================================
# 3.7 Structural modeling: TPP1-alpha-synuclein interaction
# =================================================================

alphafold_predicts_interaction = claim(
    "AlphaFold-Multimer v3 predicted a 1:1 complex between alpha-synuclein (Chain A) "
    "and TPP1 (Chain B) with high confidence in the folded TPP1 region and lower "
    "confidence across the disordered alpha-synuclein chain, consistent with the "
    "predicted alignment error (PAE) matrix.",
    title="AlphaFold predicts TPP1-alpha-synuclein complex",
    background=[alphafold_multimer_method],
    metadata={"figure": "artifacts/paper.pdf, Supplementary Fig. 4A"},
)

interface_at_catalytic_triad = claim(
    "Contact-density profiling of the AlphaFold-Multimer model identified two "
    "dominant alpha-synuclein regions -- A20-23 (E-K-T-K) and A86-95 "
    "(L-Y-V-S-K-T) -- interacting with TPP1, with additional weaker contacts near "
    "A74-77. On TPP1, the interface spans a broad interaction patch (B179-192 and "
    "extending toward residues flanking the catalytic domain, B360-361, B472-476).",
    title="Interface involves alpha-synuclein N-terminus and TPP1 catalytic region",
    metadata={"figure": "artifacts/paper.pdf, Supplementary Fig. 4B"},
)

substrate_like_binding = claim(
    "Alpha-synuclein residues A21 (K) and A22 (T) are positioned in close proximity "
    "to TPP1's catalytic triad (Ser475, Glu272, Asp360) with relaxed heavy-atom "
    "distances of A21-Ser475 = 2.95 angstrom and A22-Asp360 = 3.01 angstrom. This "
    "configuration is consistent with a substrate-like binding mode that positions "
    "the alpha-synuclein N-terminus near the catalytic pocket, facilitating "
    "proteolytic processing.",
    title="Substrate-like binding at TPP1 catalytic triad",
    metadata={"figure": "artifacts/paper.pdf, Supplementary Fig. 4C"},
)

structural_supports_proteolytic_mechanism = claim(
    "The structural predictions from AlphaFold-Multimer -- showing direct "
    "alpha-synuclein-TPP1 interaction at TPP1's catalytic triad via a substrate-like "
    "N-terminal docking -- are consistent with the biochemical results demonstrating "
    "TPP1-dependent alpha-synuclein degradation. The S53 serine-protease domain of "
    "TPP1 captures alpha-synuclein via an N-terminal docking patch at positions "
    "adjacent to the Ser475-Glu272-Asp360 catalytic pocket.",
    title="Structural model supports proteolytic clearance mechanism",
)

strat_structural_chain = support(
    [alphafold_predicts_interaction, interface_at_catalytic_triad, substrate_like_binding],
    structural_supports_proteolytic_mechanism,
    reason=(
        "Three structural observations build the case for a proteolytic mechanism: "
        "(1) AlphaFold-Multimer predicts a stable 1:1 complex between alpha-synuclein "
        "and TPP1 (@alphafold_predicts_interaction); "
        "(2) Contact-density profiling reveals the interface involves alpha-synuclein's "
        "N-terminal region (A20-23) and TPP1's catalytic domain region (B360-361, "
        "B472-476) (@interface_at_catalytic_triad); "
        "(3) Atomic distances place alpha-synuclein residues A21-A22 within ~3 angstrom "
        "of TPP1's catalytic triad residues (Ser475, Asp360), consistent with "
        "substrate-like binding (@substrate_like_binding). "
        "Together, these structural features predict that TPP1 can directly engage "
        "alpha-synuclein as a substrate for proteolytic cleavage."
    ),
    prior=0.75,
    background=[alphafold_multimer_method],
)
