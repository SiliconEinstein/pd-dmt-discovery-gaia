"""Methods — KG-based target prediction pipeline, ORA enrichment analysis,
novelty filtering, and candidate selection.

Covers Sections 2-3.2 of So et al. (2026).
"""

from gaia.lang import claim, setting, support

from .motivation import (
    standigm_ask_platform,
    ora_definition,
    pd_definition,
    kg_ai_approach,
)

# =================================================================
# Settings (method definitions)
# =================================================================

pd_association_genes = setting(
    "The PD-associated reference gene set was curated from DisGeNET (C0030567), "
    "OMIM, and PD-relevant KEGG pathways (hsa05012, hsa04728, hsa04140). "
    "Novelty was defined as absence from this curated reference set.",
    title="PD reference gene set curation",
)

alphafold_multimer_method = setting(
    "AlphaFold-Multimer v3 was used to predict protein-protein complex structures. "
    "The method generates predicted structures with per-residue confidence scores "
    "(pLDDT) and predicted alignment error (PAE) matrices quantifying inter-chain "
    "confidence. For intrinsically disordered proteins (IDPs) like alpha-synuclein, "
    "prediction confidence is typically lower than for structured proteins.",
    title="AlphaFold-Multimer method",
)

# =================================================================
# Computational pipeline claims
# =================================================================

kg_prediction_2527_targets = claim(
    "The Standigm ASK knowledge graph AI platform, queried with Parkinson's "
    "disease as the target disease, predicted 2,527 potential therapeutic target "
    "genes from a knowledge graph containing 30,888 biomedical entities. These "
    "predictions are based on graph neural network link prediction scores "
    "between gene nodes and the PD disease node.",
    title="KG predicts 2527 PD target candidates",
    background=[standigm_ask_platform],
    metadata={"figure": "artifacts/paper.pdf, Fig. 2"},
)

ora_74_enriched = claim(
    "Over-representation analysis (ORA) of the 2,527 AI-predicted PD target "
    "genes against the curated PD-associated reference gene set identified 74 "
    "genes in the enriched subgraph. These 74 genes show statistically significant "
    "overlap with known PD-associated genes (Fisher's exact test), indicating "
    "the AI predictions are enriched for biologically relevant PD targets.",
    title="ORA identifies 74 enriched targets",
    background=[ora_definition, pd_association_genes],
    metadata={"figure": "artifacts/paper.pdf, Fig. 3A"},
)

novel_targets_filtered = claim(
    "From the 74 ORA-enriched genes, filtering out genes already in the curated "
    "PD-associated reference set yielded 5 novel candidate genes not previously "
    "linked to PD: EPRS1 (glutamyl-prolyl-tRNA synthetase 1), TPP1 (tripeptidyl "
    "peptidase 1), PTRH2 (peptidyl-tRNA hydrolase 2), MYH9 (myosin heavy chain 9), "
    "and LARP7 (La ribonucleoprotein 7). These represent genuinely new candidates "
    "absent from DisGeNET, OMIM, and PD KEGG pathways.",
    title="5 novel PD target candidates identified",
    background=[pd_association_genes],
    metadata={"figure": "artifacts/paper.pdf, Fig. 3B"},
)

tpp1_eprs1_connected_to_snca = claim(
    "In the knowledge graph subgraph for the 5 novel candidates, TPP1 and EPRS1 "
    "are connected to SNCA (alpha-synuclein gene) through intermediate nodes, "
    "while PTRH2, MYH9, and LARP7 lack direct or short-path connections to SNCA. "
    "This topological feature distinguishes TPP1 and EPRS1 as candidates with "
    "closer network proximity to the central PD pathology gene.",
    title="TPP1 and EPRS1 connected to SNCA in KG",
    metadata={"figure": "artifacts/paper.pdf, Fig. 3C"},
)

tpp1_top_candidate = claim(
    "TPP1 (tripeptidyl peptidase 1) was selected as the top candidate for "
    "experimental validation based on: (1) it was among the 5 novel genes "
    "identified through KG prediction + ORA enrichment + novelty filtering, "
    "(2) it has direct network connections to SNCA in the knowledge graph, "
    "and (3) its known function as a lysosomal serine protease (implicated in "
    "CLN2/Batten disease) provides a biologically plausible link to protein "
    "clearance mechanisms relevant to alpha-synuclein homeostasis.",
    title="TPP1 selected as top candidate",
)

# =================================================================
# Background-only claims (experimental controls)
# =================================================================

tpp1_knockdown_50pct = claim(
    "siRNA-mediated TPP1 knockdown in A53T alpha-synuclein-EGFP SH-SY5Y cells "
    "achieved approximately 50% reduction in TPP1 mRNA expression as validated "
    "by quantitative reverse transcription PCR (qRT-PCR), confirming effective "
    "gene silencing for functional studies.",
    title="TPP1 knockdown ~50% validated by qRT-PCR",
    metadata={"figure": "artifacts/paper.pdf, Fig. 6A"},
)

pff_no_cytotoxicity = claim(
    "Treatment of SH-SY5Y cells with 250 nM preformed fibrils (PFFs) for 24 hours "
    "did not cause significant cytotoxicity as measured by cell viability assay, "
    "confirming that the observed alpha-synuclein aggregation phenotype is not "
    "confounded by cell death.",
    title="PFF treatment non-cytotoxic",
)

# =================================================================
# Strategies: computational pipeline chain
# =================================================================

strat_ora_from_kg = support(
    [kg_prediction_2527_targets],
    ora_74_enriched,
    reason=(
        "From the 2,527 AI-predicted PD target candidates (@kg_prediction_2527_targets), "
        "over-representation analysis tests whether these genes are enriched for known "
        "PD-associated genes. The finding of 74 enriched genes is a direct statistical "
        "test applied to the KG output."
    ),
    prior=0.85,
    background=[ora_definition, pd_association_genes],
)

strat_novelty_filter = support(
    [ora_74_enriched],
    novel_targets_filtered,
    reason=(
        "From the 74 ORA-enriched genes (@ora_74_enriched), novelty filtering removes "
        "genes already in the PD reference set. This is a set-difference operation that "
        "yields 5 candidates. Slight uncertainty from the completeness of the reference set."
    ),
    prior=0.90,
    background=[pd_association_genes],
)

strat_tpp1_selection = support(
    [novel_targets_filtered, tpp1_eprs1_connected_to_snca],
    tpp1_top_candidate,
    reason=(
        "TPP1 was selected from the 5 novel candidates (@novel_targets_filtered) based on "
        "its KG connectivity to SNCA (@tpp1_eprs1_connected_to_snca) and its known lysosomal "
        "protease function relevant to protein clearance. The selection combines computational "
        "and biological rationale."
    ),
    prior=0.80,
    background=[kg_ai_approach],
)
