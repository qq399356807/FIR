# FIR — Originality and Prior-Work Review

**Review date:** 2026-11-29  
**Review type:** preliminary public-source screening; not a systematic review, patentability opinion, or independent peer review.  
**Repository:** https://github.com/qq399356807/FIR  
**Scope:** README and current research-status, frozen-protocol, and cross-environment design documents.

## Executive assessment

FIR combines randomized relation-level interventions, a non-additive interaction contrast, predictive-information diagnostics, negative controls, and a proposed cross-environment stability analysis. Each ingredient has substantial prior art in factorial experiments, structural causal models, information theory, partial information decomposition (PID), causal emergence, and invariant causal prediction.

The combination may be useful as a reproducible research protocol. The present materials do **not** establish a new causal formalism or a new information-theoretic measure. The strongest next step is a formal comparison showing whether FIR answers a question or provides a reliable diagnostic not already covered by established methods.

## 1. Prior-art comparison

| Prior work | Established overlap | Difference / implication for FIR |
|---|---|---|
| Factorial experiments and difference-in-differences interaction contrasts | The four-cell contrast Ψ = p11 − p10 − p01 + p00 is a standard probability-scale interaction contrast | FIR's XOR target is a clear synthetic test case, but the contrast itself is not a novel statistic |
| Structural causal models and randomized interventions | Potential outcomes, interventions, and causal contrasts are standard causal-inference tools | FIR should state its estimand and assumptions in standard causal notation, then identify any additional structure |
| Williams & Beer (2010), Partial Information Decomposition | Decomposes information about a target into redundant, unique, and synergistic components | FIR's mutual-information calculations do not by themselves isolate synergy or establish interaction-specific predictive gain |
| Peters, Bühlmann & Meinshausen (2016), Invariant Prediction | Uses prediction invariance across interventions/environments to identify causal predictors under assumptions | FIR's cross-environment stability question overlaps with this literature; it needs a direct method-level comparison |
| Causal emergence / ΦID literature | Studies synergistic information, macro-level causal structure, and predictive relations | Relevant to FIR's higher-order and cross-scale motivations; estimands and terminology must be distinguished carefully |
| Chiang et al. (2026), Information-theoretic signatures of causality in Bayesian networks and hypergraphs | Establishes theoretical links between PID components and causal structures, including hypergraphs | Particularly relevant recent prior art for higher-order causal interaction; FIR should compare its estimands and identification claims against this work |

## 2. Direct observations from FIR's current protocol

The reviewed repository documents specify:

- Target model: C(t+1) = A(t) XOR B(t) XOR N(t), with N(t) ~ Bernoulli(0.10).
- Negative control: C(t+1) = A(t) XOR N(t).
- Four balanced intervention cells and the probability-scale interaction contrast Ψ.
- Theoretical target Ψ = −1.6 and negative-control Ψ = 0.
- Theoretical mutual information is approximately 0.531 bit for both target and negative-control models under the stated uniform-input/noise assumptions.
- The cross-environment supplement defines Γ as the maximum cellwise probability discrepancy across environment pairs and Ω as the average discrepancy.

These details lead to two important conclusions:

1. **Mutual information alone is not interaction-specific here.** Since the target and negative-control models have the same theoretical mutual information, a nonzero or high MI value cannot distinguish the target interaction from the additive negative control.
2. **The interaction contrast distinguishes the two synthetic kernels**, but this is a familiar factorial interaction estimand. The originality question is whether FIR's broader protocol adds robust identification, transportability, or diagnostic value beyond existing methods.

The current research-status document also notes that the all-relations prediction analysis does not isolate B's conditional incremental predictive contribution after A is known. That limitation should remain prominent until a prespecified nested comparison is completed.

## 3. Potentially distinctive contribution

The most defensible candidate contribution is an **integrated, auditable protocol** combining:

- explicit relation-level interventions;
- target and no-interaction negative-control kernels;
- probability-scale interaction contrasts;
- predictive-information diagnostics kept separate from causal interaction claims;
- complete-block uncertainty estimation;
- cross-environment discrepancy summaries with explicit equivalence/inconclusive regions.

This may be a useful protocol contribution if compared empirically and mathematically against established alternatives. It is not yet evidence of a new causal theory, a universal relation law, or implementation-independent causation.

## 4. Main overlap and novelty risks

- **Interaction contrast:** Ψ is a standard second-order factorial contrast on the probability scale. Avoid claiming the contrast itself is novel.
- **Mutual information:** MI is not equivalent to PID synergy and does not, by itself, isolate a higher-order causal mechanism.
- **Cross-environment stability:** invariant causal prediction and transportability literature already study stability across interventions/environments. Γ and Ω may be useful summaries, but their novelty and statistical properties need formal analysis.
- **XOR benchmark:** XOR is a classic synthetic interaction example. It is useful for testing recovery and negative controls, but not a real-world discovery.
- **Implementation independence:** this remains open in FIR's own evidence register; it requires explicit baseline classes, intervention semantics, invariance constraints, and comparative fit/complexity analysis.

## 5. Required next research steps

1. Write a formal estimand map: identify which FIR outputs are causal effects, interaction contrasts, predictive quantities, information decompositions, or stability summaries.
2. Compare Ψ with standard factorial interaction estimands and specify scale dependence (risk difference, odds ratio, logit, etc.).
3. Add a genuine PID or ΦID analysis if the claim concerns synergy; state the chosen redundancy function and its assumptions.
4. Compare the cross-environment protocol with Invariant Causal Prediction, domain generalization, and causal transportability methods.
5. Add negative controls where MI is held constant but interaction structure differs, as already illustrated by the current target/control pair.
6. Prespecify a nested held-out test of B's incremental predictive value conditional on A, rather than relying on the all-relations score.
7. Define implementation-independence baselines and test whether the proposed property survives alternative implementations with comparable input/output semantics.
8. Before real confirmatory collection, freeze intervention implementation, assignment, outcome measurement, sample frame, dependence structure, equivalence margin, sample-size justification, and analysis plan. Do not transfer synthetic 40-block or Γ = 0.10 settings as empirical defaults.

## 6. Current evidence boundary

The checked-in datasets and validation outputs are synthetic. They demonstrate code behavior and recovery under known simulated kernels, not empirical causal effects, cross-environment invariance in real systems, or a new causal formalism. The cross-environment document is supplementary and does not amend the frozen v1.1 protocol.

Do not describe simulation results as empirical findings. Do not infer interaction-specific information from MI alone.

## 7. Sources reviewed

- Williams, P. L. & Beer, R. D. (2010), [Nonnegative Decomposition of Multivariate Information](https://arxiv.org/abs/1004.2515).
- Peters, J., Bühlmann, P. & Meinshausen, N. (2016), [Causal inference by using invariant prediction: identification and confidence intervals](https://doi.org/10.1111/rssb.12167), *JRSS B*, 78(5), 947–1012.
- Chiang, S. E., Liu, Z., Peach, R. & Barahona, M. (2026), [Information-theoretic signatures of causality in Bayesian networks and hypergraphs](https://proceedings.mlr.press/v323/chiang26a.html), PMLR 323.
- [Greater than the parts: a review of the information decomposition approach to causal emergence](https://pmc.ncbi.nlm.nih.gov/articles/PMC9125226/).
- FIR, [Research status and evidence register](https://github.com/qq399356807/FIR/blob/main/FIR/RESEARCH_STATUS.md).
- FIR, [Frozen v1.1 protocol boundary](https://github.com/qq399356807/FIR/blob/main/FIR/PROTOCOL_BOUNDARY.md).
- FIR, [Cross-environment stability supplement](https://github.com/qq399356807/FIR/blob/main/FIR/CROSS_ENVIRONMENT_PROTOCOL.md).

## 8. Method and limitations

This is a focused screening of selected public papers and repository documents as of 2026-11-29. It is not exhaustive across all causal-inference, information-theory, or complex-systems literature. It is not a formal mathematical proof of equivalence or novelty. The review did not run FIR code or reproduce numerical outputs; those outputs are described from the repository's own evidence register.

**Recommended status:** retain FIR as a candidate integrated protocol; prioritize formal estimand mapping and direct comparisons with PID/ΦID and invariant causal prediction before claiming methodological novelty.
