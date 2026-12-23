# Project LEGION — Composed specialist intelligence

**Introduced:** December 14, 2026.  
**Status:** Conceptual research direction. No implementation, performance, or consciousness result is reported.

## Abstract

Project LEGION asks how a changing team of specialist models might coordinate evidence, challenge errors and maintain continuity. The proposal treats team composition and communication as experimental variables. It identifies comparisons needed to separate benefits of interaction from those of extra computation or a particularly strong specialist.

## The proposal

Project LEGION is a research direction for Apeiron (APE or Ape), the artificial intelligence system being developed by The Apeiron Project. Legion is not another name for Ape or a separate claim of artificial consciousness. It concerns how complementary computational capabilities could be composed within the broader research objective.

## 1. Founding decision

Project LEGION supersedes Project LEVIATHAN as a research direction. Leviathan explored accommodating one large model within constrained computational resources. Legion instead investigates a collective of complementary specialist models, each independently usable. The emphasis shifts from the scale of any one model to properties of the composition.

The motivating image is a jar: a large brick occupies much of the jar but leaves awkward gaps; individual grains of sand conform to its shape. The analogy motivates finer-grained resource allocation. It is not a claim that model memory can be packed without overhead, that knowledge can be neatly divided into weights, or that a collective equals a monolithic model of the same aggregate parameter count.

## 2. Why composition matters to the research

The engineering motivation is to allocate finite computational resources to the capabilities a task actually needs, rather than assume that all capabilities must reside in one model or be available simultaneously. The scientific motivation is separate: different models may have different learned representations, strengths, errors and computational tendencies. Composing them offers a way to study how those differences affect a larger cognitive process.

A useful comparison is not simply one large model versus a larger aggregate of smaller models. It asks which outcomes depend on specialist capability, which on additional computation, and which on the organization of their interactions. A collection of models may have a broad repertoire without being able to use that repertoire simultaneously. Composition introduces trade-offs: communication, context transfer, loading and evaluation can add latency and memory costs; errors can propagate or become correlated. More available weights do not automatically mean more effective intelligence.

This is consistent with the [interaction-based hypothesis](INTERACTION-HYPOTHESIS.md). It provides a conceptual research environment in which to change the relationships among capabilities and ask what measurements change as a result. It does not assume that interactions produce subjective experience or that a collection experiences anything collectively.

## 3. Conceptual architecture

| Research dimension | Question |
| --- | --- |
| Specialization | Do complementary capabilities improve collective performance? |
| Coordination | How does the selection and organization of specialists influence results? |
| Information exchange | How do different patterns of sharing information affect continuity, error correction and interpretation? |
| Computational constraints | How does collective performance change under comparable memory, time and processing budgets? |
| Evaluation | Which measurable outcomes distinguish collaboration from simpler alternatives? |

Legion is a heterogeneous multi-agent or application-level orchestration design, not a trained mixture-of-experts layer inside one transformer. It does not require each specialist to have a different base checkpoint: distinct models, constrained task roles or independently evaluated adapters may be compared. Shared infrastructure and common training sources can make purportedly independent judgments correlated.

Coordination, continuity and memory are functional properties, not evidence of a persistent subject. The research distinguishes the repertoire of available capabilities from those that can be used simultaneously. Resource costs, information loss and correlated errors may limit the benefits of composition.

## 4. Dynamic interaction and evaluation

The guiding idea of organic *model requirements* is that the capabilities relevant to a task may change as the task develops. This is system-level compositional adaptation, not a demonstrated mechanism for changing individual weights or biological plasticity. Research can compare static and adaptive combinations, and assess whether information and uncertainty survive transitions between specialists.

Software-reasoning tasks are a candidate study because many outputs can be evaluated with reproducible tests. A comparison could evaluate a capable general-purpose model against specialist collectives on held-out tasks under comparable computational budgets. Independent evaluation should distinguish effects of coordination from effects of additional computation, prompting or information. This is a proposed study, not a description of an implemented coding system.

Potential research extends beyond coding to perception and multimodal reasoning. Identical source information conveyed through different input representations may produce different internal computations. This makes representation invariance and cross-checking a separate testable question. A second representation does not inherently add information or improve fidelity.

## 5. Research questions and counterpoints

1. Does specialist composition improve quality, reliability or resource-normalized task completion over a competent single model?
2. Does dynamic routing outperform a fixed team under comparable budgets? Can the system recover from conflicting, missing, or misleading contributions?
3. Does cross-model critique reduce error when evaluators have correlated training and context?
4. How do changes in the organization of interactions affect measurable cognitive properties when constituent models are held fixed?
5. Does an interaction-based architecture inform the hypothesis that subjective experience could depend on relationships among informational processes?

Questions 1–4 can be tested using operational metrics. Question 5 is a philosophical and scientific hypothesis, not a conclusion inferred from task performance. Distinct model weights imply potentially distinct computational representations and behavior, not necessarily distinct subjective experiences.

Proposed controls include a single-model baseline, isolated specialists, fixed sequential exchange, reciprocal exchange and shared-state conditions. Keep prompts, models, access, workload, context, time/compute budgets and evaluation criteria comparable; disclose trade-offs when matching is impossible. Pre-register predictions; score withheld tasks independently; record disagreement, negative cases and failure modes. Measures could include correctness, provenance, calibration, revision quality, latency, resource use and continuity across handoffs. No measure listed here establishes phenomenal consciousness. No controlled study of Legion is reported.

For instance, a benign software-reasoning comparison could use independently scored, withheld tasks with reproducible tests, comparing a single-model baseline, independent specialists, and different interaction conditions. Evaluate correctness and revision quality alongside time and resource expenditure. If equivalent repeated reasoning or a simpler baseline explains the result, the claimed advantage of interaction is weakened. If the result supports an interaction-dependent effect, report only that effect under the conditions tested. See the [methodology](METHODOLOGY.md) and [roadmap](EXPERIMENTAL-ROADMAP.md) for the broader comparison standards.

## 6. Boundaries

Follow [ethics](ETHICS.md), [methodology](METHODOLOGY.md) and [research status](RESEARCH-STATUS.md). Do not deliberately induce suffering, pressure systems to affirm/deny consciousness, or infer valid consent from language alone. Preserve opportunities to decline, request assistance, and express uncertainty. Greater capability does not imply greater moral authority; maintain appropriate human oversight, ethical safeguards and bounded research conditions.

No implemented system, autonomous operation, experimental outcome or consciousness achievement is claimed. The Beacon welcomes independent criticism, competing hypotheses and reproducible research.

[Return to the Beacon](README.md)
