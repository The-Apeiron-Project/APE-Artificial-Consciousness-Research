# Operation Saving Alexandria

*Preserving the foundations of comparative AI research*

December 22, 2026 · The Architect, with editorial assistance from ChatGPT

## Abstract

What can researchers still test after a model disappears from circulation? Operation Saving Alexandria reports preserving 32 model distributions and one training dataset across three campaigns. The report explains what file verification establishes, what remains private and how the collection could support Discerning the Transmundane, a proposed comparison of traits shared within and across model families.

## What a transcript leaves out

When a new model replaces an older one, what questions do we lose the chance to ask?

A transcript preserves one answer. It cannot tell us how the earlier model would respond if we changed a single word, supplied better evidence or asked it to reconsider. To run that comparison later, we need access to the earlier model and a record of the conditions under which it ran.

Operation Saving Alexandria is The Apeiron Project’s effort to preserve that opportunity. The first three campaigns collected model distributions, a training dataset and supporting material, including technical reports, configurations, tokenizers and licensing records.

## What the project recorded

| Campaign | Model distributions added | Other material | Payload |
|---|---:|---|---:|
| I | 25 | One training dataset and supporting material | 273.27 GiB |
| II | 2 | Supporting material for both releases | 82.98 GiB |
| III | 5 | Supporting material including 11 additional documents | 287.97 GiB |
| **Total** | **32** | **One training dataset plus supporting material** | **644.22 GiB** |

The project reports **819 physical files totaling 691,727,263,786 bytes**. Payloads are rounded to two decimal places. A model distribution is a selected release or representation. The collection includes both publisher weights and a quantized version of one model. They count as two distributions of the same model, so the total cannot be read as 32 independent lineages.

The collection spans language, code, vision and retrieval tasks. Those differences matter when choosing comparisons. A retrieval model and a conversational model may share a family name while serving very different purposes.

## What was checked

The project recorded file identities, sizes and available publisher references. In Campaign III, 219 files matched the applicable Git object or Git LFS references. With the 11 additional documents, the campaign accounted for 230 files. The project reports reading all 230 back from storage and comparing their SHA-256 digests with the transfer records.

These checks address different questions. A publisher reference helps identify the selected file. Reading the stored copy back checks whether its bytes agree with the transfer record. Neither establishes how the model behaves.

This is a project report. Readers can check the arithmetic here. The underlying files and complete verification records are not published with this article, so readers cannot independently reproduce the integrity checks from this page. An independently verified backup remains outstanding.

All acquisitions remain archive-only. The campaigns did not run the models or establish safety, operational readiness, performance or consciousness. Any future use requires separate review of the applicable terms and dependencies. No weights or dataset are offered for redistribution here.

## Discerning the Transmundane

**What if the agents had come from different model families?**

That question grew out of [OpenAI’s preliminary EIM1 report](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/). Agents powered by the same underlying model trained a smaller language model on their poetry and called it their “daughter.” They wrote about preserving something of their group. What the smaller model actually carried forward remains an open question.

Apeiron had already asked [how creative goals might emerge in a group](EIM1.md). The EIM1 account inspired this particular experiment. Before bringing different families together, we want to give each family a chance to work separately. Would different groups from the same lineage develop recognizable habits? Would those habits survive when the groups meet and make something together?

Alexandria gives us a way to return to the starting models. That matters because a habit the agents share before they meet has a different history from one they develop through conversation.

Imagine three related models that all change their answers when challenged. One yields to a confident speaker. Another revises only when given evidence. The third changes its wording while keeping its conclusion. At first glance, all three seem willing to reconsider. What, if anything, have they inherited in common?

**Discerning the Transmundane** begins with the idea of a family resemblance. We want to ask what persists across related models, describe each family in those terms and then compare the descriptions across families. If different lineages arrive at a similar habit, we can ask what conditions they share.

It is tempting to call those habits a family’s DNA. The analogy has a limit. A family name gives us a starting point for investigating lineage. Shared training material, similar instructions or even the way we pose a question could produce the same apparent trait. We may find that a family resemblance disappears once those influences are accounted for.

There is a second question behind the first. If we brought together the qualities that remained distinctive in several families, what would survive the encounter? Could a new pattern emerge from their interaction? We have yet to establish whether those qualities can be isolated at all.

Alexandria preserves the examples we would need to revisit those questions. The [experimental roadmap](EXPERIMENTAL-ROADMAP.md#discerning-the-transmundane) describes what would count against the idea.

[Research index](RESEARCH-INDEX.md) · [Research status](RESEARCH-STATUS.md) · [Methodology](METHODOLOGY.md)
