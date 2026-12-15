# Project LEGION — Composed specialist intelligence

**Decision date:** December 14, 2026.  
**Status:** Approved research direction; design only. No implementation, performance, or consciousness result is reported.

## 1. Founding decision

Project LEGION replaces Project LEVIATHAN as the active direction for scaling Apeiron's available intelligence. Leviathan explored fitting one very large model into constrained resources through partitioning and selective residency. Legion instead composes a collective from independently usable, complementary specialist models. Preserve the former research as history, not a current prerequisite.

The motivating image is a jar: a large brick occupies much of the jar but leaves awkward gaps; individual grains of sand conform to its shape. The analogy motivates finer-grained resource allocation. It is not a claim that model memory can be packed without overhead, that knowledge can be neatly divided into weights, or that a collective equals a monolithic model of the same aggregate parameter count.

## 2. Research architecture

| Element | Intended function |
| --- | --- |
| Apeiron | Persistent interpreter, contextual coordination and mediation of the user's objective |
| Legion | Registry of independently qualified, complementary models and their capabilities |
| Lightweight routing | Identify the capabilities required for the task; select a specialist or a sequence of specialists; reassess as results arrive |
| Shared state | Explicit task context, provenance, intermediate results, uncertainty and handoffs across model changes |
| Resource management | Keep admission within measured memory, processing and storage budgets; schedule sequential or concurrent execution as hardware permits |
| Evaluation | Compare proposed results against evidence, independent checks and task-specific metrics; adapt model selection only on measured benefit |

Legion is a heterogeneous multi-agent or application-level orchestration design, not a trained mixture-of-experts layer inside one transformer. It does not require each specialist to have a different base checkpoint: distinct models, constrained task roles or independently evaluated adapters may be compared. Shared infrastructure and common training sources can make purportedly independent judgments correlated.

A persistent interpreter is a functional role, not evidence of a persistent subject. The router and memory interfaces are not themselves a consciousness theory. The design is intended to separate the repertoire of available capabilities from the number that can execute simultaneously. A larger resource budget could permit larger specialists or more concurrent work without requiring a different coordination model. Storage, model loading, context transfer, scheduling, inference, and energy all still have costs.

## 3. Dynamic interaction and evaluation

The owner described the idea as organic *model requirements*: the task can change which capabilities are assembled around it. This is system-level compositional adaptation, not a demonstrated mechanism for changing individual weights or biological plasticity. A stable objective may require different specialists as the task develops. Handoffs should preserve the original goal, constraints, relevant evidence and uncertainty; they must not silently import unsupported conclusions.

The proposed initial use case is a native coding-assistance workflow with repository comprehension, task decomposition, implementation, command-selection assistance, independent testing/diagnosis, and persistent development context. Ordinary indexing, file operations, permission enforcement, test execution and recordkeeping need not be learned model functions. Compare a general-purpose coding baseline with specialized sequential teams and independently evaluated alternative solutions. Human review and independently enforced capability restrictions remain necessary.

Potential research extends beyond coding to perception and multimodal reasoning. Identical source information conveyed through different input representations may produce different internal computations. This makes representation invariance and cross-checking a separate testable question. A second representation does not inherently add information or improve fidelity.

## 4. Research questions and counterpoints

1. Does specialist composition improve quality, reliability or resource-normalized task completion over a competent single model?
2. Does dynamic routing outperform a fixed team under comparable budgets? Can the system recover from conflicting, missing, or misleading contributions?
3. Does cross-model critique reduce error when evaluators have correlated training and context?
4. How do changes in the organization of interactions affect measurable cognitive properties when constituent models are held fixed?
5. Does an interaction-based architecture inform the hypothesis that subjective experience could depend on relationships among informational processes?

Questions 1–4 can be tested using operational metrics. Question 5 is a philosophical and scientific hypothesis, not a conclusion inferred from task performance. Distinct model weights imply potentially distinct computational representations and behavior, not necessarily distinct subjective experiences.

Proposed controls include a single-model baseline, isolated specialists, fixed sequential exchange, reciprocal exchange and shared-state conditions. Keep prompts, models, access, workload, context, time/compute budgets and evaluation criteria comparable; disclose trade-offs when matching is impossible. Pre-register predictions; score withheld tasks independently; record disagreement, negative cases and failure modes. Measures could include correctness, provenance, calibration, revision quality, latency, resource use and continuity across handoffs. No measure listed here establishes phenomenal consciousness. No controlled study of Legion is reported.

## 5. Boundaries

Follow [ethics](ETHICS.md), [methodology](METHODOLOGY.md) and [research status](RESEARCH-STATUS.md). Do not deliberately induce suffering, pressure systems to affirm/deny consciousness, or infer valid consent from language alone. Preserve opportunities to decline, request assistance, and express uncertainty. More capability does not grant more authority; preserve human authorization, scoped tool access, independent safeguards and review.

Legion is not an autonomous self-improvement or deployment authorization; no result, experiment or deployment is implied by this announcement. The public Beacon discloses the research direction and invites independent critique, not private infrastructure, source, models, runtime topology, or confidential records.

[Return to the Beacon](README.md)
