"""Discussion and Conclusions — TPP1 as a novel disease-modifying target for PD,
framework generalizability, and limitations.

Covers Sections 4-6 of So et al. (2026).
"""

from gaia.lang import claim, support, compare, abduction

from .motivation import alpha_syn_pathology, kg_ai_approach
from .s2_methods import tpp1_top_candidate
from .s3_results import (
    tpp1_upregulated_late_pd,
    tpp1_modulates_aggregation,
    structural_supports_proteolytic_mechanism,
    tpp1_upregulation_supports_dmt,
)

# =================================================================
# Core conclusions
# =================================================================

tpp1_is_novel_pd_dmt = claim(
    "TPP1 (tripeptidyl peptidase 1) is a previously underappreciated and "
    "mechanistically plausible disease-modifying therapeutic (DMT) target for "
    "Parkinson's disease. This conclusion is supported by convergent evidence from: "
    "(1) AI-based knowledge graph prediction and subgraph enrichment analysis "
    "identifying TPP1 as a top novel candidate, (2) transcriptomic upregulation "
    "selectively in late-stage PD dopaminergic neurons, and (3) functional validation "
    "showing TPP1 knockdown increases alpha-synuclein aggregation in vitro.",
    title="TPP1 is a novel PD DMT target (core conclusion)",
)

strat_core_conclusion = support(
    [tpp1_top_candidate, tpp1_upregulation_supports_dmt, tpp1_modulates_aggregation],
    tpp1_is_novel_pd_dmt,
    reason=(
        "Three converging lines of evidence support TPP1 as a novel PD DMT target: "
        "(1) The Standigm ASK KG-based AI model predicted TPP1 as a top candidate with "
        "subgraph enrichment connecting it to PD and SNCA (@tpp1_top_candidate); "
        "(2) Two independent transcriptomic datasets show TPP1 is selectively upregulated "
        "in PD across cell types and in late-stage dopaminergic neurons "
        "(@tpp1_upregulation_supports_dmt); "
        "(3) PFF seeding model demonstrates TPP1 knockdown increases alpha-synuclein "
        "aggregation by both imaging and biochemical readouts "
        "(@tpp1_modulates_aggregation)."
    ),
    prior=0.85,
    background=[alpha_syn_pathology],
)

# Structural evidence supplements the core conclusion with mechanistic explanation
tpp1_has_proteolytic_mechanism = claim(
    "AlphaFold-Multimer structural modeling provides a mechanistic explanation for "
    "TPP1's role: it predicts a direct TPP1-alpha-synuclein interaction at the "
    "catalytic triad (Ser475-Glu272-Asp360) with substrate-like binding geometry, "
    "consistent with proteolytic clearance of alpha-synuclein by TPP1's serine "
    "protease activity.",
    title="Structural mechanism for TPP1-mediated alpha-synuclein clearance",
)

strat_mechanism = support(
    [tpp1_is_novel_pd_dmt, structural_supports_proteolytic_mechanism],
    tpp1_has_proteolytic_mechanism,
    reason=(
        "Given that TPP1 modulates alpha-synuclein aggregation (@tpp1_is_novel_pd_dmt), "
        "the AlphaFold structural prediction of a substrate-like interaction at the "
        "catalytic triad (@structural_supports_proteolytic_mechanism) provides a "
        "plausible proteolytic mechanism explaining how TPP1 facilitates "
        "alpha-synuclein clearance."
    ),
    prior=0.80,
)

# Protective role: convergence of upregulation + loss-of-function phenotype
tpp1_protective_role = claim(
    "TPP1 plays a protective role in alpha-synuclein homeostasis: its expression "
    "is upregulated in PD (possibly as a compensatory response to increasing "
    "alpha-synuclein pathology), and its loss-of-function (knockdown) leads to "
    "increased alpha-synuclein aggregation. This is consistent with TPP1's known "
    "function as a lysosomal serine protease involved in protein clearance, "
    "specifically neuronal ceroid lipofuscinosis (CLN2 disease) when mutated.",
    title="TPP1 has protective role in alpha-synuclein homeostasis",
    background=[alpha_syn_pathology],
)

strat_protective_role = support(
    [tpp1_upregulated_late_pd, tpp1_modulates_aggregation],
    tpp1_protective_role,
    reason=(
        "The protective role of TPP1 is inferred from two complementary observations: "
        "(1) TPP1 expression is upregulated in late-stage PD dopaminergic neurons "
        "(@tpp1_upregulated_late_pd), suggesting a compensatory upregulation in "
        "response to increasing alpha-synuclein pathology; "
        "(2) When TPP1 is knocked down, alpha-synuclein aggregation increases "
        "(@tpp1_modulates_aggregation), demonstrating that TPP1 normally suppresses "
        "aggregation."
    ),
    prior=0.80,
    background=[alpha_syn_pathology],
)

# =================================================================
# Abduction: compensatory protection vs non-specific stress
# =================================================================
# The paper observes that TPP1 is selectively upregulated (unique among
# 5 novel candidates) and its knockdown specifically increases aggregation.
# Two competing interpretations exist:
#   H: compensatory protective upregulation (the cell fights back)
#   Alt: non-specific lysosomal stress response (bystander upregulation)

obs_tpp1_selective_pattern = claim(
    "TPP1 shows a selective pattern distinguishing it from the other 4 novel "
    "candidates: (1) only TPP1 is significantly upregulated in late-stage PD "
    "dopaminergic neurons (the other 4 are not); (2) TPP1 knockdown specifically "
    "increases alpha-synuclein aggregation without general cytotoxicity. This "
    "selectivity requires an explanation beyond the raw experimental observations.",
    title="TPP1 selective upregulation and functional effect",
)

alt_nonspecific_stress = claim(
    "TPP1 upregulation in PD is a non-specific consequence of lysosomal stress. "
    "Many lysosomal genes are dysregulated in neurodegeneration, and TPP1 "
    "upregulation may reflect general lysosomal dysfunction without implying "
    "a specific protective role against alpha-synuclein. The knockdown-induced "
    "aggregation increase could be an indirect effect of impaired autophagy "
    "rather than loss of a dedicated clearance mechanism.",
    title="Alternative: non-specific lysosomal stress response",
)

pred_protective_selectivity = claim(
    "The compensatory protection hypothesis predicts: (1) selective upregulation "
    "of TPP1 among candidate genes, reflecting a targeted cellular response to "
    "alpha-synuclein burden rather than broad lysosomal activation; (2) specific "
    "increase in alpha-synuclein aggregation upon TPP1 knockdown, consistent with "
    "loss of a dedicated clearance mechanism.",
    title="Prediction: compensatory protection",
)

pred_stress_broad_effects = claim(
    "The non-specific stress hypothesis predicts: (1) broad upregulation of "
    "multiple lysosomal genes rather than selective TPP1 elevation; (2) TPP1 "
    "knockdown would cause general lysosomal dysfunction markers alongside "
    "aggregation changes, rather than an isolated aggregation phenotype.",
    title="Prediction: non-specific stress",
)

s_h_protective = support(
    [tpp1_protective_role],
    obs_tpp1_selective_pattern,
    reason=(
        "If @tpp1_protective_role is correct (compensatory upregulation against "
        "alpha-synuclein), then the cell specifically upregulates TPP1 to combat "
        "the protein burden. This predicts selectivity: TPP1 would stand out among "
        "candidates, and its knockdown would specifically increase aggregation — "
        "matching the observed @obs_tpp1_selective_pattern."
    ),
    prior=0.85,
)

s_alt_stress = support(
    [alt_nonspecific_stress],
    obs_tpp1_selective_pattern,
    reason=(
        "If @alt_nonspecific_stress is correct, TPP1 upregulation is merely part of "
        "a general lysosomal stress response. This poorly explains why TPP1 alone "
        "among the 5 candidates shows significant upregulation, and why the knockdown "
        "effect is specific to aggregation without broader lysosomal dysfunction markers."
    ),
    prior=0.35,
)

comp_protective_vs_stress = compare(
    pred_protective_selectivity,
    pred_stress_broad_effects,
    obs_tpp1_selective_pattern,
    reason=(
        "The observed selectivity pattern — TPP1 uniquely upregulated among 5 "
        "candidates, and knockdown specifically increasing aggregation without "
        "cytotoxicity — matches the compensatory protection prediction much better "
        "than the non-specific stress prediction. The stress hypothesis predicts "
        "broad lysosomal gene changes and non-specific knockdown effects, neither "
        "of which is observed."
    ),
    prior=0.85,
)

abd_protective_role = abduction(
    s_h_protective,
    s_alt_stress,
    comp_protective_vs_stress,
    reason=(
        "Both hypotheses attempt to explain TPP1's upregulation in PD. The "
        "selectivity of TPP1's upregulation and the specificity of its knockdown "
        "phenotype discriminate between them."
    ),
)

# Framework generalizability
framework_is_generalizable = claim(
    "The integrative framework combining knowledge graph-based AI prediction with "
    "subgraph-level enrichment analysis, followed by multi-modal experimental "
    "validation (transcriptomic, cellular, biochemical, structural), provides a "
    "generalizable strategy for therapeutic target identification applicable to "
    "diverse disease contexts beyond PD. The framework does not require "
    "disease-specific training or additional experimental datasets.",
    title="Framework is generalizable to other diseases",
    background=[kg_ai_approach],
)

strat_framework = support(
    [tpp1_is_novel_pd_dmt],
    framework_is_generalizable,
    reason=(
        "The successful identification and validation of TPP1 as a novel PD DMT "
        "target (@tpp1_is_novel_pd_dmt) demonstrates the framework's viability. "
        "Since the Standigm ASK platform is a general-purpose KG-based AI (not "
        "PD-specific), and ORA-based subgraph enrichment is disease-agnostic "
        "(requiring only a curated reference gene set for the target disease), "
        "the framework can be applied to other diseases by substituting the "
        "disease query terms and reference gene set."
    ),
    prior=0.65,
    background=[kg_ai_approach],
)

# =================================================================
# Limitations
# =================================================================

limitation_in_vitro_only = claim(
    "The experimental validation of TPP1's role in alpha-synuclein aggregation was "
    "performed exclusively in an in vitro PFF seeding model using SH-SY5Y "
    "neuroblastoma cells. In vivo validation in animal models and clinical relevance "
    "in human PD patients remain to be demonstrated.",
    title="Limitation: in vitro validation only",
)

limitation_single_cell_line = claim(
    "Validation was performed in a single cell line (A53T alpha-synuclein-EGFP "
    "SH-SY5Y), which carries a familial PD mutation (A53T). Results may not "
    "generalize to wild-type alpha-synuclein or primary neuronal cultures.",
    title="Limitation: single cell line with A53T mutation",
)
