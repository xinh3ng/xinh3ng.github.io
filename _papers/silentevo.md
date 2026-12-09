---
title: "SilentEvo: How Proactive Agents Learn What to Check, Keep, and Change"
authors: ["Heng, Xin"]
date: 2026-11-12 # first public date
venue: SSRN # moved from Zenodo (v1 2026-11-12, v2 2026-11-16, doi 10.5281/zenodo.24157368), user 2026-12-08
theme: self-improving
ssrn: "7685374"
doi: "10.2139/ssrn.7685374"
pdf: /assets/pdf/silentevo.pdf # the posted Zenodo v2 file, byte for byte (SSRN copy not yet in hand)
figure: /assets/img/silentevo-figure-1.png
thumb: /assets/img/silentevo-figure-1.png
card: /assets/img/silentevo-card.png
keywords: [self-improving agents, proactive agents, silent failures]
# A sentence from the abstract, for cards, search results and link previews.
hook: "Proactive agents, from maintenance planners to LLM agents that triage alerts, watch more cases than they can check, and every case they let go produces no label."
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the start of the paper's own caption.
intro: >-
  Engineered systems fail silently. Proactive agents, from maintenance planners to LLM agents that
  triage alerts, watch more cases than they can check, and every case they let go produces no
  label. We introduce silent evolution: an agent improves its own rules during deployment, taught
  by audits drawn independently of its choices, so the audits include what it skipped.
highlights:
  - headline: "Independent audits find the missing rule in 93 of 96 streams. An agent taught by its own outcomes finds it in none."
    figure: /assets/img/silentevo-figure-3.png
    label: Figure 3
    caption: "Evolution must see what it forgot."
  - headline: "Audits drawn by lot reach the joints the inspection rule never looks at."
    figure: /assets/img/silentevo-figure-1.png
    label: Figure 1
    caption: "The running example: an inspection agent on an offshore wind farm."
# Abstract from the Zenodo record (v2), word for word.
abstract: >-
  Engineered systems fail silently. A crack in a wind-farm joint that nobody inspected leaves no
  record until the structure fails. Proactive agents, from maintenance planners to LLM agents that
  triage alerts, watch more cases than they can check, and every case they let go produces no
  label. Self-improving agents learn from failures they observe, so they cannot learn from these
  omissions. We introduce silent evolution: an agent improves its own rules during deployment,
  taught by audits drawn independently of its choices, so the audits include what it skipped.
  SilentEvo is, to our knowledge, the first agent that learns this way. It learns what not to
  forget at three timescales, cases, rules and evidence, all scored by preventable harm. We prove
  that once verification misses a region, no amount of unverified data can settle a decision. In
  replays, an editor that learns only from its own outcomes, as self-improving agents do today,
  never learns a rule it needs, in 96 of 96 streams. The same number of independent audits finds
  it in 93 and saves 0.78 harm units per queue. Keeping cases by harm instead of recall cuts
  severe misses by 17%, and learning when to hold cuts edits 3.5-fold while preventing more harm
  than the best tuned editor. On the public IMP-MARL structural-maintenance simulator, SilentEvo
  certifies 84.0% of its selected inspections, against 47.6% for historical calibration, and its
  learned editing settings hold on 128 locked fresh streams (p = 7 × 10<sup>−12</sup>).
# Newest first. The id is each version's own DOI.
versions:
  - version: Zenodo v2
    date: 2026-11-16
    id: "10.5281/zenodo.24283813"
  - version: Zenodo v1
    date: 2026-11-12
    id: "10.5281/zenodo.24157369"
bibtex: |
  @misc{heng2026silentevo,
    author    = {Heng, Xin},
    title     = {{SilentEvo}: How Proactive Agents Learn What to Check, Keep, and Change},
    year      = {2026},
    publisher = {SSRN},
    note      = {Preprint},
    doi       = {10.2139/ssrn.7685374},
    url       = {https://ssrn.com/abstract=7685374}
  }
---
