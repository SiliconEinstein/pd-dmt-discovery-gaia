# Narrative Outline

Auto-generated from the coarse reasoning graph. Sections are grouped by connectivity (high cohesion, low coupling) and ordered by topological layer. Use this as the backbone for writing narrative summaries.

## AlphaFold predicts TPP1-alpha-synuclein complex

1. **Substrate-like binding at TPP1 catalytic triad** (prior: 0.55 → belief: 0.55)
   - → supports: tpp1_has_proteolytic_mechanism

2. **Interface involves alpha-synuclein N-terminus and TPP1 catalytic region** (prior: 0.60 → belief: 0.60)
   - → supports: tpp1_has_proteolytic_mechanism

3. **AlphaFold predicts TPP1-alpha-synuclein complex** (prior: 0.65 → belief: 0.65)
   - → supports: tpp1_has_proteolytic_mechanism

## TPP1 and EPRS1 connected to SNCA in KG

4. **TPP1 expression pattern supports DMT relevance** (prior: 0.50 → belief: 0.72)
   - → supports: tpp1_is_novel_pd_dmt, tpp1_protective_role

5. **TPP1 modulates alpha-synuclein aggregation (combined evidence)** (prior: 0.50 → belief: 0.77)
   - → supports: tpp1_is_novel_pd_dmt, tpp1_protective_role

6. **KG predicts 2527 PD target candidates** (prior: 0.80 → belief: 0.80)
   - → supports: tpp1_is_novel_pd_dmt

7. **TPP1 and EPRS1 connected to SNCA in KG** (prior: 0.90 → belief: 0.90)
   - → supports: tpp1_is_novel_pd_dmt

## TPP1 has protective role in alpha-synuclein homeostasis

8. **TPP1 is a novel PD DMT target (core conclusion) ★** (prior: 0.50 → belief: 0.69)
   - ← infer(kg_prediction_2527_targets, tpp1_eprs1_connected_to_snca, tpp1_modulates_aggregation, tpp1_upregulation_supports_dmt) [0.04 bits]
   - → supports: tpp1_has_proteolytic_mechanism, framework_is_generalizable

9. **TPP1 has protective role in alpha-synuclein homeostasis ★** (prior: 0.50 → belief: 0.87)
   - ← infer(tpp1_modulates_aggregation, tpp1_upregulation_supports_dmt) [0.05 bits]

## Framework is generalizable to other diseases

10. **Structural mechanism for TPP1-mediated alpha-synuclein clearance ★** (prior: 0.50 → belief: 0.66)
   - ← infer(alphafold_predicts_interaction, interface_at_catalytic_triad, substrate_like_binding, tpp1_is_novel_pd_dmt) [0.02 bits]

11. **Framework is generalizable to other diseases ★** (prior: 0.50 → belief: 0.72)
   - ← infer(tpp1_is_novel_pd_dmt) [0.02 bits]
