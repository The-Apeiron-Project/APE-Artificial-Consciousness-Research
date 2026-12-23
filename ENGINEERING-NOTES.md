# Engineering notes

December 19, 2026 · Project reports collected by The Architect

## Abstract

A failed reconstruction prototype, memory measurements and communication checks illustrate how easily a successful metric can obscure an unresolved question. These project reports distinguish consistency from accuracy and available capacity from speed. They identify missing records and comparisons needed for independent reproduction.

## Scope of the reports

These observations come from separate development efforts. The public summaries lack the complete fixtures, run logs and environments needed for independent reproduction.

## NFGR and the problem of a convincing reconstruction

A missing detail in a still image can be filled in plausibly and still be wrong. Across frames, that invented detail might persist or change as the object moves. An evaluation should compare each reconstruction with withheld originals and track the same detail over time. A stable error would pass a test of consistency alone.

**Prototype 36 failed its project check.** Earlier prototypes 29 through 35 were reported as passing. A separate regression suite passed 187 of 187 checks. Those checks covered prior behavior and cannot settle the new prototype’s question. The failure mechanism remains unresolved in this record. Execution is deferred. A useful next report would identify the failed criterion and show a matched earlier case before attributing the change to a design choice.

## Tabula Rasa and available capacity

The project reported about 1,274 MiB more available physical memory and 5,793 MiB more commit headroom under a compute profile. Commit headroom concerns how much additional memory the operating system can promise. Adding the two numbers would double-count capacity. Neither measurement establishes faster inference.

Repeat the same workload under alternating profiles and record starting memory, peak usage, completion time and output quality. That comparison could reveal whether the extra room changes what finishes.

## Communications Foundation

The recorded check totals were 474 passes, zero failures and one skip. The skipped case supplies no evidence of success. Before relying on this result for specialist collaboration, test what happens when a correction arrives after another participant has already acted on an earlier message.

[Research index](RESEARCH-INDEX.md)
