---
title: "Quantum gravity without gravitons in a balloon universe, tested on a quantum computer" # v1.1 title; v1.0 was "Gravity without gravitons in a balloon universe" (page address kept)
authors: ["Heng, Xin"]
date: 2026-12-09 # first public date
venue: Zenodo
theme: science-ai
doi: "10.5281/zenodo.25021454" # all versions
pdf: /assets/pdf/gravity-without-gravitons.pdf # the posted v1.1 file (ballon-paper.pdf), byte for byte; the supplement stays on Zenodo
figure: /assets/img/gravity-without-gravitons-figure-9.png
thumb: /assets/img/gravity-without-gravitons-figure-9.png
card: /assets/img/gravity-without-gravitons-card.png
keywords: [quantum gravity, gravity without gravitons, 2+1 dimensional gravity, Einstein-Maxwell, light-cone quantization, quantum simulation, quantum computing]
hook: "In a balloon universe, gravity has no gravitons, yet it is real and quantum, and a quantum computer can run it exactly."
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the start of the paper's own caption
# or a sentence from the abstract.
intro: >-
  Quantum gravity is famously hard to test. Imagine instead a balloon universe, a two-dimensional
  space with light in it. There, gravity has no gravitons, yet it is real and quantum, and a
  quantum computer can run it exactly. Light still curves space and slows clocks.
highlights:
  - headline: "Four measurements predict the other four within 0.026 rad on IBM’s ibm_fez, with nothing fitted."
    figure: /assets/img/gravity-without-gravitons-figure-9.png
    label: Figure 9
    caption: "Results on the ibm_fez processor (qubits 21–24, positive evolution time; bars are 95% shot intervals). (a) Measured phase minus the product-rule prediction made from the vacuum and the three single-photon phases, for the four held-out settings. Exact gravity agrees to within 0.026 rad."
  - headline: "The clock’s entanglement with the light, which gravity alone creates, is certified."
    key: "≥ 0.575"
    caption: "After a worst-case subtraction for measurement errors, the witness is at least 0.575, where unentangled states cannot exceed 1/2."
# Abstract from the Zenodo record (v1.0, unchanged in v1.1), word for word.
abstract: >-
  Quantum gravity is famously hard to test. Imagine instead a balloon universe, a two-dimensional
  space with light in it. There, gravity has no gravitons, yet it is real and quantum, and a
  quantum computer can run it exactly. Light still curves space and slows clocks. Ashtekar's
  exactly soluble circular Einstein-Maxwell model, recovered by a light-cone reduction motivated by
  Chandrasekaran's null-cone quantization, reduces this universe's full quantum dynamics to one
  exact rule for the light's energy, H = (1 - e^{-gE})/g. The rule never changes photon numbers,
  so four light modes, each empty or holding one photon, are exactly four qubits. Gravity leaves
  three fingerprints. First, each photon slows a probe clock by a fixed factor and the slowdowns
  multiply, so four calibration measurements predict the rest with nothing fitted. Second, this
  compounding creates three- and four-way effects, which theories built only from pairwise
  interactions lack. Third, light in a superposition of amounts puts the clock in a superposition
  of rates, entangling the two. On IBM's ibm_fez quantum processor all three fingerprints are
  confirmed, and every pre-registered acceptance rule passes. On two independent sets of qubits,
  held-out predictions agree within 0.05 rad and the three- and four-way effects come within 4% of
  their exact values; gravity expanded only to second order in g has no four-way effect and falls
  0.64 to 0.79 rad short of it on the same qubits. The clock's entanglement with the light, which
  gravity alone creates, is certified: after a worst-case subtraction for measurement errors, the
  witness is at least 0.575, where unentangled states cannot exceed 1/2. To our knowledge, no
  quantum processor had run the exact quantum dynamics of a universe with light and gravity
  before. We cannot build another universe, but we can build a quantum system that obeys that
  universe's law of quantum gravity.
versions:
  - version: v1.1
    date: 2026-12-09
    id: "10.5281/zenodo.25022653"
  - version: v1.0
    date: 2026-12-09
    id: "10.5281/zenodo.25021455"
bibtex: |
  @misc{heng2026balloon,
    author    = {Heng, Xin},
    title     = {Quantum gravity without gravitons in a balloon universe, tested on a quantum computer},
    year      = {2026},
    publisher = {Zenodo},
    note      = {Preprint},
    doi       = {10.5281/zenodo.25021454},
    url       = {https://doi.org/10.5281/zenodo.25021454}
  }
---
