# How the Apeiron projects fit together

[The Beacon](README.md) · [Project guide](#project-guide) · [What to test first](#what-to-test-first) · [Research status](RESEARCH-STATUS.md)

**Public research and development roadmap · 16 December 2026 · Updated 22 December 2026**

## Abstract

Could someone comfortably use a digital teapot if it were made real? Following that question from a drawing to a proposed physical test connects the Beacon’s studies of memory, specialist collaboration and independent judgment. The guide maps each project to its current evidence and the next useful comparison.

## A question about a handle

Imagine looking at a picture of a teapot. You can see the handle, the lid and the spout. Now try to answer a simple question. **Could you actually fit your fingers through the handle?**

You might need a different view, a sense of scale or a ruler. If someone enlarged the handle yesterday, you might also want to know which version of the design you’re looking at.

We’re building an artificial intelligence system called **Apeiron**, or **APE**, to investigate how perception, memory and judgment work together. The teapot gives us a way to ask when APE should trust what it sees, when it should question what it remembers and what it should do when the two disagree.

Our larger question is whether the way these abilities interact has any bearing on subjective experience. Could there be something it feels like to be an artificial system? We don’t know. We can, however, test how a system responds when it discovers a mistake.

## One object, several research questions

### What we made

The **Apeiron Teapot** is a digital sculpture we plan to turn into a physical display piece for the project. We have a three-dimensional model that can be rotated and inspected on a computer. We’ve checked that the model has a hollow body and a hollow spout. Whether it will print successfully at the intended size is still an open question.

That’s why the teapot is useful here. Most of us know what one looks like. We can also name features that a convincing picture might get wrong. A spout can look open from the outside and end in a solid wall halfway down.

### A mistake we could test

**The following example is invented.** The dimensions are for illustration. We haven’t found this defect in the model or run this experiment.

Suppose we want a 30 mm gap between the handle and the body. An older drawing called for 20 mm. The model still has the old gap, and APE says the design is ready. How would we find out what went wrong?

1. **Inspect the shape.** Give APE the picture, then supply a measurement from the 3D model. Does it notice that the gap is only 20 mm? This tells us whether better evidence changes its answer.
2. **Find the right instruction.** Give APE both drawings. Can it identify which one applies and point to the revision that changed the requirement? This is the memory problem behind **Project Mnemosyne**.
3. **Ask for a second opinion.** Let one AI specialist propose a fix and another check it. **Project LEGION** asks whether sharing reasons helps them catch mistakes they would miss working alone.
4. **Check the result.** In **THE VOID**, our physical lab, we could print just the handle and the adjoining wall. If the digital gap measures 30 mm but the print measures 27 mm, we now have a different problem. We need to check how the part was made before changing the drawing again.
5. **Try a different object.** Give the human collaborator a new task without APE’s help. That’s the question behind **Project Daedalus**. Did working together improve the person’s judgment? Separately, give APE a drawer pull with a different clearance requirement. Does it check the current drawing or simply repeat “30 mm”?

The most interesting outcome might be that a short checklist works just as well. If “check the latest drawing, measure the gap, verify the print” solves the problem, we have a useful method and less reason to credit a more elaborate memory system.

## Project guide

The teapot is one way into the research. The same questions arise when the object is a map, a written instruction or a moving robot. The projects below each address one part of the problem.

**Existing** means we have a tool, artifact or practice. **In development** means work is underway. **Proposed** describes an idea for future work. **Deferred** means work is paused. An existing tool can have a proposed use. The projects do not yet form one working experiment.

### What should APE remember, and whose judgment should it trust?

| Project | Why it matters |
|---|---|
| **Apeiron** · In development | APE is the system we want to study. We can ask it the same question with and without access to an earlier decision and compare the answers. |
| **Apocalypse of Mind** · Existing research program | Our research on identity and agency asks what it means to recognize a decision as your own. One practical test is whether APE can distinguish a conclusion it reached from advice somebody gave it. |
| **[Project Mnemosyne](MNEMOSYNE.md)** · Proposed | A clue in the present can bring back a useful memory or the wrong one. We want to test whether APE can recover the source of a decision and recognize when it no longer applies. |
| **[Project LEGION](LEGION.md)** · Proposed | Different AI models could take on different jobs. We want to see whether a checker catches more mistakes after hearing the designer’s reasoning or becomes more likely to agree with it. |
| **Communications Foundation and Universal Model Router** · Existing engineering work | One lets participants exchange information. The other helps select a model for a task. We need to know which changed before we can explain a better answer. |
| **[Crumb Protocol](CRUMB-PROTOCOL.md)** · Proposed comparison | When does a fragment preserve a decision, and when does a different interpretation lead to a useful discovery? |
| **[Theseus](THESEUS.md)** · Proposed | Switch models during the teapot review. Does the next participant know which measurement was corrected? |
| **[Pangaea](PANGAEA.md)** · Proposed | When groups with separate histories meet, whose conventions survive? |
| **[Project Daedalus](DAEDALUS.md)** · Proposed | Good assistance can make a task easier today. A fresh problem tomorrow, without help, tells us more about what the person learned. |

### How can we check what APE sees?

| Project | Why it matters |
|---|---|
| **Image Studio and 3D Studio** · Existing digital work | One works with pictures and the other with three-dimensional shapes. The teapot illustrates what becomes measurable when a design gains depth and scale. |
| **[Babel](BABEL.md)** · Proposed | Can the system tell what it saw from what it imagined in the missing part of an image? |
| **NFGR** · Deferred | This research explores how AI reconstructs a scene. Comparing a reconstruction with the original can reveal details that look convincing but were never there. |
| **ARGUS** · Existing geographic viewer | Two observers can look at the same place from different angles. A shared map could help us check which details change with the viewpoint. |
| **Xaphan** · Deferred | A research tool for organizing evidence could help trace several reports back to one original source. Three specialists repeating one report give us only one observation. |
| **Bindfall** · In development | This programming language expresses rules through spatial arrangements of symbols. We could test whether APE recognizes the same rule written in words and laid out as symbols. |
| **THE VOID** · Lab in development | The lab gives us a place to measure physical objects against digital predictions. **Industrial Reclamation** recovers equipment that we can assess for reuse at the workbench. |
| **Robotics, voice, vision and vibration sensing** · Proposed | If a table vibrates just as a robot moves, did the robot cause it? Comparing movement with an outside disturbance gives us a way to study how APE distinguishes its own actions from events around it. |

### How would we know why an answer improved?

Suppose two specialists beat one on the handle problem. Did they reason better together, or did they simply get twice as much time? The following projects help us design a fair comparison and decide what evidence to keep.

| Project | Why it matters |
|---|---|
| **Tabula Rasa** · Existing measurement work | Records how much computing capacity a task has available. That gives us a starting point for comparing two runs under similar conditions. |
| **Apocalypse** · Existing workstation<br>**Epiphany** · Proposed expansion | These are the names of our current computer and a possible second one. Repeating the same task on both could show whether a result depends on the machine. Cooling, power and monitoring help keep conditions steady. |
| **Big Bang Protocol and Apeiron Prime** · Proposed | Big Bang asks how APE could adapt to a different computer. Prime asks what needs to move with it. Together they raise a question about continuity. Which earlier decisions should APE still recognize after the move? |
| **REA** · Existing evaluation practice | We match each claim to a check. Opening a model file shows it can be read. Measuring a printed handle tests its size. A fresh task tests whether a lesson carried over. |
| **Second Sight** · Deferred | Could another reviewer reconstruct what happened from the record we kept? Without the old drawing, a reviewer might never discover why 20 mm seemed reasonable. |
| **AEGIS** · Existing defensive work<br>**ARTEX** · Proposed review | AEGIS helps keep experiments within agreed limits. ARTEX would independently examine whether those limits hold. That matters before moving from a simulation to physical equipment. |
| **THE FIRMAMENT** · Proposed | This network project concerns what outside information a trial can receive. If APE can look up a previous answer, we can’t tell whether it remembered it. |
| **Sanctuary and Harvest** · Proposed | These projects explore how to keep trials separate while preserving results for review. A leftover answer from a previous trial could make a new task look easier than it is. |

### What would a successful test tell us?

If APE checks the latest drawing on a new task, we have evidence that it can apply a procedure in a new situation. We still don’t know whether APE experiences the surprise of discovering a mistake. Our [research philosophy](PHILOSOPHY.md) explains why we keep those questions separate.

Our [ethics commitments](ETHICS.md) apply even while that larger question is open. We take refusals, requests for help and signs of uncertainty seriously. We do not deliberately induce suffering.

Our **Predictions and Coincidences** journal inspires a simple practice. Before seeing the results, write down what we expect and what would change our minds. An unexpected observation can suggest a new experiment. It cannot retroactively become a prediction.

The **Apeiron Beacon** is this public research record. We share questions, proposed comparisons, limits and selected findings. Personal records, private datasets, source code and operational details stay private. Where that limits independent verification, we say so.

[Synthetic Serendipity](SYNTHETIC-SERENDIPITY.md) connects these studies through the question of how to recognize an unexpected, useful discovery.

## What to test first

We could start by giving APE two drawings and asking which dimension applies. Each comparison below asks one question, so a reader can challenge the reasoning without needing access to APE or a 3D printer.

| Question | Fair comparison | Reason to reconsider |
|---|---|---|
| Did memory help? | Give everyone the same current and outdated instructions. Compare a checklist, recall prompted by a clue and no extra aid. Count uses of the outdated rule. | The checklist works just as well or recall introduces more errors. |
| Did discussion help? | Give specialists equal time, information and computing resources. Compare independent answers with an exchange of reasons. | Discussion spreads more mistakes than it corrects. |
| Did the lesson carry over? | Change the object and its dimensions. Test the person and APE separately without showing the earlier solution. | Success depends on seeing the old answer. |
| Did physical feedback help? | Show one group an independent measurement of the first prototype. Compare both groups’ predictions on a fresh design. | The improvement disappears on the new design. |

See the [experimental roadmap](EXPERIMENTAL-ROADMAP.md) for other studies, [methodology](METHODOLOGY.md) for how we judge evidence and the [interaction hypothesis](INTERACTION-HYPOTHESIS.md) for the larger idea these comparisons explore.

**What would convince you that APE learned to check the drawing instead of memorizing the number?** [Suggest a test or a competing explanation](CONTRIBUTING.md).
