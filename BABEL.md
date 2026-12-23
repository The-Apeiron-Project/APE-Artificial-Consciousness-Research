# Project Babel

*Who chooses the next image?*

December 22, 2026 · Proposed study · The Architect, with editorial assistance from ChatGPT

## Abstract

Project Babel proposes using one image generator to study both deliberate exploration and encounters with independently selected images. Replaying identical pixels could help separate the effects of choice and familiarity on recall. A second test asks how reliably a system can recover missing pixels when many completions fit the visible evidence.

## The Gallery of Babel

Imagine a gallery where every picture has an address. Enter the same address twice with the same generator version and the same pixels return. The Gallery of Babel would generate a picture on demand. No enormous collection of image files is necessary.

## One generator, two ways to visit

In **imagination mode**, APE chooses an address, pins details and explores variations. In **dream mode**, an independent sampler chooses the next address. APE cannot inspect the alternatives before the draw. These names describe control of the input. Whether a system experiences an image is a separate question.

Record the first interpretation before revealing the address. Replay the identical pixels in the other mode and ask which associations return. Include fresh observers and vary presentation order to separate the effect of selection from familiarity. Track what was shown, what was associated with it and what was later recalled. A generated detail must remain distinguishable from a recorded observation.

## A picture that fits can still be wrong

Cover half the pixels of a 32 by 32 black-and-white image. Even with every visible pixel fixed, there are 2⁵¹² possible completions. Which evidence could justify choosing one?

A candidate benchmark would test three things separately.

- **Search.** Did the candidate set contain the hidden original?
- **Ranking.** When the original was present, how often did the solver put it first? Compare hidden-pixel accuracy with a simple fill from nearby visible pixels.
- **Inquiry.** If the solver can reveal one more pixel, does its choice improve reconstruction more than a random reveal?

Keep free exploration separate from scored trials. Hide the address and generation seed until scoring. A striking image may be a discovery during exploration and a failed reconstruction during testing.

The [NFGR engineering record](ENGINEERING-NOTES.md) documents an earlier failed check. NFGR remains deferred. No Babel trial or machine dreaming is claimed.

[Synthetic Serendipity](SYNTHETIC-SERENDIPITY.md) · [Research index](RESEARCH-INDEX.md)
