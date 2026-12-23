# Contributing to the Beacon

Apeiron (APE or Ape) is the artificial intelligence system at the center of The Apeiron Project's research. The Beacon is the public research publication and exchange. Independent researchers, developers, philosophers, scientists and students are welcome, including those who disagree with the project's hypotheses.

Useful contributions include links to public projects or papers, alternative theories, experimental methods, reproducible findings, negative results, corrections and constructive criticism.

To initiate contact, use [Issues](https://github.com/The-Apeiron-Project/APE-Artificial-Consciousness-Research/issues) if available. Consider describing your research question, public work (optional), relevant methods, limitations and the exchange you would find useful. You need not disclose your identity or private research.

Respect privacy, authorship and intellectual property. Do not submit credentials, private conversations, sensitive personal information or unpublished third-party materials. Do not deliberately induce suffering in potentially experiencing systems. Participation implies neither access to private infrastructure nor endorsement of consciousness claims.

## Reuse and contributions

Review the [licensing terms](README.md#licensing-and-attribution). Identify third-party sources and permissions before submitting material. Mark verification scripts intended for MIT release with their copyright holder and SPDX-License-Identifier: MIT. Flag any exceptions for review before inclusion.

## Publishing research

Every new publication or substantive research update belongs on the [Beacon homepage](README.md#latest-research) in the same pull request. This includes work published as a section of an existing document, negative results and material corrections.

1. Add a dated entry at the top of **Latest Research**. Link directly to the article or section, describe it in plain language and distinguish a report, proposal, correction or open question.
2. Keep a lasting link in **Research documents** or the [research index](RESEARCH-INDEX.md). Update the [status log](RESEARCH-STATUS.md) when findings or project status change. Before rotating an older feature off the homepage, verify that readers can still find it.
3. Preview the rendered README and follow each new link. Check attribution, evidence limits and privacy. After merging, confirm the links from the public default branch.

Routine formatting and repository maintenance need no news entry.

## Publishing the website and catalog

For each research document, include a plain-text **Abstract** under a level-two heading. End it with the next level-two heading. Identify what was observed, what remains hypothetical and the limits of the evidence. Keep the opening of a work intact when it carries meaning. Add the filename stem, category and topics to `topics.json`. Use uppercase filenames with hyphens. The homepage, contribution guide and navigation index have short descriptions in `build.py` instead.

Run `python3 build.py` from a clean checkout with Python 3.10+ and Pandoc 3 (tested with 3.1.11.1). Review the generated [JSON catalog](research-index.json) and commit it alongside the Markdown. Its version 1 records use lowercase filename stems as IDs. The `related` list contains IDs connected by a link in either direction. Categories describe the type of work, without implying independent verification. Page metadata uses the same abstracts.

Preview `_site/` locally, check the homepage, article links and JSON, and review the publication diff. The site uses a separate `gh-pages` branch. After source changes merge, a maintainer publishes only the freshly built contents of `_site/` at that branch’s root, including `.nojekyll`. Preserve branch history and check the deployed site, sitemap and JSON. Updating Markdown on main alone does not publish the website.

[Return to the Beacon](README.md)
