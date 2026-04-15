"""Introduction and Motivation — Parkinson's disease background, the unmet need
for disease-modifying therapies, and the knowledge-graph AI approach.

Covers Section 1 of So et al. (2026).
"""

from gaia.lang import claim, setting, question

# =================================================================
# Background settings (unquestionable context)
# =================================================================

pd_definition = setting(
    "Parkinson's disease (PD) is a progressive neurodegenerative disorder "
    "characterized by the loss of dopaminergic neurons in the substantia nigra "
    "and the accumulation of Lewy bodies composed primarily of misfolded "
    "alpha-synuclein protein.",
    title="PD definition",
)

alpha_syn_pathology = setting(
    "Alpha-synuclein (alpha-syn, encoded by the SNCA gene) is a central player "
    "in PD pathogenesis. Misfolded alpha-synuclein aggregates into oligomers and "
    "fibrils that form Lewy bodies, a hallmark of PD. Preformed fibrils (PFFs) "
    "seed further aggregation in cellular and animal models.",
    title="Alpha-synuclein pathology in PD",
)

kg_ai_approach = setting(
    "Knowledge graph (KG)-based artificial intelligence systems integrate "
    "heterogeneous biomedical data (genes, diseases, drugs, pathways) into a "
    "unified graph structure. Link prediction algorithms on these graphs can "
    "identify novel gene-disease associations not evident from individual data "
    "sources alone.",
    title="KG-AI approach for target discovery",
)

standigm_ask_platform = setting(
    "Standigm ASK is a published, validated KG-based AI platform that integrates "
    "30,888 biomedical entities (genes, diseases, drugs, pathways) and uses graph "
    "neural network-based link prediction to identify novel therapeutic targets "
    "for specified diseases.",
    title="Standigm ASK platform",
)

ora_definition = setting(
    "Over-representation analysis (ORA) is a statistical method that tests "
    "whether a set of genes is enriched for membership in a predefined reference "
    "gene set (e.g., known PD-associated genes) beyond what would be expected by "
    "chance, using Fisher's exact test or hypergeometric distribution.",
    title="ORA definition",
)

pff_model_definition = setting(
    "The preformed fibril (PFF) seeding model uses recombinant alpha-synuclein "
    "fibrils to seed intracellular aggregation in cell culture. In this study, "
    "A53T alpha-synuclein-EGFP SH-SY5Y neuroblastoma cells were treated with "
    "250 nM PFFs for 24 hours to induce alpha-synuclein aggregation.",
    title="PFF seeding model definition",
)

# =================================================================
# Research question
# =================================================================

rq_dmt = question(
    "Can knowledge graph-based AI prediction, combined with multi-modal "
    "experimental validation, identify novel disease-modifying therapeutic (DMT) "
    "targets for Parkinson's disease?",
    title="Research question",
)

# =================================================================
# Orphaned claims (context, not derived by any strategy)
# =================================================================

no_approved_dmt = claim(
    "As of 2025, there are no approved disease-modifying therapies (DMTs) for "
    "Parkinson's disease. All current PD treatments are symptomatic, primarily "
    "targeting dopamine replacement (levodopa, dopamine agonists) or symptom "
    "management, without altering the underlying neurodegenerative process.",
    title="No approved PD DMTs",
)

kg_advantages = claim(
    "Knowledge graph-based approaches for therapeutic target discovery offer "
    "several advantages over traditional single-data-source methods: (1) they "
    "integrate heterogeneous data types (genomic, proteomic, clinical), (2) they "
    "can identify indirect gene-disease relationships through multi-hop paths, "
    "and (3) they are not limited to known disease genes as starting points.",
    title="KG advantages for target discovery",
)
