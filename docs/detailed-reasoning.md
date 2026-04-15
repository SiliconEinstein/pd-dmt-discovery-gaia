# pd-dmt-discovery-gaia

Gaia knowledge package formalizing So et al. (2026): TPP1 as a novel disease-modifying therapeutic target for Parkinson's disease, identified via KG-based AI prediction and validated by transcriptomic and functional assays.

## Overview

```mermaid
graph LR
    tpp1_is_novel_pd_dmt["TPP1 is a novel PD DMT target (core conclusion) (0.69)"]:::derived
    tpp1_has_proteolytic_mechanism["Structural mechanism for TPP1-mediated alpha-synuclein clearance (0.66)"]:::derived
    tpp1_protective_role["TPP1 has protective role in alpha-synuclein homeostasis (0.87)"]:::derived
    framework_is_generalizable["Framework is generalizable to other diseases (0.72)"]:::derived
    tpp1_is_novel_pd_dmt --> framework_is_generalizable
    tpp1_is_novel_pd_dmt --> tpp1_has_proteolytic_mechanism

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

## Introduction and Motivation — Parkinson's disease background, the unmet need

<a id="pd_definition"></a>

#### PD definition

📋 `pd_definition`

> Parkinson's disease (PD) is a progressive neurodegenerative disorder characterized by the loss of dopaminergic neurons in the substantia nigra and the accumulation of Lewy bodies composed primarily of misfolded alpha-synuclein protein.


<a id="alpha_syn_pathology"></a>

#### Alpha-synuclein pathology in PD

📋 `alpha_syn_pathology`

> Alpha-synuclein (alpha-syn, encoded by the SNCA gene) is a central player in PD pathogenesis. Misfolded alpha-synuclein aggregates into oligomers and fibrils that form Lewy bodies, a hallmark of PD. Preformed fibrils (PFFs) seed further aggregation in cellular and animal models.


<a id="kg_ai_approach"></a>

#### KG-AI approach for target discovery

📋 `kg_ai_approach`

> Knowledge graph (KG)-based artificial intelligence systems integrate heterogeneous biomedical data (genes, diseases, drugs, pathways) into a unified graph structure. Link prediction algorithms on these graphs can identify novel gene-disease associations not evident from individual data sources alone.


<a id="standigm_ask_platform"></a>

#### Standigm ASK platform

📋 `standigm_ask_platform`

> Standigm ASK is a published, validated KG-based AI platform that integrates 30,888 biomedical entities (genes, diseases, drugs, pathways) and uses graph neural network-based link prediction to identify novel therapeutic targets for specified diseases.


<a id="ora_definition"></a>

#### ORA definition

📋 `ora_definition`

> Over-representation analysis (ORA) is a statistical method that tests whether a set of genes is enriched for membership in a predefined reference gene set (e.g., known PD-associated genes) beyond what would be expected by chance, using Fisher's exact test or hypergeometric distribution.


<a id="pff_model_definition"></a>

#### PFF seeding model definition

📋 `pff_model_definition`

> The preformed fibril (PFF) seeding model uses recombinant alpha-synuclein fibrils to seed intracellular aggregation in cell culture. In this study, A53T alpha-synuclein-EGFP SH-SY5Y neuroblastoma cells were treated with 250 nM PFFs for 24 hours to induce alpha-synuclein aggregation.


<a id="rq_dmt"></a>

#### Research question

❓ `rq_dmt`

> Can knowledge graph-based AI prediction, combined with multi-modal experimental validation, identify novel disease-modifying therapeutic (DMT) targets for Parkinson's disease?


<a id="no_approved_dmt"></a>

#### No approved PD DMTs

📌 `no_approved_dmt`   |   Prior: 0.95   |   Belief: **0.95**

> As of 2025, there are no approved disease-modifying therapies (DMTs) for Parkinson's disease. All current PD treatments are symptomatic, primarily targeting dopamine replacement (levodopa, dopamine agonists) or symptom management, without altering the underlying neurodegenerative process.


<a id="kg_advantages"></a>

#### KG advantages for target discovery

📌 `kg_advantages`   |   Prior: 0.75   |   Belief: **0.75**

> Knowledge graph-based approaches for therapeutic target discovery offer several advantages over traditional single-data-source methods: (1) they integrate heterogeneous data types (genomic, proteomic, clinical), (2) they can identify indirect gene-disease relationships through multi-hop paths, and (3) they are not limited to known disease genes as starting points.


## Methods — KG-based target prediction pipeline, ORA enrichment analysis,

```mermaid
graph TD
    kg_ai_approach["KG-AI approach for target discovery"]:::external
    ora_definition["ORA definition"]:::external
    pd_association_genes["PD reference gene set curation"]:::setting
    alphafold_multimer_method["AlphaFold-Multimer method"]:::setting
    kg_prediction_2527_targets["KG predicts 2527 PD target candidates (0.80)"]:::premise
    ora_74_enriched["ORA identifies 74 enriched targets (0.84)"]:::derived
    novel_targets_filtered["5 novel PD target candidates identified (0.88)"]:::derived
    tpp1_eprs1_connected_to_snca["TPP1 and EPRS1 connected to SNCA in KG (0.90)"]:::premise
    tpp1_top_candidate["TPP1 selected as top candidate (0.81)"]:::derived
    tpp1_knockdown_50pct["TPP1 knockdown ~50% validated by qRT-PCR (0.90)"]:::background
    pff_no_cytotoxicity["PFF treatment non-cytotoxic (0.90)"]:::background
    strat_0(["support"]):::weak
    kg_prediction_2527_targets --> strat_0
    ora_definition -.-> strat_0
    pd_association_genes -.-> strat_0
    strat_0 --> ora_74_enriched
    strat_1(["support"]):::weak
    ora_74_enriched --> strat_1
    pd_association_genes -.-> strat_1
    strat_1 --> novel_targets_filtered
    strat_2(["support"]):::weak
    novel_targets_filtered --> strat_2
    tpp1_eprs1_connected_to_snca --> strat_2
    kg_ai_approach -.-> strat_2
    strat_2 --> tpp1_top_candidate

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

<a id="pd_association_genes"></a>

#### PD reference gene set curation

📋 `pd_association_genes`

> The PD-associated reference gene set was curated from DisGeNET (C0030567), OMIM, and PD-relevant KEGG pathways (hsa05012, hsa04728, hsa04140). Novelty was defined as absence from this curated reference set.


<a id="alphafold_multimer_method"></a>

#### AlphaFold-Multimer method

📋 `alphafold_multimer_method`

> AlphaFold-Multimer v3 was used to predict protein-protein complex structures. The method generates predicted structures with per-residue confidence scores (pLDDT) and predicted alignment error (PAE) matrices quantifying inter-chain confidence. For intrinsically disordered proteins (IDPs) like alpha-synuclein, prediction confidence is typically lower than for structured proteins.


<a id="kg_prediction_2527_targets"></a>

#### KG predicts 2527 PD target candidates

📌 `kg_prediction_2527_targets`   |   Prior: 0.80   |   Belief: **0.80**

> The Standigm ASK knowledge graph AI platform, queried with Parkinson's disease as the target disease, predicted 2,527 potential therapeutic target genes from a knowledge graph containing 30,888 biomedical entities. These predictions are based on graph neural network link prediction scores between gene nodes and the PD disease node.


<a id="ora_74_enriched"></a>

#### ORA identifies 74 enriched targets

📌 `ora_74_enriched`   |   Belief: **0.84**

> Over-representation analysis (ORA) of the 2,527 AI-predicted PD target genes against the curated PD-associated reference gene set identified 74 genes in the enriched subgraph. These 74 genes show statistically significant overlap with known PD-associated genes (Fisher's exact test), indicating the AI predictions are enriched for biologically relevant PD targets.

🔗 **support**([KG predicts 2527 PD target candidates](#kg_prediction_2527_targets))

<details><summary>Reasoning</summary>

From the 2,527 AI-predicted PD target candidates (@kg_prediction_2527_targets), over-representation analysis tests whether these genes are enriched for known PD-associated genes. The finding of 74 enriched genes is a direct statistical test applied to the KG output.

</details>


<a id="novel_targets_filtered"></a>

#### 5 novel PD target candidates identified

📌 `novel_targets_filtered`   |   Belief: **0.88**

> From the 74 ORA-enriched genes, filtering out genes already in the curated PD-associated reference set yielded 5 novel candidate genes not previously linked to PD: EPRS1 (glutamyl-prolyl-tRNA synthetase 1), TPP1 (tripeptidyl peptidase 1), PTRH2 (peptidyl-tRNA hydrolase 2), MYH9 (myosin heavy chain 9), and LARP7 (La ribonucleoprotein 7). These represent genuinely new candidates absent from DisGeNET, OMIM, and PD KEGG pathways.

🔗 **support**([ORA identifies 74 enriched targets](#ora_74_enriched))

<details><summary>Reasoning</summary>

From the 74 ORA-enriched genes (@ora_74_enriched), novelty filtering removes genes already in the PD reference set. This is a set-difference operation that yields 5 candidates. Slight uncertainty from the completeness of the reference set.

</details>


<a id="tpp1_eprs1_connected_to_snca"></a>

#### TPP1 and EPRS1 connected to SNCA in KG

📌 `tpp1_eprs1_connected_to_snca`   |   Prior: 0.90   |   Belief: **0.90**

> In the knowledge graph subgraph for the 5 novel candidates, TPP1 and EPRS1 are connected to SNCA (alpha-synuclein gene) through intermediate nodes, while PTRH2, MYH9, and LARP7 lack direct or short-path connections to SNCA. This topological feature distinguishes TPP1 and EPRS1 as candidates with closer network proximity to the central PD pathology gene.


<a id="tpp1_top_candidate"></a>

#### TPP1 selected as top candidate

📌 `tpp1_top_candidate`   |   Belief: **0.81**

> TPP1 (tripeptidyl peptidase 1) was selected as the top candidate for experimental validation based on: (1) it was among the 5 novel genes identified through KG prediction + ORA enrichment + novelty filtering, (2) it has direct network connections to SNCA in the knowledge graph, and (3) its known function as a lysosomal serine protease (implicated in CLN2/Batten disease) provides a biologically plausible link to protein clearance mechanisms relevant to alpha-synuclein homeostasis.

🔗 **support**([5 novel PD target candidates identified](#novel_targets_filtered), [TPP1 and EPRS1 connected to SNCA in KG](#tpp1_eprs1_connected_to_snca))

<details><summary>Reasoning</summary>

TPP1 was selected from the 5 novel candidates (@novel_targets_filtered) based on its KG connectivity to SNCA (@tpp1_eprs1_connected_to_snca) and its known lysosomal protease function relevant to protein clearance. The selection combines computational and biological rationale.

</details>


<a id="tpp1_knockdown_50pct"></a>

#### TPP1 knockdown ~50% validated by qRT-PCR

📌 `tpp1_knockdown_50pct`   |   Prior: 0.90   |   Belief: **0.90**

> siRNA-mediated TPP1 knockdown in A53T alpha-synuclein-EGFP SH-SY5Y cells achieved approximately 50% reduction in TPP1 mRNA expression as validated by quantitative reverse transcription PCR (qRT-PCR), confirming effective gene silencing for functional studies.


<a id="pff_no_cytotoxicity"></a>

#### PFF treatment non-cytotoxic

📌 `pff_no_cytotoxicity`   |   Prior: 0.90   |   Belief: **0.90**

> Treatment of SH-SY5Y cells with 250 nM preformed fibrils (PFFs) for 24 hours did not cause significant cytotoxicity as measured by cell viability assay, confirming that the observed alpha-synuclein aggregation phenotype is not confounded by cell death.


## Results — Transcriptomic expression analysis, functional validation of TPP1

```mermaid
graph TD
    pff_model_definition["PFF seeding model definition"]:::external
    alphafold_multimer_method["AlphaFold-Multimer method"]:::external
    tpp1_knockdown_50pct["TPP1 knockdown ~50% validated by qRT-PCR (0.90)"]:::external
    pff_no_cytotoxicity["PFF treatment non-cytotoxic (0.90)"]:::external
    snrna_expression_setup["snRNA-seq dataset and cell types"]:::setting
    tpp1_expression_elevated_all_pd_cells["TPP1 elevated across all PD cell types (snRNA-seq) (0.92)"]:::derived
    deseq2_setup["DESeq2 analysis setup for dopaminergic neurons"]:::setting
    tpp1_upregulated_late_pd["TPP1 significantly upregulated in late-stage PD neurons (0.97)"]:::derived
    tpp1_not_significant_early_pd["TPP1 not significant in early-stage PD (0.85)"]:::orphan
    tpp1_upregulation_supports_dmt["TPP1 expression pattern supports DMT relevance (0.72)"]:::derived
    tpp1_kd_increases_aggregation["TPP1 knockdown increases alpha-synuclein aggregation (confocal) (0.97)"]:::derived
    tpp1_kd_increases_insoluble_fraction["TPP1 knockdown increases insoluble alpha-synuclein (fractionation) (0.95)"]:::derived
    tpp1_modulates_aggregation["TPP1 modulates alpha-synuclein aggregation (combined evidence) (0.77)"]:::derived
    alphafold_predicts_interaction["AlphaFold predicts TPP1-alpha-synuclein complex (0.65)"]:::premise
    interface_at_catalytic_triad["Interface involves alpha-synuclein N-terminus and TPP1 catalytic region (0.60)"]:::premise
    substrate_like_binding["Substrate-like binding at TPP1 catalytic triad (0.55)"]:::premise
    structural_supports_proteolytic_mechanism["Structural model supports proteolytic clearance mechanism (0.58)"]:::derived
    strat_3(["support"]):::weak
    tpp1_upregulation_supports_dmt --> strat_3
    deseq2_setup -.-> strat_3
    strat_3 --> tpp1_upregulated_late_pd
    strat_4(["support"]):::weak
    tpp1_upregulation_supports_dmt --> strat_4
    snrna_expression_setup -.-> strat_4
    strat_4 --> tpp1_expression_elevated_all_pd_cells
    strat_6(["support"]):::weak
    tpp1_modulates_aggregation --> strat_6
    pff_model_definition -.-> strat_6
    tpp1_knockdown_50pct -.-> strat_6
    pff_no_cytotoxicity -.-> strat_6
    strat_6 --> tpp1_kd_increases_aggregation
    strat_7(["support"]):::weak
    tpp1_modulates_aggregation --> strat_7
    pff_model_definition -.-> strat_7
    tpp1_knockdown_50pct -.-> strat_7
    pff_no_cytotoxicity -.-> strat_7
    strat_7 --> tpp1_kd_increases_insoluble_fraction
    strat_9(["support"]):::weak
    alphafold_predicts_interaction --> strat_9
    interface_at_catalytic_triad --> strat_9
    substrate_like_binding --> strat_9
    alphafold_multimer_method -.-> strat_9
    strat_9 --> structural_supports_proteolytic_mechanism

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

<a id="snrna_expression_setup"></a>

#### snRNA-seq dataset and cell types

📋 `snrna_expression_setup`

> Single-nucleus RNA sequencing (snRNA-seq) data from the human substantia nigra (GSE178265) comprising eight control and seven PD samples was analyzed using the Seurat pipeline. Five major cell types were identified: astrocytes, microglia, neurons, oligodendrocytes, and oligodendrocyte precursor cells (OPCs).


<a id="tpp1_expression_elevated_all_pd_cells"></a>

#### TPP1 elevated across all PD cell types (snRNA-seq)

📌 `tpp1_expression_elevated_all_pd_cells`   |   Prior: 0.80   |   Belief: **0.92**

> Among the five predicted DMT target genes (EPRS1, TPP1, PTRH2, MYH9, LARP7), TPP1 showed consistently elevated expression across all PD cell types (astrocytes, microglia, neurons, oligodendrocytes, OPCs) compared to controls, whereas the other four genes displayed variable, cell type-dependent patterns. EPRS1 showed high expression in neurons but variable patterns in other cell types; MYH9 showed elevated expression mainly in astrocytes; PTRH2 and LARP7 showed inconsistent changes across cell types.

🔗 **support**([TPP1 expression pattern supports DMT relevance](#tpp1_upregulation_supports_dmt))

<details><summary>Reasoning</summary>

If TPP1 expression changes correlate with PD disease progression (@tpp1_upregulation_supports_dmt), we would expect elevated TPP1 across PD-affected cell types. snRNA-seq from substantia nigra shows TPP1 is consistently elevated across all five PD cell types (astrocytes, microglia, neurons, oligodendrocytes, OPCs), unlike the cell-type-variable patterns of the other four candidates.

</details>


<a id="deseq2_setup"></a>

#### DESeq2 analysis setup for dopaminergic neurons

📋 `deseq2_setup`

> Differential gene expression (DGE) analysis was performed using DESeq2 on bulk RNA-seq data from neuromelanin-positive (NM+) dopaminergic neurons isolated by laser capture microdissection from post-mortem human substantia nigra samples, comparing early-stage PD, late-stage PD, and age-matched healthy controls (Tiklova et al. dataset).


<a id="tpp1_upregulated_late_pd"></a>

#### TPP1 significantly upregulated in late-stage PD neurons

📌 `tpp1_upregulated_late_pd`   |   Prior: 0.90   |   Belief: **0.97**

> TPP1 was significantly upregulated in neuromelanin-positive dopaminergic neurons from late-stage PD patients compared to controls (adjusted p-value = 0.0026; log2 fold change = 0.35), as determined by DESeq2 analysis. No significant expression changes were observed for the other four candidate genes (EPRS1, PTRH2, MYH9, LARP7) in pairwise comparisons between late-stage PD and controls.

🔗 **support**([TPP1 expression pattern supports DMT relevance](#tpp1_upregulation_supports_dmt))

<details><summary>Reasoning</summary>

If TPP1 is genuinely relevant to PD disease progression (@tpp1_upregulation_supports_dmt), we would expect to see TPP1 upregulated in the most disease-affected neurons. DESeq2 bulk RNA-seq analysis of neuromelanin-positive dopaminergic neurons from late-stage PD confirms this prediction (adj. p = 0.0026, log2FC = 0.35).

</details>


<a id="tpp1_not_significant_early_pd"></a>

#### TPP1 not significant in early-stage PD

📌 `tpp1_not_significant_early_pd`   |   Prior: 0.85   |   Belief: **0.85**

> In early-stage PD dopaminergic neurons compared to controls, TPP1 did not show significant differential expression. No significant expression changes across either early or late PD were observed for the other four candidate genes (EPRS1, PTRH2, MYH9, LARP7), indicating that the transcriptomic signal for TPP1 is specific to late-stage disease.


<a id="tpp1_upregulation_supports_dmt"></a>

#### TPP1 expression pattern supports DMT relevance

📌 `tpp1_upregulation_supports_dmt`   |   Belief: **0.72**

> The selective upregulation of TPP1 in late-stage PD dopaminergic neurons, combined with its consistent elevation across all PD cell types in snRNA-seq, supports TPP1 as a gene of interest whose expression changes correlate with disease progression, suggesting potential relevance as a disease-modifying therapeutic target.

🔗 **induction**()

<details><summary>Reasoning</summary>

Two independent transcriptomic analyses converge on TPP1: (1) DESeq2 bulk RNA-seq shows TPP1 is significantly upregulated in late-stage PD dopaminergic neurons while the other four candidates show no change; (2) snRNA-seq from substantia nigra shows TPP1 is consistently elevated across all PD cell types. The two datasets use different technologies (bulk vs. single-nucleus), different samples, and different analytical pipelines, making them genuinely independent observations.

</details>


<a id="tpp1_kd_increases_aggregation"></a>

#### TPP1 knockdown increases alpha-synuclein aggregation (confocal)

📌 `tpp1_kd_increases_aggregation`   |   Prior: 0.90   |   Belief: **0.97**

> In the A53T alpha-synuclein-EGFP SH-SY5Y PFF seeding model, TPP1 knockdown (via siRNA, ~50% reduction) significantly increased the number of alpha-synuclein aggregates per cell compared to control siRNA-transfected cells after 24-hour PFF treatment (250 nM), as quantified by confocal fluorescence imaging (p < 0.01, mean +/- SEM from three independent experiments).

🔗 **support**([TPP1 modulates alpha-synuclein aggregation (combined evidence)](#tpp1_modulates_aggregation))

<details><summary>Reasoning</summary>

If TPP1 modulates alpha-synuclein aggregation (@tpp1_modulates_aggregation), then knocking down TPP1 should increase aggregate formation. Confocal fluorescence imaging of A53T alpha-synuclein-EGFP SH-SY5Y cells treated with PFFs shows significantly more alpha-synuclein aggregates per cell upon TPP1 knockdown vs. control (p < 0.01).

</details>


<a id="tpp1_kd_increases_insoluble_fraction"></a>

#### TPP1 knockdown increases insoluble alpha-synuclein (fractionation)

📌 `tpp1_kd_increases_insoluble_fraction`   |   Prior: 0.85   |   Belief: **0.95**

> Sequential fractionation of TPP1-knockdown SH-SY5Y cells treated with PFFs (250 nM, 24 h) revealed a significant increase in Triton X-100-insoluble alpha-synuclein compared to control cells, as quantified by immunoblot densitometry (p < 0.05). The insoluble fraction represents aggregated alpha-synuclein species resistant to mild detergent extraction.

🔗 **support**([TPP1 modulates alpha-synuclein aggregation (combined evidence)](#tpp1_modulates_aggregation))

<details><summary>Reasoning</summary>

If TPP1 modulates alpha-synuclein aggregation (@tpp1_modulates_aggregation), then knocking down TPP1 should increase insoluble alpha-synuclein species. Sequential biochemical fractionation and immunoblot shows significantly increased Triton X-100-insoluble alpha-synuclein in TPP1-knockdown cells (p < 0.05).

</details>


<a id="tpp1_modulates_aggregation"></a>

#### TPP1 modulates alpha-synuclein aggregation (combined evidence)

📌 `tpp1_modulates_aggregation`   |   Belief: **0.77**

> TPP1 modulates alpha-synuclein aggregation in the PFF seeding model: its knockdown enhances both the formation of visible alpha-synuclein aggregates (confocal imaging) and the accumulation of detergent-insoluble alpha-synuclein species (biochemical fractionation), providing experimental support for a protective role of TPP1 in alpha-synuclein homeostasis.

🔗 **induction**()

<details><summary>Reasoning</summary>

Two independent experimental readouts in the same PFF seeding model confirm TPP1's role in alpha-synuclein aggregation: confocal imaging (aggregate count) and biochemical fractionation (insoluble species). These readouts use different detection methods (fluorescence microscopy vs. immunoblot) and measure different aspects of aggregation, providing genuinely independent confirmation. The shared experimental system (same cell line, same TPP1 knockdown, same PFF treatment) is an explicit dependency already captured via background references to @tpp1_knockdown_50pct and @pff_no_cytotoxicity.

</details>


<a id="alphafold_predicts_interaction"></a>

#### AlphaFold predicts TPP1-alpha-synuclein complex

📌 `alphafold_predicts_interaction`   |   Prior: 0.65   |   Belief: **0.65**

> AlphaFold-Multimer v3 predicted a 1:1 complex between alpha-synuclein (Chain A) and TPP1 (Chain B) with high confidence in the folded TPP1 region and lower confidence across the disordered alpha-synuclein chain, consistent with the predicted alignment error (PAE) matrix.


<a id="interface_at_catalytic_triad"></a>

#### Interface involves alpha-synuclein N-terminus and TPP1 catalytic region

📌 `interface_at_catalytic_triad`   |   Prior: 0.60   |   Belief: **0.60**

> Contact-density profiling of the AlphaFold-Multimer model identified two dominant alpha-synuclein regions -- A20-23 (E-K-T-K) and A86-95 (L-Y-V-S-K-T) -- interacting with TPP1, with additional weaker contacts near A74-77. On TPP1, the interface spans a broad interaction patch (B179-192 and extending toward residues flanking the catalytic domain, B360-361, B472-476).


<a id="substrate_like_binding"></a>

#### Substrate-like binding at TPP1 catalytic triad

📌 `substrate_like_binding`   |   Prior: 0.55   |   Belief: **0.55**

> Alpha-synuclein residues A21 (K) and A22 (T) are positioned in close proximity to TPP1's catalytic triad (Ser475, Glu272, Asp360) with relaxed heavy-atom distances of A21-Ser475 = 2.95 angstrom and A22-Asp360 = 3.01 angstrom. This configuration is consistent with a substrate-like binding mode that positions the alpha-synuclein N-terminus near the catalytic pocket, facilitating proteolytic processing.


<a id="structural_supports_proteolytic_mechanism"></a>

#### Structural model supports proteolytic clearance mechanism

📌 `structural_supports_proteolytic_mechanism`   |   Belief: **0.58**

> The structural predictions from AlphaFold-Multimer -- showing direct alpha-synuclein-TPP1 interaction at TPP1's catalytic triad via a substrate-like N-terminal docking -- are consistent with the biochemical results demonstrating TPP1-dependent alpha-synuclein degradation. The S53 serine-protease domain of TPP1 captures alpha-synuclein via an N-terminal docking patch at positions adjacent to the Ser475-Glu272-Asp360 catalytic pocket.

🔗 **support**([AlphaFold predicts TPP1-alpha-synuclein complex](#alphafold_predicts_interaction), [Interface involves alpha-synuclein N-terminus and TPP1 catalytic region](#interface_at_catalytic_triad), [Substrate-like binding at TPP1 catalytic triad](#substrate_like_binding))

<details><summary>Reasoning</summary>

Three structural observations build the case for a proteolytic mechanism: (1) AlphaFold-Multimer predicts a stable 1:1 complex between alpha-synuclein and TPP1 (@alphafold_predicts_interaction); (2) Contact-density profiling reveals the interface involves alpha-synuclein's N-terminal region (A20-23) and TPP1's catalytic domain region (B360-361, B472-476) (@interface_at_catalytic_triad); (3) Atomic distances place alpha-synuclein residues A21-A22 within ~3 angstrom of TPP1's catalytic triad residues (Ser475, Asp360), consistent with substrate-like binding (@substrate_like_binding). Together, these structural features predict that TPP1 can directly engage alpha-synuclein as a substrate for proteolytic cleavage.

</details>


## Discussion and Conclusions — TPP1 as a novel disease-modifying target for PD,

```mermaid
graph TD
    alpha_syn_pathology["Alpha-synuclein pathology in PD"]:::external
    kg_ai_approach["KG-AI approach for target discovery"]:::external
    tpp1_top_candidate["TPP1 selected as top candidate (0.81)"]:::external
    tpp1_upregulated_late_pd["TPP1 significantly upregulated in late-stage PD neurons (0.97)"]:::external
    tpp1_upregulation_supports_dmt["TPP1 expression pattern supports DMT relevance (0.72)"]:::external
    tpp1_modulates_aggregation["TPP1 modulates alpha-synuclein aggregation (combined evidence) (0.77)"]:::external
    structural_supports_proteolytic_mechanism["Structural model supports proteolytic clearance mechanism (0.58)"]:::external
    tpp1_is_novel_pd_dmt["TPP1 is a novel PD DMT target (core conclusion) (0.69)"]:::derived
    tpp1_has_proteolytic_mechanism["Structural mechanism for TPP1-mediated alpha-synuclein clearance (0.66)"]:::derived
    tpp1_protective_role["TPP1 has protective role in alpha-synuclein homeostasis (0.87)"]:::derived
    obs_tpp1_selective_pattern["TPP1 selective upregulation and functional effect (1.00)"]:::derived
    alt_nonspecific_stress["Alternative: non-specific lysosomal stress response (0.42)"]:::premise
    pred_protective_selectivity["Prediction: compensatory protection (1.00)"]:::premise
    pred_stress_broad_effects["Prediction: non-specific stress (1.00)"]:::premise
    framework_is_generalizable["Framework is generalizable to other diseases (0.72)"]:::derived
    limitation_in_vitro_only["Limitation: in vitro validation only (0.95)"]:::orphan
    limitation_single_cell_line["Limitation: single cell line with A53T mutation (0.95)"]:::orphan
    strat_2(["support"]):::weak
    kg_ai_approach -.-> strat_2
    strat_2 --> tpp1_top_candidate
    strat_3(["support"]):::weak
    tpp1_upregulation_supports_dmt --> strat_3
    strat_3 --> tpp1_upregulated_late_pd
    strat_10(["support"]):::weak
    tpp1_top_candidate --> strat_10
    tpp1_upregulation_supports_dmt --> strat_10
    tpp1_modulates_aggregation --> strat_10
    alpha_syn_pathology -.-> strat_10
    strat_10 --> tpp1_is_novel_pd_dmt
    strat_11(["support"]):::weak
    tpp1_is_novel_pd_dmt --> strat_11
    structural_supports_proteolytic_mechanism --> strat_11
    strat_11 --> tpp1_has_proteolytic_mechanism
    strat_12(["support"]):::weak
    tpp1_upregulated_late_pd --> strat_12
    tpp1_modulates_aggregation --> strat_12
    alpha_syn_pathology -.-> strat_12
    strat_12 --> tpp1_protective_role
    strat_13(["support"]):::weak
    tpp1_protective_role --> strat_13
    strat_13 --> obs_tpp1_selective_pattern
    strat_14(["support"]):::weak
    alt_nonspecific_stress --> strat_14
    strat_14 --> obs_tpp1_selective_pattern
    strat_17(["support"]):::weak
    tpp1_is_novel_pd_dmt --> strat_17
    kg_ai_approach -.-> strat_17
    strat_17 --> framework_is_generalizable

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

<a id="tpp1_is_novel_pd_dmt"></a>

#### TPP1 is a novel PD DMT target (core conclusion) ★

📌 `tpp1_is_novel_pd_dmt`   |   Belief: **0.69**

> TPP1 (tripeptidyl peptidase 1) is a previously underappreciated and mechanistically plausible disease-modifying therapeutic (DMT) target for Parkinson's disease. This conclusion is supported by convergent evidence from: (1) AI-based knowledge graph prediction and subgraph enrichment analysis identifying TPP1 as a top novel candidate, (2) transcriptomic upregulation selectively in late-stage PD dopaminergic neurons, and (3) functional validation showing TPP1 knockdown increases alpha-synuclein aggregation in vitro.

🔗 **support**([TPP1 selected as top candidate](#tpp1_top_candidate), [TPP1 expression pattern supports DMT relevance](#tpp1_upregulation_supports_dmt), [TPP1 modulates alpha-synuclein aggregation (combined evidence)](#tpp1_modulates_aggregation))

<details><summary>Reasoning</summary>

Three converging lines of evidence support TPP1 as a novel PD DMT target: (1) The Standigm ASK KG-based AI model predicted TPP1 as a top candidate with subgraph enrichment connecting it to PD and SNCA (@tpp1_top_candidate); (2) Two independent transcriptomic datasets show TPP1 is selectively upregulated in PD across cell types and in late-stage dopaminergic neurons (@tpp1_upregulation_supports_dmt); (3) PFF seeding model demonstrates TPP1 knockdown increases alpha-synuclein aggregation by both imaging and biochemical readouts (@tpp1_modulates_aggregation).

</details>


<a id="tpp1_has_proteolytic_mechanism"></a>

#### Structural mechanism for TPP1-mediated alpha-synuclein clearance ★

📌 `tpp1_has_proteolytic_mechanism`   |   Belief: **0.66**

> AlphaFold-Multimer structural modeling provides a mechanistic explanation for TPP1's role: it predicts a direct TPP1-alpha-synuclein interaction at the catalytic triad (Ser475-Glu272-Asp360) with substrate-like binding geometry, consistent with proteolytic clearance of alpha-synuclein by TPP1's serine protease activity.

🔗 **support**([TPP1 is a novel PD DMT target (core conclusion)](#tpp1_is_novel_pd_dmt), [Structural model supports proteolytic clearance mechanism](#structural_supports_proteolytic_mechanism))

<details><summary>Reasoning</summary>

Given that TPP1 modulates alpha-synuclein aggregation (@tpp1_is_novel_pd_dmt), the AlphaFold structural prediction of a substrate-like interaction at the catalytic triad (@structural_supports_proteolytic_mechanism) provides a plausible proteolytic mechanism explaining how TPP1 facilitates alpha-synuclein clearance.

</details>


<a id="tpp1_protective_role"></a>

#### TPP1 has protective role in alpha-synuclein homeostasis ★

📌 `tpp1_protective_role`   |   Belief: **0.87**

> TPP1 plays a protective role in alpha-synuclein homeostasis: its expression is upregulated in PD (possibly as a compensatory response to increasing alpha-synuclein pathology), and its loss-of-function (knockdown) leads to increased alpha-synuclein aggregation. This is consistent with TPP1's known function as a lysosomal serine protease involved in protein clearance, specifically neuronal ceroid lipofuscinosis (CLN2 disease) when mutated.

🔗 **support**([TPP1 significantly upregulated in late-stage PD neurons](#tpp1_upregulated_late_pd), [TPP1 modulates alpha-synuclein aggregation (combined evidence)](#tpp1_modulates_aggregation))

<details><summary>Reasoning</summary>

The protective role of TPP1 is inferred from two complementary observations: (1) TPP1 expression is upregulated in late-stage PD dopaminergic neurons (@tpp1_upregulated_late_pd), suggesting a compensatory upregulation in response to increasing alpha-synuclein pathology; (2) When TPP1 is knocked down, alpha-synuclein aggregation increases (@tpp1_modulates_aggregation), demonstrating that TPP1 normally suppresses aggregation.

</details>


<a id="obs_tpp1_selective_pattern"></a>

#### TPP1 selective upregulation and functional effect

📌 `obs_tpp1_selective_pattern`   |   Prior: 0.90   |   Belief: **1.00**

> TPP1 shows a selective pattern distinguishing it from the other 4 novel candidates: (1) only TPP1 is significantly upregulated in late-stage PD dopaminergic neurons (the other 4 are not); (2) TPP1 knockdown specifically increases alpha-synuclein aggregation without general cytotoxicity. This selectivity requires an explanation beyond the raw experimental observations.

🔗 **support**([Alternative: non-specific lysosomal stress response](#alt_nonspecific_stress))

<details><summary>Reasoning</summary>

If @alt_nonspecific_stress is correct, TPP1 upregulation is merely part of a general lysosomal stress response. This poorly explains why TPP1 alone among the 5 candidates shows significant upregulation, and why the knockdown effect is specific to aggregation without broader lysosomal dysfunction markers.

</details>


<a id="alt_nonspecific_stress"></a>

#### Alternative: non-specific lysosomal stress response

📌 `alt_nonspecific_stress`   |   Prior: 0.35   |   Belief: **0.42**

> TPP1 upregulation in PD is a non-specific consequence of lysosomal stress. Many lysosomal genes are dysregulated in neurodegeneration, and TPP1 upregulation may reflect general lysosomal dysfunction without implying a specific protective role against alpha-synuclein. The knockdown-induced aggregation increase could be an indirect effect of impaired autophagy rather than loss of a dedicated clearance mechanism.


<a id="pred_protective_selectivity"></a>

#### Prediction: compensatory protection

📌 `pred_protective_selectivity`   |   Prior: 0.90   |   Belief: **1.00**

> The compensatory protection hypothesis predicts: (1) selective upregulation of TPP1 among candidate genes, reflecting a targeted cellular response to alpha-synuclein burden rather than broad lysosomal activation; (2) specific increase in alpha-synuclein aggregation upon TPP1 knockdown, consistent with loss of a dedicated clearance mechanism.


<a id="pred_stress_broad_effects"></a>

#### Prediction: non-specific stress

📌 `pred_stress_broad_effects`   |   Prior: 0.85   |   Belief: **1.00**

> The non-specific stress hypothesis predicts: (1) broad upregulation of multiple lysosomal genes rather than selective TPP1 elevation; (2) TPP1 knockdown would cause general lysosomal dysfunction markers alongside aggregation changes, rather than an isolated aggregation phenotype.


<a id="framework_is_generalizable"></a>

#### Framework is generalizable to other diseases ★

📌 `framework_is_generalizable`   |   Belief: **0.72**

> The integrative framework combining knowledge graph-based AI prediction with subgraph-level enrichment analysis, followed by multi-modal experimental validation (transcriptomic, cellular, biochemical, structural), provides a generalizable strategy for therapeutic target identification applicable to diverse disease contexts beyond PD. The framework does not require disease-specific training or additional experimental datasets.

🔗 **support**([TPP1 is a novel PD DMT target (core conclusion)](#tpp1_is_novel_pd_dmt))

<details><summary>Reasoning</summary>

The successful identification and validation of TPP1 as a novel PD DMT target (@tpp1_is_novel_pd_dmt) demonstrates the framework's viability. Since the Standigm ASK platform is a general-purpose KG-based AI (not PD-specific), and ORA-based subgraph enrichment is disease-agnostic (requiring only a curated reference gene set for the target disease), the framework can be applied to other diseases by substituting the disease query terms and reference gene set.

</details>


<a id="limitation_in_vitro_only"></a>

#### Limitation: in vitro validation only

📌 `limitation_in_vitro_only`   |   Prior: 0.95   |   Belief: **0.95**

> The experimental validation of TPP1's role in alpha-synuclein aggregation was performed exclusively in an in vitro PFF seeding model using SH-SY5Y neuroblastoma cells. In vivo validation in animal models and clinical relevance in human PD patients remain to be demonstrated.


<a id="limitation_single_cell_line"></a>

#### Limitation: single cell line with A53T mutation

📌 `limitation_single_cell_line`   |   Prior: 0.95   |   Belief: **0.95**

> Validation was performed in a single cell line (A53T alpha-synuclein-EGFP SH-SY5Y), which carries a familial PD mutation (A53T). Results may not generalize to wild-type alpha-synuclein or primary neuronal cultures.


## Inference Results

**BP converged:** True (2 iterations)

| Label | Type | Prior | Belief | Role |
|-------|------|-------|--------|------|
| [alt_nonspecific_stress](#alt_nonspecific_stress) | claim | 0.35 | 0.4208 | independent |
| [substrate_like_binding](#substrate_like_binding) | claim | 0.55 | 0.5500 | independent |
| [structural_supports_proteolytic_mechanism](#structural_supports_proteolytic_mechanism) | claim | — | 0.5805 | derived |
| [interface_at_catalytic_triad](#interface_at_catalytic_triad) | claim | 0.60 | 0.6000 | independent |
| [alphafold_predicts_interaction](#alphafold_predicts_interaction) | claim | 0.65 | 0.6500 | independent |
| [tpp1_has_proteolytic_mechanism](#tpp1_has_proteolytic_mechanism) | claim | — | 0.6599 | derived |
| [tpp1_is_novel_pd_dmt](#tpp1_is_novel_pd_dmt) | claim | — | 0.6899 | derived |
| [tpp1_upregulation_supports_dmt](#tpp1_upregulation_supports_dmt) | claim | — | 0.7156 | derived |
| [framework_is_generalizable](#framework_is_generalizable) | claim | — | 0.7238 | derived |
| [kg_advantages](#kg_advantages) | claim | 0.75 | 0.7500 | orphaned |
| [tpp1_modulates_aggregation](#tpp1_modulates_aggregation) | claim | — | 0.7667 | derived |
| [kg_prediction_2527_targets](#kg_prediction_2527_targets) | claim | 0.80 | 0.8000 | independent |
| [tpp1_top_candidate](#tpp1_top_candidate) | claim | — | 0.8148 | derived |
| [ora_74_enriched](#ora_74_enriched) | claim | — | 0.8393 | derived |
| [tpp1_not_significant_early_pd](#tpp1_not_significant_early_pd) | claim | 0.85 | 0.8500 | orphaned |
| [tpp1_protective_role](#tpp1_protective_role) | claim | — | 0.8676 | derived |
| [novel_targets_filtered](#novel_targets_filtered) | claim | — | 0.8769 | derived |
| [pff_no_cytotoxicity](#pff_no_cytotoxicity) | claim | 0.90 | 0.9000 | background |
| [tpp1_eprs1_connected_to_snca](#tpp1_eprs1_connected_to_snca) | claim | 0.90 | 0.9000 | independent |
| [tpp1_knockdown_50pct](#tpp1_knockdown_50pct) | claim | 0.90 | 0.9000 | background |
| [tpp1_expression_elevated_all_pd_cells](#tpp1_expression_elevated_all_pd_cells) | claim | 0.80 | 0.9236 | derived |
| [limitation_in_vitro_only](#limitation_in_vitro_only) | claim | 0.95 | 0.9500 | orphaned |
| [limitation_single_cell_line](#limitation_single_cell_line) | claim | 0.95 | 0.9500 | orphaned |
| [no_approved_dmt](#no_approved_dmt) | claim | 0.95 | 0.9500 | orphaned |
| [tpp1_kd_increases_insoluble_fraction](#tpp1_kd_increases_insoluble_fraction) | claim | 0.85 | 0.9541 | derived |
| [tpp1_kd_increases_aggregation](#tpp1_kd_increases_aggregation) | claim | 0.90 | 0.9697 | derived |
| [tpp1_upregulated_late_pd](#tpp1_upregulated_late_pd) | claim | 0.90 | 0.9699 | derived |
| [pred_stress_broad_effects](#pred_stress_broad_effects) | claim | 0.85 | 0.9993 | independent |
| [pred_protective_selectivity](#pred_protective_selectivity) | claim | 0.90 | 0.9995 | independent |
| [obs_tpp1_selective_pattern](#obs_tpp1_selective_pattern) | claim | 0.90 | 0.9996 | derived |
