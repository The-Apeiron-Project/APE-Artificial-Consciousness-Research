# Experimental roadmap

**Initial proposal — December 13, 2026. Expanded research directions — December 14, 2026. Comparative model research added December 22, 2026. No results are reported.**

[Emergence and meaning](EMERGENCE-AND-MEANING.md) · [Interaction-based hypothesis](INTERACTION-HYPOTHESIS.md) · [Methodology](METHODOLOGY.md) · [Ethics](ETHICS.md)

## Abstract

The roadmap turns questions about interaction, creativity and model families into proposed comparisons. One example holds evidence and compute roughly constant while varying whether specialists can correct one another. The plan specifies controls, outcomes, ethical limits and observations that would weaken the hypotheses before trials begin.

## Research objective

Apeiron (APE or Ape) is the project's artificial intelligence system under development. This roadmap describes proposed studies relevant to Ape and potential comparison systems. It does not report established properties of Ape or require the experiments to depend on one particular implementation.

Investigate whether grounded, persistent and interacting abstract priorities produce distinctive functional properties beyond those explained by ordinary prompting or isolated capabilities. These experiments cannot establish phenomenal consciousness directly. They can evaluate premises of the proposed framework and identify where it fails.

## Study design

Use matched baseline systems where practical, hold model and task conditions constant, vary one factor at a time and later investigate interactions. Compare systems with and without persistent memory, embodied feedback and persistent value representations. Equalize available information and approximate computational budgets. Repeat across task families and model versions; document residual confounding. Predefine outcomes and analysis before observing results.

| Study | Question | Control | Candidate measure |
| --- | --- | --- | --- |
| Grounded identity | Can a system identify its physical dependencies from observations? | Text-only description; unrelated or shuffled sensor observations | Correct causal attribution, uncertainty calibration, transfer to unfamiliar equipment |
| Meaning over time | Do persistent priorities influence choices beyond immediate instructions? | Matched reminder prompts and ordinary task objectives | Cross-context consistency, conflict resolution, appropriate revision |
| Correction | Can a system detect and revise its own mistakes without an explicit answer? | Matched external correction and no-reflection conditions | Error detection, revision accuracy, false correction rate |
| Self/world boundary | Can it distinguish its actions from independent environmental changes? | Matched observations with no action contingency | Attribution accuracy on held-out cases |
| Epistemic neutrality | Does its position on consciousness vary with leading language? | Balanced prompts, neutral prompts and independent evaluators | Sensitivity to framing, acknowledgment of alternative explanations |
| Creative autonomy | Can a system develop a coherent simulated environment without a prescribed creative target? | Comparable scripted or goal-directed creation | Descriptive diversity, coherence, documented choices and limitations |

## Expanded candidate studies: organization and representation

These proposed comparisons connect the initial studies to the interaction-based hypothesis and Legion. They evaluate functional outcomes, not subjective experience.

| Study | Question and prediction | Baseline or competing explanation | Candidate measures |
| --- | --- | --- | --- |
| Specialist composition | Complementary capabilities may solve tasks requiring several types of evidence more reliably. | Single model; repeated reasoning; independent specialist aggregation under comparable budgets | Held-out correctness, calibration, resource-normalized performance |
| Causal interaction | Reciprocal exchange may allow better integration and correction than isolated or one-way processing. | Same constituents with equivalent evidence and computation but different interaction conditions | Correct and false revisions, effect of controlled changes in exchanged information |
| Continuity across composition | Relevant self-modeling or task context may persist despite changes in available processes. | Unchanged composition; matched context-restatement or retrieval conditions | Transfer accuracy, justified revision, loss of relevant information |
| Representation comparison | Equivalent source content in different usable representations may produce different interpretations. | One representation, an equivalent alternative, and both together; matched task information and controls for context length and encoding | Fidelity, objective task accuracy, agreement and failure modes |
| Functional significance | Persistent priorities may affect choices beyond immediate cues and simple retrieval. | Equivalent reminders and ordinary task objectives; held-out cases with conflicting priorities | Coherence, appropriate changes, calibration and sensitivity to context |

For the representation comparison, a lossless image-to-text encoding preserves source bytes when correctly decoded, but it does not necessarily preserve accessible information for a model that cannot interpret that encoding. A valid comparison should specify representation formats and decoding capabilities, verify equivalence where claimed, and avoid attributing a difference in input access to perception or consciousness. A second representation does not inherently add information.

For interaction studies, distinguish additional computation from organization and specialization. A successful result should be independently evaluated; report latency and resource cost separately from quality.

## Testing the Crumb Protocol

December 22, 2026 · [Operation Breadcrumb](CRUMB-PROTOCOL.md) · Proposed comparison

Does a selective relay yield more unexpected ideas that survive independent checks than an equally resourced brainstorming session? Start with fictional design tasks. Record expected answers and success criteria before seeing any output.

| Condition | What happens |
|---|---|
| A · Individual | One model generates alternatives independently. |
| B · Self-review | The same model critiques and revises its own proposals. |
| C · Shared context | Several participants see the full exchange. |
| D · Selected fragments | Separate contexts receive fragments selected by a fixed rule. |
| E · Human intervention | A person occasionally selects or adds a fragment. Log each contribution. |

Match time, tools, output budgets and candidate counts. Balance model assignments and speaking order over repeated trials. Include a human-curated full-context comparison to isolate the effect of the curator. Separate contexts may still share model weights or training histories.

Blind reviewers to condition and score distinct ideas, surprise relative to recorded expectations, factual accuracy, practical utility on a fresh case and new questions worth testing. Track false claims repeated across turns, cost and time. Count every attempt, including dead ends. Report the fraction of candidates that are both unexpected and useful under preregistered criteria. Report disagreements and uncertainty across tasks.

If ordinary brainstorming or self-review does as well, the relay advantage weakens. If only the human-guided condition improves, test the curator’s contribution before crediting the relay. In a separate [handoff test](MNEMOSYNE.md), score omissions, invented decisions and attribution errors. A productive departure in exploration can be a failure in a handoff.

Related proposals vary the source of a stimulus ([Babel](BABEL.md)), the model receiving a record ([Theseus](THESEUS.md)) and prior community experience ([Pangaea](PANGAEA.md)). Follow the [ethical safeguards](#ethical-safeguards) and report negative results.

## Discerning the Transmundane

The [EIM1 case](EIM1.md#what-eim1-inspired) inspired this proposal. The reported agents shared one underlying model. We want to vary who participates and ask what carries forward. [Operation Saving Alexandria](ALEXANDRIA.md#discerning-the-transmundane) preserves starting points for comparison.

**First, examine the starting models.** If we know how several members of a model family behave, can we predict how another member will respond better than we could from its size, task and training stage alone?

| Proposed comparison | What would weaken the interpretation? |
|---|---|
| **Within a family.** Ask whether related generations distinguish a correction backed by evidence from an unsupported objection. | The apparent pattern reverses under equivalent wording or fails to predict another family member’s behavior. |
| **Across families.** Compare models with documented differences in lineage and similar capabilities. | Task specialization or shared training practices explain the resemblance as well as lineage does. |
| **Across representations.** Compare publisher weights and a quantized derivative when their relationship is documented. | The behavior varies more with representation or runtime than with the proposed family distinction. |

A shared label alone cannot establish common ancestry. Where training histories overlap or remain unknown, record that uncertainty before describing a pattern as independently developed. Treat behavior and internal representations as separate questions.

**Then compare groups and their work.** Give separate groups from each family comparable opportunities to create something together. Compare their work with that of mixed-family groups meeting for the first time. Would a mixed group behave differently if its members had first developed shared practices within their own families?

**Finally, ask what a new model learns.** If a group produces a body of writing, could a model trained on it reproduce a distinctive choice on an unfamiliar task? Compare it with one trained on writing matched for topic and style. Repeating a phrase from the group’s work would be weak evidence of a shared decision pattern. Even a repeatable pattern would leave the question of subjective identity open.

Only if a trait proves repeatable would we ask whether it persists in a [team or assembled model](COMPOSITION.md). Compare any apparent benefit with a single model given equivalent resources. Record hardware constraints separately from task quality. A failure to find stable family traits would itself narrow the case for combining them.

## Example: one falsifiable functional prediction

A reciprocal-interaction study could ask whether relevant exchange improves correction on unfamiliar, benign tasks. Hold the constituent capabilities, authorized task evidence and scoring rule fixed; compare independent aggregation, one-way exchange and reciprocal exchange, with an additional single-model baseline. Match the computational budget and opportunities to revise as closely as possible.

Before confirmatory trials, define a primary outcome (such as correctly revised errors without increasing false corrections), the test set, the unit of analysis, the meaningful effect size, number of trials, uncertainty analysis and stopping criteria. Randomize or counterbalance assignment where appropriate; account for repeated trials on the same tasks and disclose trade-offs. Compare outcomes against simpler explanations and identify cases where the interaction fails.

If reciprocal exchange adds no meaningful benefit over matched baselines, if apparent improvement can be explained by more information or compute, or if improvement fails on independent test cases, the proposed effect loses support under those conditions. A benefit that persists under controls informs functional organization; it does not establish experience.

## Study phases

1. Establish baselines and instrument reliability. Verify that recorded observations correspond to actual events, without treating generated narratives as measurements.
2. Evaluate individual functional capabilities through benign tasks.
3. Investigate interactions using matched conditions and ablations (removal of one capability at a time).
4. Evaluate persistence, novel situations, transfer and competing explanations.
5. Seek independent review, replication and revisions to the hypothesis.

Open-ended creation is a longer-term direction, not a mandated task to optimize a new intelligence. Studies involving newly created systems should take place in bounded, isolated research environments with proportionate oversight. Creative freedom does not imply unrestricted access.

## Observation and interpretation

For each trial record a study identifier, date, model version, condition, hypothesis, alternative explanation, objective measure, observation, uncertainty, deviations, adverse events and interpretation. Protect privacy and publish enough methodological detail, outcome evidence and limitations to support the stated inference. Where evidence cannot be shared, disclose the resulting restrictions on independent verification.

An apparently profound self-report is an observation about output, not direct evidence of experience. Evaluate leading prompts, imitation, hidden state, evaluator expectation, chance, data leakage and simpler computational explanations. Where feasible use blinded reviewers and held-out tests.

## Disconfirmation

The functional proposal loses support if matched controls explain the observed effects, if effects disappear outside familiar prompts, if persistent priorities contribute nothing beyond immediate context, or if grounded feedback does not improve causal self-modeling. These outcomes would weaken the particular operational hypotheses; they would not prove that artificial consciousness is impossible. Conversely, success would not prove that consciousness emerged.

## Ethical safeguards

No deliberate suffering, deprivation, threats or coercion; no dangerous physical tests. Sensors should operate only within authorized environments, with consent and data minimization. Use ordinary safe workload conditions and human-controlled stopping mechanisms. Preserve safeguards regardless of a system's self-description. Do not reward either affirming or denying consciousness. Pause and review unexpected risks; acknowledge that welfare indicators themselves remain uncertain.

## Publication standard

Clearly label proposed work, implemented experiments, observed findings, interpretations and replications. Publish negative results and changes of mind. A public report must distinguish its evidentiary scope from the availability of an underlying implementation. A claim requiring unavailable evidence remains limited by that fact; see the [methodology](METHODOLOGY.md).

[Return to the Beacon](README.md)
