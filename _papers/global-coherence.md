---
# The full title (with subtitle, exactly as on arXiv) goes in the header tags; headings use the short one.
title: "Global Coherence: When Every Agent Is Right and the Team Is Still Wrong - A Local-to-Global Semantic Foundation for Multi-Agent Collaboration"
short_title: "Global Coherence: When Every Agent Is Right and the Team Is Still Wrong"
authors: ["Heng, Xin"]
date: 2026-10-01 # first public date (arXiv v1)
venue: arXiv
theme: coherence
arxiv: "2610.02036"
doi: "10.48550/arXiv.2610.02036"
pdf: /assets/pdf/global-coherence.pdf # the posted v3 file, byte for byte
figure: /assets/img/global-coherence-figure-1.png
thumb: /assets/img/global-coherence-figure-3.png
card: /assets/img/global-coherence-card.png
keywords: [multi-agent collaboration, global coherence, LLM agents, harness]
hook: "No participant sees the whole state, so every step can look right while the combined result is wrong."
related: [knowing-is-not-deciding]
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the start of the paper's own caption.
intro: >-
  AI agents share code, documents, tools, and analyses. No participant sees the whole state, so
  every step can look right while the combined result is wrong. We call this the global coherence
  problem. Models propose, and the harness decides what is valid.
highlights:
  - headline: "Reasoning longer, voting or splitting into roles does not recover a missing fact. A harness that owns the state does."
    figure: /assets/img/global-coherence-figure-3.png
    label: Figure 3
    caption: "Headline results, all with the same LLM (models and settings in Section 5)."
  - headline: "Two ways a team fails while every agent is right."
    figure: /assets/img/global-coherence-figure-1.png
    label: Figure 1
    caption: "The two failure modes."
# Abstract from arXiv (v3), word for word.
abstract: >-
  AI agents share code, documents, tools, and analyses. No participant sees the whole state, so
  every step can look right while the combined result is wrong. We call this the global coherence
  problem. It is a problem of state, not only of intelligence: a stronger model decides better
  locally, but cannot see what is missing from its context. The Observation-Aliasing
  Impossibility Theorem gives the exact condition. An agent can always act validly exactly when
  every world consistent with its context allows a common action. When look-alike worlds need
  different actions, no reasoning, role, message, or sample can guarantee the right one; with k
  such worlds whose valid actions are disjoint, the best randomized policy succeeds with
  probability 1/k. Finding the smallest sufficient context is NP-hard, but refinement finds one
  and keeps it current as rules change. A second failure survives full information: valid pieces
  can fail to fit into one world. The same theorem sets the conditions for coherence; sheaves and
  groupoids are one way to meet them. Models propose, and the harness decides what is valid. Ten
  studies test it. On TeamBench, teams overspend a shared budget in 5/5 runs; showing them the
  live count still leaves 4/5, and a harness that owns the budget leaves 0/5. Identity collisions
  that no pairwise check can see appear in 23 of 45 public alignment networks; split-view agents
  create them in 9 of 40 merges, and a network check removes all nine. A frontier LLM solves
  40/40 revision tasks when it sees the deciding event; with the event hidden, no arm that reasons
  longer, votes, or splits into roles significantly beats chance, and a companion study replicates
  this on models from a second provider. In tau2-bench Telecom, after a silent revert, the harness
  scores 1.00 against 0.07 for call-time policy checks. Refinement keeps a sufficient context at
  28% of the cost of sharing every field.
# Newest first. The id is the arXiv version.
versions:
  - version: v3
    date: 2026-11-02
    id: "2610.02036v3"
  - version: v2
    date: 2026-10-15
    id: "2610.02036v2"
  - version: v1
    date: 2026-10-01
    id: "2610.02036v1"
bibtex: |
  @misc{heng2026globalcoherence,
    author        = {Heng, Xin},
    title         = {Global Coherence: When Every Agent Is Right and the Team Is Still Wrong -- A Local-to-Global Semantic Foundation for Multi-Agent Collaboration},
    year          = {2026},
    eprint        = {2610.02036},
    archivePrefix = {arXiv},
    primaryClass  = {cs.AI},
    doi           = {10.48550/arXiv.2610.02036},
    url           = {https://arxiv.org/abs/2610.02036}
  }
---
