"""Self-review sidecar for PD DMT Discovery package.
Assigns priors to independent claims. Support strategies carry their
priors in the DSL and do not need review_strategy."""

from gaia.review import ReviewBundle, review_claim, review_generated_claim

from ..motivation import no_approved_dmt, kg_advantages
from ..s2_methods import (
    kg_prediction_2527_targets,
    tpp1_eprs1_connected_to_snca,
    tpp1_knockdown_50pct,
    pff_no_cytotoxicity,
)
from ..s3_results import (
    tpp1_expression_elevated_all_pd_cells,
    tpp1_upregulated_late_pd,
    tpp1_not_significant_early_pd,
    tpp1_kd_increases_aggregation,
    tpp1_kd_increases_insoluble_fraction,
    alphafold_predicts_interaction,
    interface_at_catalytic_triad,
    substrate_like_binding,
    strat_expression_induction,
    strat_aggregation_induction,
)
from ..s4_discussion import (
    framework_is_generalizable,
    limitation_in_vitro_only,
    limitation_single_cell_line,
    obs_tpp1_selective_pattern,
    alt_nonspecific_stress,
    pred_protective_selectivity,
    pred_stress_broad_effects,
    abd_protective_role,
)

REVIEW = ReviewBundle(
    source_id="self_review",
    objects=[
        # =====================================================
        # Independent premises — leaf claims needing priors
        # =====================================================

        review_claim(
            kg_prediction_2527_targets,
            prior=0.80,
            judgment="supporting",
            justification=(
                "The Standigm ASK platform is a published, validated KG-based AI system. "
                "The prediction of 2527 targets from 30,888 nodes is a computational result "
                "reproducible given the same inputs. Slight uncertainty from platform "
                "parameter choices and KG completeness."
            ),
        ),
        review_claim(
            tpp1_eprs1_connected_to_snca,
            prior=0.90,
            judgment="supporting",
            justification=(
                "Direct observation from the knowledge graph structure (Fig. 3). "
                "The connection exists or doesn't — high confidence in the structural "
                "claim. Minor uncertainty from KG curation quality."
            ),
        ),
        review_claim(
            alphafold_predicts_interaction,
            prior=0.65,
            judgment="tentative",
            justification=(
                "AlphaFold-Multimer predictions for intrinsically disordered proteins "
                "like alpha-synuclein are less reliable than for structured proteins. "
                "PAE shows high confidence only in TPP1 region, low across the "
                "alpha-synuclein chain. Computational prediction only, no experimental "
                "validation of the complex."
            ),
        ),
        review_claim(
            interface_at_catalytic_triad,
            prior=0.60,
            judgment="tentative",
            justification=(
                "Contact-density profiling from an AlphaFold model. Confidence is "
                "conditioned on the accuracy of the predicted complex. The interface "
                "mapping is a computational analysis of a computational prediction — "
                "double uncertainty. Plausible but not experimentally verified."
            ),
        ),
        review_claim(
            substrate_like_binding,
            prior=0.55,
            judgment="tentative",
            justification=(
                "Atomic distances (~3 angstrom) are within substrate-binding range, "
                "but derived from a computational model of an IDP. The binding mode "
                "interpretation is consistent but not confirmed by mutagenesis, "
                "crosslinking, or enzymatic activity assays."
            ),
        ),

        # =====================================================
        # Background-only claims
        # =====================================================

        review_claim(
            tpp1_knockdown_50pct,
            prior=0.90,
            judgment="supporting",
            justification="qRT-PCR validated ~50% knockdown — standard, reliable technique.",
        ),
        review_claim(
            pff_no_cytotoxicity,
            prior=0.90,
            judgment="supporting",
            justification=(
                "Cell viability assay at 250 nM PFF for 24h — straightforward "
                "measurement confirming non-toxic conditions."
            ),
        ),

        # =====================================================
        # Orphaned claims (motivation, context, limitations)
        # =====================================================

        review_claim(
            no_approved_dmt,
            prior=0.95,
            judgment="supporting",
            justification="Established clinical fact as of 2025.",
        ),
        review_claim(
            kg_advantages,
            prior=0.75,
            judgment="supporting",
            justification=(
                "General advantages of KG approaches — widely acknowledged in the "
                "literature. Moderate prior because not all claimed advantages are "
                "uniformly demonstrated."
            ),
        ),
        review_claim(
            tpp1_not_significant_early_pd,
            prior=0.85,
            judgment="supporting",
            justification=(
                "Negative result from DESeq2 analysis — TPP1 not significantly "
                "changed in early-stage PD. This is a well-powered statistical test "
                "(same dataset as the positive late-stage finding). Strengthens the "
                "specificity of the late-stage signal."
            ),
        ),
        review_claim(
            framework_is_generalizable,
            prior=0.60,
            judgment="tentative",
            justification=(
                "Demonstrated for PD only. The claim that the framework is "
                "generalizable to other diseases is plausible in principle (the KG "
                "and ORA are disease-agnostic) but has not been tested on any other "
                "disease context."
            ),
        ),
        review_claim(
            limitation_in_vitro_only,
            prior=0.95,
            judgment="supporting",
            justification="Factual statement about validation scope.",
        ),
        review_claim(
            limitation_single_cell_line,
            prior=0.95,
            judgment="supporting",
            justification="Factual statement about experimental model.",
        ),

        # =====================================================
        # Abduction claims (protective role interpretation)
        # =====================================================

        review_claim(
            obs_tpp1_selective_pattern,
            prior=0.90,
            judgment="supporting",
            justification=(
                "Directly observed from experimental data: TPP1 uniquely upregulated "
                "among 5 candidates, knockdown specifically increases aggregation. "
                "Synthesizes established results."
            ),
        ),
        review_claim(
            alt_nonspecific_stress,
            prior=0.35,
            judgment="opposing",
            justification=(
                "Non-specific lysosomal stress is plausible in general but poorly "
                "explains TPP1's selectivity. It predicts broad lysosomal gene changes, "
                "not isolated TPP1 upregulation. Low explanatory power for the specific "
                "observation."
            ),
        ),
        review_claim(
            pred_protective_selectivity,
            prior=0.90,
            judgment="supporting",
            justification=(
                "Strong logical connection: if TPP1 is specifically protective, "
                "selectivity in upregulation and knockdown effect follows directly."
            ),
        ),
        review_claim(
            pred_stress_broad_effects,
            prior=0.85,
            judgment="supporting",
            justification=(
                "Reasonable prediction: non-specific stress would indeed cause broad "
                "effects. The prediction itself is sound; it's the match to observation "
                "that's poor."
            ),
        ),

        # =====================================================
        # Auto-generated composition warrants
        # =====================================================

        review_generated_claim(
            strat_expression_induction,
            "composition_validity",
            prior=0.90,
            judgment="supporting",
            justification=(
                "The two transcriptomic observations are genuinely independent: "
                "DESeq2 bulk RNA-seq (Tiklova et al.) vs. snRNA-seq (GSE178265) "
                "use different technologies, different patient cohorts, different "
                "brain region sampling, and different analytical pipelines."
            ),
        ),
        review_generated_claim(
            strat_aggregation_induction,
            "composition_validity",
            prior=0.85,
            judgment="supporting",
            justification=(
                "The two aggregation readouts use different detection methods "
                "(confocal microscopy vs. immunoblot) and measure different aspects "
                "of aggregation (visible aggregate count vs. detergent-insoluble "
                "species). However, they share the same cell line, knockdown, and "
                "PFF treatment — partially independent."
            ),
        ),
        review_generated_claim(
            abd_protective_role,
            "composition_validity",
            prior=0.90,
            judgment="supporting",
            justification=(
                "The abduction is well-structured: the compensatory protection and "
                "non-specific stress hypotheses are genuinely competing explanations "
                "for the same observation (TPP1 selectivity). The compare strategy "
                "evaluates discriminating predictions against the observed pattern."
            ),
        ),
    ],
)
