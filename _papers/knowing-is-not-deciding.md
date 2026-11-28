---
title: "Knowing Is Not Deciding: Symmetry Breaking and Ownership in Multi-Agent Systems"
authors: ["Heng, Xin"]
date: 2026-11-02 # first public date
venue: Zenodo
theme: coherence
doi: "10.5281/zenodo.23893802" # all versions
pdf: /assets/pdf/knowing-is-not-deciding.pdf # the posted v1 file, byte for byte
figure: /assets/img/knowing-is-not-deciding-figure-1.png
thumb: /assets/img/knowing-is-not-deciding-figure-1.png
card: /assets/img/knowing-is-not-deciding-card.png
keywords: [multi-agent systems, symmetry breaking, ownership, LLM agents]
hook: "Agents that run the same program on the same view make the same choice, however capable the model."
related: [global-coherence]
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the start of the paper's own caption
# or a sentence from the abstract.
intro: >-
  Teams of AI agents open competing fixes for the same failing test. Two support agents both
  answer the same customer, or neither does. These failures occur with sufficient information, so
  a stronger LLM does not remove them. This paper asks whether a team that knows enough can decide.
highlights:
  - headline: "Identical agents make identical choices: all four claim the failing test, or all four defer."
    figure: /assets/img/knowing-is-not-deciding-figure-1.png
    label: Figure 1
    caption: "Four copies of one model with one prompt watch the same CI dashboard."
  - headline: "A harness draw or a recorded owner solves the symmetric tasks that stating the facts solves only 4 times in 80."
    key: "79–80 of 80"
    caption: "Symmetry breaking (a harness draw, or names on a shared roster) and ownership (an owner the harness records) each solved 79 to 80 of the 80 symmetric tasks and left hidden-fact tasks at chance."
# Abstract from the Zenodo record (v1), word for word.
abstract: >-
  Teams of AI agents open competing fixes for the same failing test. Two support agents both
  answer the same customer, or neither does. These failures occur with sufficient information, so
  a stronger LLM does not remove them. Our companion paper, Global Coherence (arXiv:2610.02036),
  asked whether a team knows enough to act. This paper asks whether a team that knows enough can
  decide. That takes two things beyond knowledge: symmetry breaking and ownership. Agents that run
  the same program on the same view make the same choice, however capable the model. The
  obstruction theorem gives the exact condition under which such a team can act validly, and its
  price: singling out one of n agents takes log<sub>2</sub>(n) bits. Random draws tell agents
  apart but never reveal a hidden fact, and the harness, not the model, should draw them.
  Ownership keeps a choice made: forgetting the owner costs time exponential in the length of the
  work. The theory calls for one new harness component, a claim ledger that records who owns each
  contested choice. Seven pre-registered studies on LLM agents show both obligations at work.
  Stating the missing fact restores sufficiency: it solved 80 of 80 hidden-fact tasks, but only 4
  of 80 symmetric ones, where the agents knew everything and still could not tell themselves
  apart. Symmetry breaking (a harness draw, or names on a shared roster) and ownership (an owner
  the harness records) each solved 79 to 80 of the 80 symmetric tasks and left hidden-fact tasks
  at chance. More reasoning effort fixed neither. This double dissociation replicates on models
  from a second provider. Ownership must also last: a four-session task took 17.3 sessions when
  its owner was forgotten, against 4 with a claim ledger.
versions:
  - version: v1
    date: 2026-11-02
    id: "10.5281/zenodo.23893804"
bibtex: |
  @misc{heng2026knowing,
    author    = {Heng, Xin},
    title     = {Knowing Is Not Deciding: Symmetry Breaking and Ownership in Multi-Agent Systems},
    year      = {2026},
    publisher = {Zenodo},
    note      = {Preprint},
    doi       = {10.5281/zenodo.23893802},
    url       = {https://doi.org/10.5281/zenodo.23893802}
  }
---
