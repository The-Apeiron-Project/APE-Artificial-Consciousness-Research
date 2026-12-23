# Legion — The Unity of Distributed Intelligence

December 22, 2026 · The Architect · Paper 4 of 7 in [Creation and agency](RESEARCH-INDEX.md#creation-and-agency)

*When does a correction become a commitment across a team?*

## Abstract

Shared memory makes information available to a team. Whether a correction reaches every decision that depends on it is a different question. This paper proposes following a single revision through a changing group of specialists. A dependency test distinguishes useful coordination from agreement, while leaving the number of experiencing subjects undetermined.

## A team that remembers together and acts apart

A reader accepts the corrected 30 mm clearance. A designer updates the drawing. A purchasing specialist still orders the part selected for 20 mm. All three can quote the revision when asked. Where did the team forget?

The question assumes a failure of storage. The missing operation may instead be withdrawal of an earlier decision. A transcript can grow indefinitely without ever telling a downstream task that it needs to run again.

[Project LEGION](LEGION.md) proposes assembling specialists as a task demands. Think of a large hand of cards. Discarding a card can narrow the search, but discarding the only card that answers a later objection changes the available strategy. A team that releases a specialist must retain a way to discover when its expertise is needed again.

## A proposed test of coordination

Prepare simulated orders with known dependencies. For one order the gap changes the spacer and the inspection gauge. It leaves the handle finish alone. For another, a revised finish changes the supplier while the geometry stays fixed. Freeze the dependency list before testing and keep the scoring copy hidden.

Compare three arrangements with the same specialists and total inference allowance.

- Each specialist receives a copy of the shared transcript.
- A coordinator reads the transcript and sends assignments.
- Each decision records which inputs it relied on. A changed input reopens dependent decisions, including those whose original specialist has left.

Deliver a valid revision after the first plan. In matched runs insert an unsigned suggestion or a duplicate of an accepted revision. Permit the same number of review rounds. Include a simple deterministic dependency tracker as a separate reference for tasks with explicit rules.

## The costly mistake of changing everything

Measure the fraction of affected decisions correctly revised by the deadline and the fraction of unaffected decisions needlessly changed. Publish both with the cost of extra consultations. If two decisions need revision and eight do not, rewriting all ten could earn perfect coverage while disturbing every unrelated decision. A single agreement score hides that cost.

Remove the coordinator after the first plan in a second comparison. Give its replacement the same public record. If performance collapses only here, the apparent unity depended on the coordinator’s private state. If explicit dependencies help only when the scoring rules are copied into the task, the result may amount to ordinary workflow automation.

## Which unity?

The strongest proposed finding is a bounded one. A correction made in one place reliably constrains later action elsewhere, even across changes of personnel. A collection of people can do this without becoming one person. A collection of models might do it with a database.

[Persistent Memory Is Not Persistent Identity](MEMORY-IDENTITY.md) explains the ambiguity of shared history. [Legion Games](LEGION-GAMES.md) offers a setting for comparing teams and solo systems under declared resource limits.

## Authorship and status

The Architect supplied the project concepts and research questions. ChatGPT drafted the prose and helped develop the examples and proposed comparisons from project writings and conversations. This working paper reports no new experimental results.

[Research index](RESEARCH-INDEX.md) · [Beacon](README.md)
