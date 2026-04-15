# Module: s3_results

### snrna_expression_setup

**QID:** `github:pd_dmt_discovery::snrna_expression_setup`
**Type:** setting
**Role:** setting
**Content:** Single-nucleus RNA sequencing (snRNA-seq) data from the human substantia nigra (GSE178265) comprising eight control and seven PD samples was analyzed using the Seurat pipeline. Five major cell types were identified: astrocytes, microglia, neurons, oligodendrocytes, and oligodendrocyte precursor cells (OPCs).

### tpp1_expression_elevated_all_pd_cells

**QID:** `github:pd_dmt_discovery::tpp1_expression_elevated_all_pd_cells`
**Type:** claim
**Role:** derived
**Content:** Among the five predicted DMT target genes (EPRS1, TPP1, PTRH2, MYH9, LARP7), TPP1 showed consistently elevated expression across all PD cell types (astrocytes, microglia, neurons, oligodendrocytes, OPCs) compared to controls, whereas the other four genes displayed variable, cell type-dependent patterns. EPRS1 showed high expression in neurons but variable patterns in other cell types; MYH9 showed elevated expression mainly in astrocytes; PTRH2 and LARP7 showed inconsistent changes across cell types.
**Prior:** 0.80
**Belief:** 0.92
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::tpp1_upregulation_supports_dmt`
**figure:** artifacts/paper.pdf, Fig. 4B
**prior:** 0.8
**prior_justification:** snRNA-seq expression analysis from GSE178265 (8 control, 7 PD samples). Moderate sample size. Consistent elevation across all cell types in dot plot but without individual cell-type statistical tests.
**gaia:** {'provenance': {'referenced_claims': ['tpp1_upregulation_supports_dmt']}}

### deseq2_setup

**QID:** `github:pd_dmt_discovery::deseq2_setup`
**Type:** setting
**Role:** setting
**Content:** Differential gene expression (DGE) analysis was performed using DESeq2 on bulk RNA-seq data from neuromelanin-positive (NM+) dopaminergic neurons isolated by laser capture microdissection from post-mortem human substantia nigra samples, comparing early-stage PD, late-stage PD, and age-matched healthy controls (Tiklova et al. dataset).

### tpp1_upregulated_late_pd

**QID:** `github:pd_dmt_discovery::tpp1_upregulated_late_pd`
**Type:** claim
**Role:** derived
**Content:** TPP1 was significantly upregulated in neuromelanin-positive dopaminergic neurons from late-stage PD patients compared to controls (adjusted p-value = 0.0026; log2 fold change = 0.35), as determined by DESeq2 analysis. No significant expression changes were observed for the other four candidate genes (EPRS1, PTRH2, MYH9, LARP7) in pairwise comparisons between late-stage PD and controls.
**Prior:** 0.90
**Belief:** 0.97
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::tpp1_upregulation_supports_dmt`
**figure:** artifacts/paper.pdf, Fig. 5A-B
**prior:** 0.9
**prior_justification:** DESeq2 analysis with adjusted p = 0.0026 and log2FC = 0.35. Strong statistical evidence from laser-captured dopaminergic neurons. Specificity to TPP1 (other 4 candidates not significant) strengthens the finding.
**gaia:** {'provenance': {'referenced_claims': ['tpp1_upregulation_supports_dmt']}}
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_protective_role`

### tpp1_not_significant_early_pd

**QID:** `github:pd_dmt_discovery::tpp1_not_significant_early_pd`
**Type:** claim
**Role:** orphaned
**Content:** In early-stage PD dopaminergic neurons compared to controls, TPP1 did not show significant differential expression. No significant expression changes across either early or late PD were observed for the other four candidate genes (EPRS1, PTRH2, MYH9, LARP7), indicating that the transcriptomic signal for TPP1 is specific to late-stage disease.
**Prior:** 0.85
**Belief:** 0.85
**figure:** artifacts/paper.pdf, Supplementary Fig. 1
**prior:** 0.85
**prior_justification:** Negative result from DESeq2 analysis. Well-powered statistical test (same dataset as the positive late-stage finding).

### tpp1_upregulation_supports_dmt

**QID:** `github:pd_dmt_discovery::tpp1_upregulation_supports_dmt`
**Type:** claim
**Role:** derived
**Content:** The selective upregulation of TPP1 in late-stage PD dopaminergic neurons, combined with its consistent elevation across all PD cell types in snRNA-seq, supports TPP1 as a gene of interest whose expression changes correlate with disease progression, suggesting potential relevance as a disease-modifying therapeutic target.
**Belief:** 0.72
**Derived from:** induction
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_upregulated_late_pd`; support -> `github:pd_dmt_discovery::tpp1_expression_elevated_all_pd_cells`; support -> `github:pd_dmt_discovery::tpp1_is_novel_pd_dmt`

### github:pd_dmt_discovery::_anon_000

**QID:** `github:pd_dmt_discovery::_anon_000`
**Type:** claim
**Role:** orphaned
**Content:** Are observations independent? Do they support the same law?
**Belief:** 0.50
**helper_kind:** composition_validity
**generated:** True
**warrant:** Two independent transcriptomic analyses converge on TPP1: (1) DESeq2 bulk RNA-seq shows TPP1 is significantly upregulated in late-stage PD dopaminergic neurons while the other four candidates show no change; (2) snRNA-seq from substantia nigra shows TPP1 is consistently elevated across all PD cell types. The two datasets use different technologies (bulk vs. single-nucleus), different samples, and different analytical pipelines, making them genuinely independent observations.

### tpp1_kd_increases_aggregation

**QID:** `github:pd_dmt_discovery::tpp1_kd_increases_aggregation`
**Type:** claim
**Role:** derived
**Content:** In the A53T alpha-synuclein-EGFP SH-SY5Y PFF seeding model, TPP1 knockdown (via siRNA, ~50% reduction) significantly increased the number of alpha-synuclein aggregates per cell compared to control siRNA-transfected cells after 24-hour PFF treatment (250 nM), as quantified by confocal fluorescence imaging (p < 0.01, mean +/- SEM from three independent experiments).
**Prior:** 0.90
**Belief:** 0.97
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::tpp1_modulates_aggregation`
**figure:** artifacts/paper.pdf, Fig. 6A-B
**prior:** 0.9
**prior_justification:** Direct experimental observation: confocal imaging quantification of alpha-synuclein aggregates. Statistical significance p < 0.01, mean +/- SEM from three independent experiments.
**gaia:** {'provenance': {'referenced_claims': ['tpp1_modulates_aggregation']}}

### tpp1_kd_increases_insoluble_fraction

**QID:** `github:pd_dmt_discovery::tpp1_kd_increases_insoluble_fraction`
**Type:** claim
**Role:** derived
**Content:** Sequential fractionation of TPP1-knockdown SH-SY5Y cells treated with PFFs (250 nM, 24 h) revealed a significant increase in Triton X-100-insoluble alpha-synuclein compared to control cells, as quantified by immunoblot densitometry (p < 0.05). The insoluble fraction represents aggregated alpha-synuclein species resistant to mild detergent extraction.
**Prior:** 0.85
**Belief:** 0.95
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::tpp1_modulates_aggregation`
**figure:** artifacts/paper.pdf, Fig. 6C-D
**prior:** 0.85
**prior_justification:** Biochemical fractionation with immunoblot densitometry. Statistical significance p < 0.05. Independent of imaging readout but same cell system.
**gaia:** {'provenance': {'referenced_claims': ['tpp1_modulates_aggregation']}}

### tpp1_modulates_aggregation

**QID:** `github:pd_dmt_discovery::tpp1_modulates_aggregation`
**Type:** claim
**Role:** derived
**Content:** TPP1 modulates alpha-synuclein aggregation in the PFF seeding model: its knockdown enhances both the formation of visible alpha-synuclein aggregates (confocal imaging) and the accumulation of detergent-insoluble alpha-synuclein species (biochemical fractionation), providing experimental support for a protective role of TPP1 in alpha-synuclein homeostasis.
**Belief:** 0.77
**Derived from:** induction
**gaia:** {'provenance': {'referenced_claims': ['pff_no_cytotoxicity', 'tpp1_knockdown_50pct']}}
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_kd_increases_aggregation`; support -> `github:pd_dmt_discovery::tpp1_kd_increases_insoluble_fraction`; support -> `github:pd_dmt_discovery::tpp1_is_novel_pd_dmt`; support -> `github:pd_dmt_discovery::tpp1_protective_role`

### github:pd_dmt_discovery::_anon_001

**QID:** `github:pd_dmt_discovery::_anon_001`
**Type:** claim
**Role:** orphaned
**Content:** Are observations independent? Do they support the same law?
**Belief:** 0.50
**helper_kind:** composition_validity
**generated:** True
**warrant:** Two independent experimental readouts in the same PFF seeding model confirm TPP1's role in alpha-synuclein aggregation: confocal imaging (aggregate count) and biochemical fractionation (insoluble species). These readouts use different detection methods (fluorescence microscopy vs. immunoblot) and measure different aspects of aggregation, providing genuinely independent confirmation. The shared experimental system (same cell line, same TPP1 knockdown, same PFF treatment) is an explicit dependency already captured via background references to @tpp1_knockdown_50pct and @pff_no_cytotoxicity.

### alphafold_predicts_interaction

**QID:** `github:pd_dmt_discovery::alphafold_predicts_interaction`
**Type:** claim
**Role:** independent
**Content:** AlphaFold-Multimer v3 predicted a 1:1 complex between alpha-synuclein (Chain A) and TPP1 (Chain B) with high confidence in the folded TPP1 region and lower confidence across the disordered alpha-synuclein chain, consistent with the predicted alignment error (PAE) matrix.
**Prior:** 0.65
**Belief:** 0.65
**figure:** artifacts/paper.pdf, Supplementary Fig. 4A
**prior:** 0.65
**prior_justification:** AlphaFold-Multimer predictions for IDPs like alpha-synuclein are less reliable. PAE shows high confidence only in TPP1 region. Computational prediction only, no experimental validation of the complex.
**Referenced by:** support -> `github:pd_dmt_discovery::structural_supports_proteolytic_mechanism`

### interface_at_catalytic_triad

**QID:** `github:pd_dmt_discovery::interface_at_catalytic_triad`
**Type:** claim
**Role:** independent
**Content:** Contact-density profiling of the AlphaFold-Multimer model identified two dominant alpha-synuclein regions -- A20-23 (E-K-T-K) and A86-95 (L-Y-V-S-K-T) -- interacting with TPP1, with additional weaker contacts near A74-77. On TPP1, the interface spans a broad interaction patch (B179-192 and extending toward residues flanking the catalytic domain, B360-361, B472-476).
**Prior:** 0.60
**Belief:** 0.60
**figure:** artifacts/paper.pdf, Supplementary Fig. 4B
**prior:** 0.6
**prior_justification:** Contact-density profiling from an AlphaFold model. Confidence conditioned on model accuracy. The interface mapping is computational analysis of a computational prediction — double uncertainty.
**Referenced by:** support -> `github:pd_dmt_discovery::structural_supports_proteolytic_mechanism`

### substrate_like_binding

**QID:** `github:pd_dmt_discovery::substrate_like_binding`
**Type:** claim
**Role:** independent
**Content:** Alpha-synuclein residues A21 (K) and A22 (T) are positioned in close proximity to TPP1's catalytic triad (Ser475, Glu272, Asp360) with relaxed heavy-atom distances of A21-Ser475 = 2.95 angstrom and A22-Asp360 = 3.01 angstrom. This configuration is consistent with a substrate-like binding mode that positions the alpha-synuclein N-terminus near the catalytic pocket, facilitating proteolytic processing.
**Prior:** 0.55
**Belief:** 0.55
**figure:** artifacts/paper.pdf, Supplementary Fig. 4C
**prior:** 0.55
**prior_justification:** Atomic distances ~3 angstrom within substrate-binding range, but from a computational model of an IDP. Consistent interpretation but not confirmed by mutagenesis, crosslinking, or enzymatic activity assays.
**Referenced by:** support -> `github:pd_dmt_discovery::structural_supports_proteolytic_mechanism`

### structural_supports_proteolytic_mechanism

**QID:** `github:pd_dmt_discovery::structural_supports_proteolytic_mechanism`
**Type:** claim
**Role:** derived
**Content:** The structural predictions from AlphaFold-Multimer -- showing direct alpha-synuclein-TPP1 interaction at TPP1's catalytic triad via a substrate-like N-terminal docking -- are consistent with the biochemical results demonstrating TPP1-dependent alpha-synuclein degradation. The S53 serine-protease domain of TPP1 captures alpha-synuclein via an N-terminal docking patch at positions adjacent to the Ser475-Glu272-Asp360 catalytic pocket.
**Belief:** 0.58
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::alphafold_predicts_interaction`, `github:pd_dmt_discovery::interface_at_catalytic_triad`, `github:pd_dmt_discovery::substrate_like_binding`
**gaia:** {'provenance': {'referenced_claims': ['alphafold_predicts_interaction', 'interface_at_catalytic_triad', 'substrate_like_binding']}}
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_has_proteolytic_mechanism`
