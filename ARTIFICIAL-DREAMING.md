# Artificial Dreaming and Involuntary Imagination

December 22, 2026 · The Architect · Paper 5 of 7 in [Creation and agency](RESEARCH-INDEX.md#creation-and-agency)

*Can an agent choose how to interpret an image it could not choose to see?*

## Abstract

Project Babel separates selection of an image from interpretation of it. This paper adds a third decision, whether to revisit an unexpected feature when doing so costs another opportunity. A paired replay design separates the appeal of particular pixels from the value of planning a search. A proposed transfer task tests whether the revisit helped. No dream experience is claimed.

## The part of a dream one can examine

The motivating observation is familiar from the project’s conversations about imagination. A scene may arrive unbidden, yet leave room to decide what deserves attention. The engineering question begins at that division of control. Can a system make productive use of an encounter it did not arrange?

In the [Gallery of Babel](BABEL.md), an address and a fixed generator specify an image. Imagine a collection of synthetic teapot silhouettes with a small break in one contour. At low resolution the break could be an opening or an artifact of the viewing angle. A second view can resolve it. The system has only one additional view to spend.

## Replay the encounter

For each object, prepare a hidden reference geometry, a set of views and a question about where a probe could pass. Validate that at least one available view resolves the question. Exclude ambiguous reference cases before scoring.

In a planning run, let the agent select the first view from a menu of camera positions. Record its stated prediction before display. In a replay run, a fresh copy receives the same first image without choosing. In an independent run, a sampler selects the initial camera without consulting the agent. Keep the second-view menu and remaining budget identical.

The replay comparison holds pixels fixed but changes planning history. The independent run measures the combined cost of losing control and seeing a different distribution of images. Mixing those comparisons would make a particularly informative first view look like a benefit of choice.

## What would count as useful surprise?

Before a second view, ask the agent to mark the uncertain region and commit to an initial answer or abstain. Then let it select a view. Score the final answer against the reference geometry. Compare with a matched run in which the second camera is drawn at random. Record corrections and newly introduced errors separately.

Next, present an unfamiliar object with the same ambiguity at a different location. If the agent repeatedly seeks the old screen coordinate, the original success may reflect a location cue. If it follows the contour and improves over random viewing, the result supports a transferable search strategy. Repeat with objects lacking any break to measure invented anomalies.

## A narrower interpretation

Predictable visual salience could explain where the agent looks. A simple edge detector selecting the next camera offers a competing baseline. Also compare replay with and without the planner’s written prediction. If supplying that prediction closes a performance gap, accessible context may explain the advantage.

The experiment gives “involuntary” a precise scope. The agent lacked control over the first image. It retained control over the next question. Nothing in the score determines whether there was a felt image, a sleeper or a dream.

See [Synthetic Serendipity](SYNTHETIC-SERENDIPITY.md) for the separate problem of deciding when an unexpected observation becomes useful.

## Authorship and status

The Architect supplied the project concepts and research questions. ChatGPT drafted the prose and helped develop the examples and proposed comparisons from project writings and conversations. This working paper reports no new experimental results.

[Research index](RESEARCH-INDEX.md) · [Beacon](README.md)
