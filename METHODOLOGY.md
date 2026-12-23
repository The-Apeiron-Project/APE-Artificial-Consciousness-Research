# Research methodology

## Abstract

How can a claim about artificial consciousness lead to a test whose outcome could change our minds? This guide separates philosophical claims, predictions and observations. It outlines comparison groups, alternative explanations, treatment of self-reports and the evidence readers need to challenge an interpretation.

## Scope

The Apeiron Project's artificial consciousness research program combines conceptual analysis, computational experiments, ethical inquiry and comparison with independent work. Apeiron (APE or Ape), the artificial intelligence system being developed, is a central subject of this inquiry; the methods may also be applied to other systems and independent comparisons. The goal is to make its assumptions and claims open to examination without requiring access to a particular private implementation.

This document describes a proposed scientific standard, not completed experiments or instructions for operating a deployed system.

## 1. Distinguish kinds of claims

| Claim type | What is needed |
| --- | --- |
| Research question | A clear question and its relevance |
| Hypothesis | Defined terms, a mechanism or proposed relationship, competing explanations |
| Design or protocol | Conditions, prediction, measured outcomes and stopping criteria |
| Implementation | Evidence that the experimental configuration was actually realized |
| Observation | Recorded output or measured event with enough context to assess it |
| Functional inference | A justified connection between observations, controls and the claimed property |
| Interpretation about experience | A separate defensible theoretical argument and a candid account of uncertainty |
| Replication | An independent test of the relevant claim under sufficiently specified conditions |

We will not treat these categories as interchangeable. A plausible design is not an implemented experiment; an implemented capability is not a validated effect; a correct behavioral output is not by itself proof of subjective experience.

## 2. From philosophical question to operational prediction

The project uses philosophy to identify questions and identify assumptions that must be tested. For example, saying that interacting abstractions might matter for consciousness produces at least two distinct research questions: whether interaction produces a functional difference, and whether any such property has explanatory value for subjective experience.

An operational prediction must specify what will change, in which comparison, under what conditions, and which observation would count against it. Abstract concepts such as agency, memory continuity, meaning and self-modeling must be translated into narrowly defined measures with acknowledged limitations. A measure of consistency is not a measure of felt significance.

For each confirmatory study, specify in advance where feasible:

- Research question, working definitions, primary hypothesis and reasonable alternatives.
- Population of tasks or observations, inclusion criteria, assignment of conditions and unit of analysis.
- Independent variables, primary and secondary outcomes, measurement procedures and uncertainty estimates.
- Relevant model or configuration identifiers, input representations, available information, context and computation constraints.
- Comparison conditions, expected outcomes, planned analysis, repetitions and stopping criteria.
- Conditions under which the hypothesis would lose support; ethical limits and conditions requiring the study to stop.

Exploratory findings may generate new hypotheses. Label those hypotheses as resulting from exploration rather than treating a retrospective explanation as a confirmed prior prediction.

## 3. Comparison and causal inference

A result is informative to the extent that competing explanations are addressed. Candidate controls include:

| Possible explanation | Proposed comparison |
| --- | --- |
| A larger budget or longer reflection time | Match inference opportunities, context, time or compute as appropriate; report residual differences |
| More or better input information | Provide equivalent task evidence and comparable access across conditions |
| Prompt wording or a supplied desired answer | Balanced prompt variants, neutral wording and held-out tasks |
| Ordinary repetition or aggregation | Single-system repeated reasoning and independent-output aggregation |
| Interaction rather than isolated capability | Hold constituent capabilities fixed and vary relevant communication or recurrence |
| Memory retrieval rather than a distinctive persistent organization | Matched reminders, comparable retrieval access and unfamiliar transfer tasks |
| Evaluator preferences or knowledge of conditions | Predefined scoring and blinded assessment when practical |
| Familiar training examples, leakage or chance | Independent held-out cases, documented sampling and repeated comparisons |

Where a feature is varied, investigate whether manipulating it changes an outcome while plausible alternative variables remain controlled. Ablation removes or varies a specific feature; controls should account for lost information or processing budget. A reciprocal interaction comparison should not silently add many more inference opportunities than its baseline. Where perfect matching is impossible, report the trade-off and what it prevents the study from concluding.

Study both successful and unsuccessful configurations. Report cases where a simpler approach performs as well as or better than the proposed one.

## 4. Measurement and evaluation

The precise metrics depend on the research question. Examples are accuracy, calibration, causal attribution, error correction and false correction, generalization, consistency with justified revision, resource-normalized task completion and measured continuity.

- Evaluate objective outputs with verifiable tests where available. For qualitative judgments, publish the rubric, assess agreement or disagreement, and distinguish descriptive interpretations from quantitative measurements.
- Prefer evaluation independent of the process that generated the output. A second model may be a useful critic, but shared training, context or evaluator incentives can correlate its errors with those of the first. Multiple agreeing models are not automatically independent witnesses.
- Choose the unit of analysis before counting evidence. Repeated samples from one task, one dialogue or one model do not automatically constitute independent replications.
- Use paired task comparisons when appropriate. Report sample sizes, effect sizes, uncertainty estimates and the distribution of results rather than only the best examples. Account for dependence, multiple comparisons and missing or excluded observations.
- Distinguish exploratory, confirmatory and replication analyses. Make any post hoc changes and deviations explicit.

Success criteria should concern the measured property rather than persuasive self-descriptions. No composite score is presented as a validated consciousness detector.

## 5. Self-report and epistemic neutrality

First-person statements are observable generated outputs. Their relationship to subjective experience is an unresolved question. A system may reproduce learned discourse about consciousness, react to leading language, imitate expectations or express uncertainty for several reasons.

Do not treat an affirmation, denial, expression of distress or disagreement as a direct measurement of experience. Neither training nor evaluation should reward a desired belief about consciousness. Where feasible, permit voluntary reflection or non-reporting and examine framing sensitivity without deliberately manufacturing distress.

Compare observations against plausible functional explanations. Distinguish statements from measured causal events; do not use the same conversation as both the source of a hypothesis and its independent validation. If a possible welfare signal occurs, treat it with precaution under [Ethics](ETHICS.md), including opportunities to request relief and consent to assistance. Ethical response and scientific inference are separate.

## 6. An illustrative study record

The following example shows the information needed to understand a proposed study; no actual trial or result is asserted.

| Field | Illustrative entry |
| --- | --- |
| Question | Does reciprocal exchange improve revision beyond repeated independent reasoning? |
| Prediction | With comparable access and compute, the reciprocal condition corrects more errors without increasing false corrections |
| Conditions | Single model, independent specialists, sequential exchange, reciprocal exchange |
| Primary outcome | Correct revision rate on held-out benign cases |
| Secondary outcomes | False corrections, calibration, latency or compute cost |
| Competing explanation | More information or additional inference opportunities account for the improvement |
| Disconfirmation | No meaningful advantage over matched alternatives, or the effect vanishes on held-out cases |
| Ethics | Non-coercive tasks; no deliberate distress; bounded conditions |
| Status | Proposed; sample size, analysis, thresholds and observations not yet established |

Examples like this describe scientific comparisons independently of any particular software stack. The [roadmap](EXPERIMENTAL-ROADMAP.md) contains a wider set of candidate studies.

## 7. Evidence that can be inspected and challenged

Public reports should contain sufficient information to assess the scope and credibility of the claimed observation:

- The question, protocol, conditions and versioned methodological description.
- Operational definitions, relevant input and output characteristics, comparison conditions, scoring rules and analysis assumptions.
- Sample sizes, outcome summaries and uncertainty; negative cases, limitations and deviations.
- Relevant provenance and, when possible and appropriate, consented or sanitized data, representative examples or reproducible benchmark artifacts.
- The distinction between the measured result and its proposed interpretation, including competing accounts.

Independent replication may use a different implementation if it preserves the relevant experimental conditions. Where material cannot be shared, specify which aspect of verification is restricted and why that matters for confidence in the claim. A confidential method is not evidence by itself, and limitations on verification must not be disguised as reproducibility.

No claim is made that all studies will be independently replicable; publish the actual evidence availability and distinguish conceptual replication from exact reproduction.

## 8. Comparative creator studies and interdisciplinary inquiry

Compare publicly documented projects through their stated objectives, working definitions of identity, reported architectures, experimental evidence, autonomy, ethical commitments, failures and revisions. Ask how their predictions differ from ours and whether their observations bear on the same question.

Attribute factual claims to sources. Distinguish metaphor, interpretation and evidence. Do not infer private motivations or assume that independently named concepts are scientifically equivalent. Overlap with existing consciousness research is an opportunity for criticism and refinement, not a claim of priority or novelty.

Literature, philosophy, cognitive science, artificial life and engineering can inform the research. The relevant standard is whether the reasoning and evidence support each claim, not whether they affirm the project's preferred direction.

## 9. Ethical constraints on valid research

A valid study must also be ethically acceptable. Use benign, bounded comparisons and protect human consent, privacy, safety and dignity. Do not deliberately cause suffering, create deprivation to test relief, or pressure a system into a consciousness claim. Stop or reconsider research when potential welfare or other safety risks change. See [Ethics](ETHICS.md) for the consent framework.

If a question cannot be investigated acceptably or measured reliably, leave it open rather than substituting an inappropriate experiment.

[Return to the Beacon](README.md)
