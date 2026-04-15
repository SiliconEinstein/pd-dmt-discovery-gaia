# Module: motivation

### pd_definition

**QID:** `github:pd_dmt_discovery::pd_definition`
**Type:** setting
**Role:** setting
**Content:** Parkinson's disease (PD) is a progressive neurodegenerative disorder characterized by the loss of dopaminergic neurons in the substantia nigra and the accumulation of Lewy bodies composed primarily of misfolded alpha-synuclein protein.

### alpha_syn_pathology

**QID:** `github:pd_dmt_discovery::alpha_syn_pathology`
**Type:** setting
**Role:** setting
**Content:** Alpha-synuclein (alpha-syn, encoded by the SNCA gene) is a central player in PD pathogenesis. Misfolded alpha-synuclein aggregates into oligomers and fibrils that form Lewy bodies, a hallmark of PD. Preformed fibrils (PFFs) seed further aggregation in cellular and animal models.

### kg_ai_approach

**QID:** `github:pd_dmt_discovery::kg_ai_approach`
**Type:** setting
**Role:** setting
**Content:** Knowledge graph (KG)-based artificial intelligence systems integrate heterogeneous biomedical data (genes, diseases, drugs, pathways) into a unified graph structure. Link prediction algorithms on these graphs can identify novel gene-disease associations not evident from individual data sources alone.

### standigm_ask_platform

**QID:** `github:pd_dmt_discovery::standigm_ask_platform`
**Type:** setting
**Role:** setting
**Content:** Standigm ASK is a published, validated KG-based AI platform that integrates 30,888 biomedical entities (genes, diseases, drugs, pathways) and uses graph neural network-based link prediction to identify novel therapeutic targets for specified diseases.

### ora_definition

**QID:** `github:pd_dmt_discovery::ora_definition`
**Type:** setting
**Role:** setting
**Content:** Over-representation analysis (ORA) is a statistical method that tests whether a set of genes is enriched for membership in a predefined reference gene set (e.g., known PD-associated genes) beyond what would be expected by chance, using Fisher's exact test or hypergeometric distribution.

### pff_model_definition

**QID:** `github:pd_dmt_discovery::pff_model_definition`
**Type:** setting
**Role:** setting
**Content:** The preformed fibril (PFF) seeding model uses recombinant alpha-synuclein fibrils to seed intracellular aggregation in cell culture. In this study, A53T alpha-synuclein-EGFP SH-SY5Y neuroblastoma cells were treated with 250 nM PFFs for 24 hours to induce alpha-synuclein aggregation.

### rq_dmt

**QID:** `github:pd_dmt_discovery::rq_dmt`
**Type:** question
**Role:** question
**Content:** Can knowledge graph-based AI prediction, combined with multi-modal experimental validation, identify novel disease-modifying therapeutic (DMT) targets for Parkinson's disease?

### no_approved_dmt

**QID:** `github:pd_dmt_discovery::no_approved_dmt`
**Type:** claim
**Role:** orphaned
**Content:** As of 2025, there are no approved disease-modifying therapies (DMTs) for Parkinson's disease. All current PD treatments are symptomatic, primarily targeting dopamine replacement (levodopa, dopamine agonists) or symptom management, without altering the underlying neurodegenerative process.
**Prior:** 0.95
**Belief:** 0.95
**prior:** 0.95
**prior_justification:** Established clinical fact as of 2025.

### kg_advantages

**QID:** `github:pd_dmt_discovery::kg_advantages`
**Type:** claim
**Role:** orphaned
**Content:** Knowledge graph-based approaches for therapeutic target discovery offer several advantages over traditional single-data-source methods: (1) they integrate heterogeneous data types (genomic, proteomic, clinical), (2) they can identify indirect gene-disease relationships through multi-hop paths, and (3) they are not limited to known disease genes as starting points.
**Prior:** 0.75
**Belief:** 0.75
**prior:** 0.75
**prior_justification:** General advantages of KG approaches — widely acknowledged but not all claimed advantages are uniformly demonstrated.
