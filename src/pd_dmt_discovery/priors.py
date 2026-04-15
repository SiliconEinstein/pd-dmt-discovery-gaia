"""Leaf priors for PD DMT Discovery package.
Assigns prior probabilities to independent premises and orphaned claims.

Note on induction observations: these are derived (conclusions of support
sub-strategies within induction), but also have direct empirical evidence
independent of the law. Setting a prior here represents the experimental
evidence strength; the support strategy models the law's predictive power.
This is NOT double-counting — the two sources of evidence are genuinely
independent."""

from .motivation import no_approved_dmt, kg_advantages
from .s2_methods import (
    kg_prediction_2527_targets,
    tpp1_eprs1_connected_to_snca,
    tpp1_knockdown_50pct,
    pff_no_cytotoxicity,
)
from .s3_results import (
    tpp1_not_significant_early_pd,
    tpp1_upregulated_late_pd,
    tpp1_expression_elevated_all_pd_cells,
    tpp1_kd_increases_aggregation,
    tpp1_kd_increases_insoluble_fraction,
    alphafold_predicts_interaction,
    interface_at_catalytic_triad,
    substrate_like_binding,
)
from .s4_discussion import (
    limitation_in_vitro_only,
    limitation_single_cell_line,
    obs_tpp1_selective_pattern,
    alt_nonspecific_stress,
    pred_protective_selectivity,
    pred_stress_broad_effects,
)

PRIORS: dict = {
    # === Independent premises (leaf claims in BP graph) ===

    kg_prediction_2527_targets: (
        0.80,
        "Standigm ASK is a published, validated KG-AI platform. The prediction of "
        "2527 targets is a reproducible computational result. Slight uncertainty from "
        "platform parameter choices and KG completeness.",
    ),
    tpp1_eprs1_connected_to_snca: (
        0.90,
        "Direct observation from the knowledge graph structure (Fig. 3). The "
        "connection exists or doesn't — high confidence. Minor uncertainty from "
        "KG curation quality.",
    ),
    alphafold_predicts_interaction: (
        0.65,
        "AlphaFold-Multimer predictions for IDPs like alpha-synuclein are less "
        "reliable. PAE shows high confidence only in TPP1 region. Computational "
        "prediction only, no experimental validation of the complex.",
    ),
    interface_at_catalytic_triad: (
        0.60,
        "Contact-density profiling from an AlphaFold model. Confidence conditioned "
        "on model accuracy. The interface mapping is computational analysis of a "
        "computational prediction — double uncertainty.",
    ),
    substrate_like_binding: (
        0.55,
        "Atomic distances ~3 angstrom within substrate-binding range, but from a "
        "computational model of an IDP. Consistent interpretation but not confirmed "
        "by mutagenesis, crosslinking, or enzymatic activity assays.",
    ),

    # === Background-only claims ===

    tpp1_knockdown_50pct: (
        0.90,
        "qRT-PCR validated ~50% knockdown — standard, reliable technique.",
    ),
    pff_no_cytotoxicity: (
        0.90,
        "Cell viability assay at 250 nM PFF for 24h — straightforward measurement.",
    ),

    # === Induction observations (empirical priors independent of law) ===

    tpp1_upregulated_late_pd: (
        0.90,
        "DESeq2 analysis with adjusted p = 0.0026 and log2FC = 0.35. Strong "
        "statistical evidence from laser-captured dopaminergic neurons. Specificity "
        "to TPP1 (other 4 candidates not significant) strengthens the finding.",
    ),
    tpp1_expression_elevated_all_pd_cells: (
        0.80,
        "snRNA-seq expression analysis from GSE178265 (8 control, 7 PD samples). "
        "Moderate sample size. Consistent elevation across all cell types in dot "
        "plot but without individual cell-type statistical tests.",
    ),
    tpp1_kd_increases_aggregation: (
        0.90,
        "Direct experimental observation: confocal imaging quantification of "
        "alpha-synuclein aggregates. Statistical significance p < 0.01, mean +/- "
        "SEM from three independent experiments.",
    ),
    tpp1_kd_increases_insoluble_fraction: (
        0.85,
        "Biochemical fractionation with immunoblot densitometry. Statistical "
        "significance p < 0.05. Independent of imaging readout but same cell "
        "system.",
    ),

    # === Orphaned claims (motivation, context, limitations) ===

    no_approved_dmt: (
        0.95,
        "Established clinical fact as of 2025.",
    ),
    kg_advantages: (
        0.75,
        "General advantages of KG approaches — widely acknowledged but not all "
        "claimed advantages are uniformly demonstrated.",
    ),
    tpp1_not_significant_early_pd: (
        0.85,
        "Negative result from DESeq2 analysis. Well-powered statistical test "
        "(same dataset as the positive late-stage finding).",
    ),
    limitation_in_vitro_only: (
        0.95,
        "Factual statement about validation scope.",
    ),
    limitation_single_cell_line: (
        0.95,
        "Factual statement about experimental model.",
    ),

    # === Abduction claims (protective role interpretation) ===

    obs_tpp1_selective_pattern: (
        0.90,
        "Directly observed from experimental data: TPP1 uniquely upregulated "
        "among 5 candidates, knockdown specifically increases aggregation. "
        "Synthesizes established results.",
    ),
    alt_nonspecific_stress: (
        0.35,
        "Non-specific lysosomal stress is plausible in general but poorly explains "
        "TPP1's selectivity — it would predict broad lysosomal gene changes, not "
        "isolated TPP1 upregulation. Low explanatory power for the specific "
        "observation.",
    ),
    pred_protective_selectivity: (
        0.90,
        "Strong logical connection: if TPP1 is specifically protective, selectivity "
        "in upregulation and knockdown effect follows directly.",
    ),
    pred_stress_broad_effects: (
        0.85,
        "Reasonable prediction: non-specific stress would indeed cause broad effects. "
        "The prediction itself is sound; it's the match to observation that's poor.",
    ),
}
