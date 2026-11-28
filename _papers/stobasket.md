---
title: "StoBasket: Joint Upsell and Cross-Sell Optimization for Contribution Margin"
authors: ["Heng, Xin"]
date: 2026-10-16 # first public date (arXiv v1)
venue: arXiv
theme: economics
arxiv: "2610.22768"
doi: "10.48550/arXiv.2610.22768"
pdf: /assets/pdf/stobasket.pdf # the posted v1 file, byte for byte
figure: /assets/img/stobasket-figure-1.png
thumb: /assets/img/stobasket-figure-2.png
card: /assets/img/stobasket-card.png
keywords: [retail, recommender systems, upsell, cross-sell, contribution margin]
hook: "Retail recommenders rank relevance, but retailers earn contribution margin: an upsell earns the margin difference over the item it replaces, whereas a cross-sell earns its full margin."
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the start of the paper's own caption.
intro: >-
  Retail recommenders rank relevance, but retailers earn contribution margin: an upsell earns the
  margin difference over the item it replaces, whereas a cross-sell earns its full margin. We
  introduce joint stochastic basket editing, a formulation in which one policy selects replacement
  and addition offers for an existing basket and values them by expected incremental contribution
  margin.
highlights:
  - headline: "The more upsells and cross-sells interact, the further staged heuristics fall behind the exact joint optimum."
    figure: /assets/img/stobasket-figure-2.png
    label: Figure 2
    caption: "Mean expected-margin gap between the exact joint optimum and each of the five heuristic strategies of Table 2 as the multiplier γ scales all generated upsell-to-cross-sell response terms."
  - headline: "In a constructed example, each offer loses money alone, while the pair earns +$2.60."
    figure: /assets/img/stobasket-figure-1.png
    label: Figure 1
    caption: "Illustration only (constructed counterexample; not calibrated retail data)."
# Abstract from arXiv (v1), word for word.
abstract: >-
  Retail recommenders rank relevance, but retailers earn contribution margin: an upsell earns the
  margin difference over the item it replaces, whereas a cross-sell earns its full margin. We
  introduce joint stochastic basket editing, a formulation in which one policy selects
  replacement and addition offers for an existing basket, values them by expected incremental
  contribution margin, and couples them through displayed-offer, accepted-offer, and
  joint-acceptance response channels. To our knowledge, it is the first formulation in which
  upsell and cross-sell responses are coupled; prior separable treatments are its zero-coupling
  special case. In real-data-calibrated simulations on five public basket datasets, StoBasket
  captures essentially all attainable offer margin: within 0.5% in every default-price setting and
  within 0.7% when the true response lies outside its model family. Correct economic accounting is
  the broadest gain: margin-weighted popularity leaves up to 11% of attainable margin unrealized,
  and a published next-basket recommender leaves 11-52%. Joint selection adds 10.2% of attainable
  margin on Instacart, where premium tiers and add-ons are strongly linked. When offers pay only
  together, the best heuristics lose 64% while exact search stays within 0.5%. For a structured
  subclass, we characterize when staged policies fail and give an exact optimizer that solves every
  tested real basket in 0.13 ms median and at most 111 ms. Profit saturates long before prediction
  accuracy: a correctly structured predictor trained on 5,000 randomized sessions comes within
  0.06% of perfect prediction, while a signal-free one loses 38%. The same estimates yield a
  decision-aware market-basket analysis whose cost does not grow with association order.
versions:
  - version: v1
    date: 2026-10-16
    id: "2610.22768v1"
bibtex: |
  @misc{heng2026stobasket,
    author        = {Heng, Xin},
    title         = {{StoBasket}: Joint Upsell and Cross-Sell Optimization for Contribution Margin},
    year          = {2026},
    eprint        = {2610.22768},
    archivePrefix = {arXiv},
    primaryClass  = {cs.AI},
    doi           = {10.48550/arXiv.2610.22768},
    url           = {https://arxiv.org/abs/2610.22768}
  }
---
