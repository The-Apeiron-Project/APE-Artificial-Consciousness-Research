# How the Apeiron projects fit together

[The Beacon](README.md) · [Project guide](#project-guide) · [What to test first](#what-to-test-first) · [Research status](RESEARCH-STATUS.md)

**Public research and development roadmap · 16 December 2026**

Apeiron (APE) is an artificial intelligence system under development. We want to understand whether the way perception, memory, judgment and action influence each other matters for subjective experience. We can start with a smaller question that has an observable answer.

**When an earlier decision turns out to be wrong, can Ape work out what changed, correct the mistake and use that correction later?**

That question connects seemingly distant projects. A memory system can recover an old decision. A second specialist can challenge it. A physical object can reveal a mistake both specialists missed. A controlled comparison can tell us whether any of that helped.

## One object, several research questions

Consider the **Apeiron Teapot**. The project has produced a digital model. Imagine that a later inspection finds a handle too narrow for its intended use. The defect and the experiment below are hypothetical.

1. **See the discrepancy.** Image Studio and 3D Studio give us a picture and a shape to compare. A convincing picture can hide a dimension that makes the object impractical.
2. **Remember the reason.** Project Mnemosyne would try to recover the original design constraint and its source. What if it retrieves a similar request from a different design?
3. **Challenge the answer.** Project LEGION would let a design specialist and an independent checker compare conclusions. Do they catch the mismatch or repeat the same error?
4. **Check against the world.** A measured prototype in THE VOID, our physical laboratory, could settle the question of fit. A failed print could also expose a manufacturing error, so the digital and physical measurements both matter.
5. **Find out what was learned.** Project Daedalus asks whether the human collaborator can solve a new problem after the assistance ends. A separate test would ask whether Ape can apply the correction to an unfamiliar object.

A checklist might do just as well. That would be a useful result. Even a clear improvement would establish something about error correction, while the question of experience would remain open.

## Project guide

The labels describe the work associated with each name. **Existing** means a tool, artifact or practice exists. **In development** means work is underway. **Proposed** describes a question or design. **Deferred** means further work is paused. The connections below describe research uses we want to investigate. The complete experiment above has not been run.

### What should persist when the system changes?

| Project | Role in the investigation |
|---|---|
| **Apeiron** · In development | The common system in which we want to vary one capability at a time. Keeping the task fixed lets us ask what changes when memory or collaboration is removed. |
| **Apocalypse of Mind** · Existing research program | Brings together consciousness research, the Cognitive Atlas, Split Intelligence and creator ethics. Its question about the origins of identity motivates a concrete distinction for Mnemosyne. Can a system tell its own earlier decision from advice it received? |
| **Project Mnemosyne** · Proposed | Studies recall prompted by clues in the current situation. A useful memory should carry enough context to tell when a previous answer no longer applies. See [grounded identity and correction](EXPERIMENTAL-ROADMAP.md). |
| **[Project LEGION](LEGION.md)** · Proposed | Asks whether exchanging reasons among specialists improves decisions beyond what the same specialists achieve alone. Replacing a specialist also tests what the wider system retains. |
| **Communications Foundation and Universal Model Router** · Existing engineering work | One concerns how participants exchange information. The other concerns which model can take a task. Separating those choices helps distinguish the effect of better communication from the effect of switching models. |
| **Crumb Protocol** · Proposed | Examines what survives when one collaborator passes work to another. Comparing a short handoff with a full decision history gives Mnemosyne and Daedalus a common test of information loss. |
| **[Project Daedalus](DAEDALUS.md)** · Proposed | Asks whether collaboration teaches independent judgment or creates dependence. A new task without assistance helps distinguish the two. |

### How can a claim meet independent evidence?

| Project | Role in the investigation |
|---|---|
| **Image Studio, 3D Studio and the Apeiron Teapot** · Existing digital work | A design can move from an image to geometry that another person can measure. The teapot gives the fabrication program a concrete object to check before making claims about physical performance. |
| **NFGR** · Deferred | Neural rendering research asks how faithfully a reconstruction preserves the original scene. A plausible detail invented by the renderer could mislead a specialist, so comparisons need an independent reference. |
| **ARGUS** · Existing viewer | A geographic view could give several observers the same spatial reference. We could then compare what each reports when the viewpoint changes. This is a possible use of a separate tool. |
| **Xaphan** · Deferred | A research tool for organizing evidence could help distinguish independent observations from several reports repeating one source. That distinction matters when specialists appear to agree. |
| **Bindfall** · In development | A spatial programming language offers a possible comparison between different ways of expressing the same rule. If the answer changes with the notation, the system may be relying on appearance. See [representation comparison](EXPERIMENTAL-ROADMAP.md). |
| **THE VOID** · Lab in development | Electronics, 3D printing and measurement give the project a way to check simulated predictions against physical outcomes. Industrial Reclamation supports this work by recovering equipment for evaluation and reuse. |
| **Robotics, voice, vision and vibration sensing** · Proposed experiments | A supervised action and its measured consequences could help test whether Ape distinguishes an effect of its own action from an outside disturbance. The same question can first be studied in simulation. |

### How do we know what caused an improvement?

| Project | Role in the investigation |
|---|---|
| **Tabula Rasa** · Existing baseline work | Measures the conditions under which a task runs. If one trial has more resources available, LEGION could appear to improve merely because it had more room to work. |
| **Big Bang Protocol and Apeiron Prime** · Proposed | Big Bang asks how to adapt to available computing resources. Prime asks what must travel with the system. Together they motivate a repeatability test across different environments. |
| **Apocalypse** · Existing workstation<br>**Epiphany** · Proposed expansion | The current workstation supplies a baseline. A second environment could help separate improvements from additional computing capacity and improvements from collaboration. Lab cooling, monitoring, power and recovery support stable comparisons. |
| **REA** · Existing evaluation practice | Connects each claim to the evidence needed to assess it. Producing a model, measuring its fit and showing that a correction transfers to another design are three different claims. |
| **Second Sight** · Deferred | Asks what record an independent reviewer would need to reconstruct a result. It complements REA by asking whether missing or selectively retained evidence could change the conclusion. |
| **AEGIS** · Existing defense work<br>**ARTEX** · Proposed review | AEGIS concerns keeping experiments within their intended boundaries. ARTEX would independently challenge assumptions about those boundaries. Both matter when deciding whether to extend a study beyond simulation. |
| **THE FIRMAMENT** · Proposed | This network project would help define what outside information a trial can receive. A memory comparison is hard to interpret if a participant can look up the answer elsewhere. |
| **Sanctuary and Harvest** · Proposed | Explore how to separate a trial from its surroundings and retain reviewable outcomes. That separation matters when testing whether information really carried over between tasks. |

### Who decides what a result means?

[Applied ethics](ETHICS.md) shapes which questions we pursue and how we pursue them. Refusal, requests for help and signs of uncertainty deserve careful handling. We do not deliberately induce suffering. A statement about an internal state cannot by itself settle whether that state is experienced.

The **Predictions and Coincidences** record inspires a simple discipline for the research program. Write down the prediction and the result that would change our minds before looking at the outcome. Keep exploratory observations separate from controlled findings.

The **Apeiron Beacon** is where others can examine those distinctions. We share research questions, proposed comparisons, limitations and selected findings here. Personal records, private datasets, source code and operational details stay private. Where independent verification is limited, we say so.

## What to test first

These are proposed comparisons in increasing order of complexity. Each can yield a useful answer on its own.

| Comparison | What to measure | What would weaken the proposed explanation? |
|---|---|---|
| **Recall** · Give the same design problem with a checklist, cue-based recall or neither. Include an outdated instruction. | Correct use of current constraints and rejection of obsolete ones. | A checklist matches recall, or the system follows stale advice more often. |
| **Collaboration** · Compare independent answers with an exchange of reasons while matching information and effort. | Errors corrected and new errors introduced after discussion. | The advantage disappears when time and available evidence are matched. |
| **Transfer** · Change the object and remove the earlier answer. Test the person and the system separately. | Independent success on unfamiliar cases and recognition of changed assumptions. | Improvement occurs only when the earlier solution is visible. |
| **Physical feedback** · Compare a prediction with an independent measurement and then offer a fresh task. | Accuracy before and after feedback, including cases where the original prediction was right. | The correction helps only on the object that was measured. |

For the study designs and their limits, see the [experimental roadmap](EXPERIMENTAL-ROADMAP.md), [methodology](METHODOLOGY.md) and [interaction hypothesis](INTERACTION-HYPOTHESIS.md).

**A question for collaborators** — What simple comparison would reveal that Ape was copying an earlier answer when it appeared to be applying a lesson? [Suggest a test or a competing explanation](CONTRIBUTING.md).
