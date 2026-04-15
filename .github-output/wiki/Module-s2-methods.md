# Module: s2_methods

### pd_association_genes

**QID:** `github:pd_dmt_discovery::pd_association_genes`
**Type:** setting
**Role:** setting
**Content:** The PD-associated reference gene set was curated from DisGeNET (C0030567), OMIM, and PD-relevant KEGG pathways (hsa05012, hsa04728, hsa04140). Novelty was defined as absence from this curated reference set.

### alphafold_multimer_method

**QID:** `github:pd_dmt_discovery::alphafold_multimer_method`
**Type:** setting
**Role:** setting
**Content:** AlphaFold-Multimer v3 was used to predict protein-protein complex structures. The method generates predicted structures with per-residue confidence scores (pLDDT) and predicted alignment error (PAE) matrices quantifying inter-chain confidence. For intrinsically disordered proteins (IDPs) like alpha-synuclein, prediction confidence is typically lower than for structured proteins.

### kg_prediction_2527_targets

**QID:** `github:pd_dmt_discovery::kg_prediction_2527_targets`
**Type:** claim
**Role:** independent
**Content:** The Standigm ASK knowledge graph AI platform, queried with Parkinson's disease as the target disease, predicted 2,527 potential therapeutic target genes from a knowledge graph containing 30,888 biomedical entities. These predictions are based on graph neural network link prediction scores between gene nodes and the PD disease node.
**Prior:** 0.80
**Belief:** 0.80
**figure:** artifacts/paper.pdf, Fig. 2
**prior:** 0.8
**prior_justification:** Standigm ASK is a published, validated KG-AI platform. The prediction of 2527 targets is a reproducible computational result. Slight uncertainty from platform parameter choices and KG completeness.
**Referenced by:** support -> `github:pd_dmt_discovery::ora_74_enriched`

### ora_74_enriched

**QID:** `github:pd_dmt_discovery::ora_74_enriched`
**Type:** claim
**Role:** derived
**Content:** Over-representation analysis (ORA) of the 2,527 AI-predicted PD target genes against the curated PD-associated reference gene set identified 74 genes in the enriched subgraph. These 74 genes show statistically significant overlap with known PD-associated genes (Fisher's exact test), indicating the AI predictions are enriched for biologically relevant PD targets.
**Belief:** 0.84
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::kg_prediction_2527_targets`
**figure:** artifacts/paper.pdf, Fig. 3A
**gaia:** {'provenance': {'referenced_claims': ['kg_prediction_2527_targets']}}
**Referenced by:** support -> `github:pd_dmt_discovery::novel_targets_filtered`

### novel_targets_filtered

**QID:** `github:pd_dmt_discovery::novel_targets_filtered`
**Type:** claim
**Role:** derived
**Content:** From the 74 ORA-enriched genes, filtering out genes already in the curated PD-associated reference set yielded 5 novel candidate genes not previously linked to PD: EPRS1 (glutamyl-prolyl-tRNA synthetase 1), TPP1 (tripeptidyl peptidase 1), PTRH2 (peptidyl-tRNA hydrolase 2), MYH9 (myosin heavy chain 9), and LARP7 (La ribonucleoprotein 7). These represent genuinely new candidates absent from DisGeNET, OMIM, and PD KEGG pathways.
**Belief:** 0.88
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::ora_74_enriched`
**figure:** artifacts/paper.pdf, Fig. 3B
**gaia:** {'provenance': {'referenced_claims': ['ora_74_enriched']}}
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_top_candidate`

### tpp1_eprs1_connected_to_snca

**QID:** `github:pd_dmt_discovery::tpp1_eprs1_connected_to_snca`
**Type:** claim
**Role:** independent
**Content:** In the knowledge graph subgraph for the 5 novel candidates, TPP1 and EPRS1 are connected to SNCA (alpha-synuclein gene) through intermediate nodes, while PTRH2, MYH9, and LARP7 lack direct or short-path connections to SNCA. This topological feature distinguishes TPP1 and EPRS1 as candidates with closer network proximity to the central PD pathology gene.
**Prior:** 0.90
**Belief:** 0.90
**figure:** artifacts/paper.pdf, Fig. 3C
**prior:** 0.9
**prior_justification:** Direct observation from the knowledge graph structure (Fig. 3). The connection exists or doesn't — high confidence. Minor uncertainty from KG curation quality.
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_top_candidate`

### tpp1_top_candidate

**QID:** `github:pd_dmt_discovery::tpp1_top_candidate`
**Type:** claim
**Role:** derived
**Content:** TPP1 (tripeptidyl peptidase 1) was selected as the top candidate for experimental validation based on: (1) it was among the 5 novel genes identified through KG prediction + ORA enrichment + novelty filtering, (2) it has direct network connections to SNCA in the knowledge graph, and (3) its known function as a lysosomal serine protease (implicated in CLN2/Batten disease) provides a biologically plausible link to protein clearance mechanisms relevant to alpha-synuclein homeostasis.
**Belief:** 0.81
**Derived from:** support
**Premises:** `github:pd_dmt_discovery::novel_targets_filtered`, `github:pd_dmt_discovery::tpp1_eprs1_connected_to_snca`
**gaia:** {'provenance': {'referenced_claims': ['novel_targets_filtered', 'tpp1_eprs1_connected_to_snca']}}
**Referenced by:** support -> `github:pd_dmt_discovery::tpp1_is_novel_pd_dmt`

### tpp1_knockdown_50pct

**QID:** `github:pd_dmt_discovery::tpp1_knockdown_50pct`
**Type:** claim
**Role:** background
**Content:** siRNA-mediated TPP1 knockdown in A53T alpha-synuclein-EGFP SH-SY5Y cells achieved approximately 50% reduction in TPP1 mRNA expression as validated by quantitative reverse transcription PCR (qRT-PCR), confirming effective gene silencing for functional studies.
**Prior:** 0.90
**Belief:** 0.90
**figure:** artifacts/paper.pdf, Fig. 6A
**prior:** 0.9
**prior_justification:** qRT-PCR validated ~50% knockdown — standard, reliable technique.

### pff_no_cytotoxicity

**QID:** `github:pd_dmt_discovery::pff_no_cytotoxicity`
**Type:** claim
**Role:** background
**Content:** Treatment of SH-SY5Y cells with 250 nM preformed fibrils (PFFs) for 24 hours did not cause significant cytotoxicity as measured by cell viability assay, confirming that the observed alpha-synuclein aggregation phenotype is not confounded by cell death.
**Prior:** 0.90
**Belief:** 0.90
**prior:** 0.9
**prior_justification:** Cell viability assay at 250 nM PFF for 24h — straightforward measurement.
