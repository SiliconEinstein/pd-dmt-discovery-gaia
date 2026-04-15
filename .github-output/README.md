# pd-dmt-discovery-gaia

Gaia knowledge package formalizing So et al. (2026): TPP1 as a novel disease-modifying therapeutic target for Parkinson's disease, identified via KG-based AI prediction and validated by transcriptomic and functional assays.

<!-- badges:start -->
<!-- badges:end -->

## Overview

> [!TIP]
> **Reasoning graph information gain: `0.1 bits`**
>
> Total mutual information between leaf premises and exported conclusions — measures how much the reasoning structure reduces uncertainty about the results.

```mermaid
---
config:
  flowchart:
    rankSpacing: 80
    nodeSpacing: 30
---
graph TB
    kg_prediction_2527_targets["KG predicts 2527 PD target candidates\n(0.80 → 0.80)"]:::premise
    tpp1_eprs1_connected_to_snca["TPP1 and EPRS1 connected to SNCA in KG\n(0.90 → 0.90)"]:::premise
    tpp1_upregulation_supports_dmt["TPP1 expression pattern supports DMT relevance\n(0.50 → 0.72)"]:::premise
    tpp1_modulates_aggregation["TPP1 modulates alpha-synuclein aggregation (combined evidence)\n(0.50 → 0.77)"]:::premise
    alphafold_predicts_interaction["AlphaFold predicts TPP1-alpha-synuclein complex\n(0.65 → 0.65)"]:::premise
    interface_at_catalytic_triad["Interface involves alpha-synuclein N-terminus and TPP1 catalytic region\n(0.60 → 0.60)"]:::premise
    substrate_like_binding["Substrate-like binding at TPP1 catalytic triad\n(0.55 → 0.55)"]:::premise
    tpp1_is_novel_pd_dmt["★ TPP1 is a novel PD DMT target (core conclusion)\n(0.50 → 0.69)"]:::exported
    tpp1_has_proteolytic_mechanism["★ Structural mechanism for TPP1-mediated alpha-synuclein clearance\n(0.50 → 0.66)"]:::exported
    tpp1_protective_role["★ TPP1 has protective role in alpha-synuclein homeostasis\n(0.50 → 0.87)"]:::exported
    framework_is_generalizable["★ Framework is generalizable to other diseases\n(0.50 → 0.72)"]:::exported
    strat_0(["infer\n0.02 bits"]):::weak
    alphafold_predicts_interaction --> strat_0
    interface_at_catalytic_triad --> strat_0
    substrate_like_binding --> strat_0
    tpp1_is_novel_pd_dmt --> strat_0
    strat_0 --> tpp1_has_proteolytic_mechanism
    strat_1(["infer\n0.04 bits"]):::weak
    kg_prediction_2527_targets --> strat_1
    tpp1_eprs1_connected_to_snca --> strat_1
    tpp1_modulates_aggregation --> strat_1
    tpp1_upregulation_supports_dmt --> strat_1
    strat_1 --> tpp1_is_novel_pd_dmt
    strat_2(["infer\n0.02 bits"]):::weak
    tpp1_is_novel_pd_dmt --> strat_2
    strat_2 --> framework_is_generalizable
    strat_3(["infer\n0.05 bits"]):::weak
    tpp1_modulates_aggregation --> strat_3
    tpp1_upregulation_supports_dmt --> strat_3
    strat_3 --> tpp1_protective_role

    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef exported fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

## Conclusions

| Label | Content | Prior | Belief |
|-------|---------|-------|--------|
| framework_is_generalizable | The integrative framework combining knowledge graph-based AI prediction with ... | 0.50 | 0.72 |
| tpp1_has_proteolytic_mechanism | AlphaFold-Multimer structural modeling provides a mechanistic explanation for... | 0.50 | 0.66 |
| tpp1_is_novel_pd_dmt | TPP1 (tripeptidyl peptidase 1) is a previously underappreciated and mechanist... | 0.50 | 0.69 |
| tpp1_protective_role | TPP1 plays a protective role in alpha-synuclein homeostasis: its expression i... | 0.50 | 0.87 |

<!-- content:start -->
<!-- content:end -->
