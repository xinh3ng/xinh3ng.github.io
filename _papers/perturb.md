---
title: "PERTURB: When Can We Trust a Feature Explanation?"
authors: ["Heng, Xin"]
date: 2026-11-12 # first public date
venue: SSRN # moved from Zenodo (v1, 2026-11-12, doi 10.5281/zenodo.24157158), user 2026-12-08
theme: trustworthy
ssrn: "7684599"
doi: "10.2139/ssrn.7684599"
pdf: /assets/pdf/perturb.pdf # the posted Zenodo v1 file, byte for byte (SSRN copy not yet in hand)
figure: /assets/img/perturb-figure-1.png
thumb: /assets/img/perturb-figure-1.png
card: /assets/img/perturb-card.png
keywords: [explainable AI, feature attribution, responsible AI, SHAP, LIME]
hook: "In explainable AI, feature explainers such as SHAP and LIME report a single importance score per feature, even when the evidence actually allows a wider range of values."
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the start of the paper's own caption
# or a sentence from the abstract.
intro: >-
  In explainable AI, feature explainers such as SHAP and LIME report a single importance score per
  feature, even when the evidence actually allows a wider range of values. We present PERTURB, to
  our knowledge the first audit layer for feature explanations. Given what an analyst observes and
  assumes, it certifies an explanation, says which data to collect next, or proves that more data
  of the same kind cannot certify it.
highlights:
  - headline: "Same frozen models, same features: change only how the features pair up, and the response differs by up to 1.8 times."
    figure: /assets/img/perturb-figure-1.png
    label: Figure 1
    caption: "The same frozen models and feature group (inflation, interest rates) under the recorded joint law and under independent recombination."
  - headline: "Two-feature tables certify the full SHAP ranking in 46 to 49 of the 50 states and DC."
    key: "46–49 of 51"
    caption: "It also catches explanations the evidence does not support, proving that one-feature tables support the full ranking for at most one person in 200."
# Abstract from the Zenodo record (v1), word for word.
abstract: >-
  In explainable AI, feature explainers such as SHAP and LIME report a single importance score per
  feature, even when the evidence actually allows a wider range of values. We present PERTURB, to
  our knowledge the first audit layer for feature explanations. Given what an analyst observes and
  assumes, it certifies an explanation, says which data to collect next, or proves that more data
  of the same kind cannot certify it. Its key idea is to perturb the population rather than the
  input: an explanation is an average of model queries over an unknown population, so bounding it
  over every population consistent with the evidence is a linear program, and each verdict comes
  with a certificate or a counterexample population. It needs only queries to a frozen model and
  applies to any explanation of this form, including interventional SHAP values. Three results
  follow. First, a model’s structure decides which population tables can verify its explanation:
  one-feature tables suffice for an additive model, and features that interact need a table of
  those features together. When the tables fall short, PERTURB computes the exact range the
  explanation could take. Second, PERTURB verifies SHAP explanations at scale. On U.S. Census data,
  for a typical person, it certifies the full SHAP ranking from two-feature tables in 46 to 49 of
  the 50 states and DC, depending on the model. It also catches explanations the evidence does not
  support, proving that one-feature tables support the full ranking for at most one person in 200.
  Third, published statistics already verify part of an explanation: from the tables the Census
  Bureau publishes, PERTURB certifies each model’s response to sex and names the release that would
  certify more. We give finite-sample certificates for declared, designed and audited evidence.
  PERTURB separates what the evidence identifies from what it cannot, so a responsible-AI review
  can tell which explanations to rely on.
versions:
  - version: Zenodo v1
    date: 2026-11-12
    id: "10.5281/zenodo.24157159"
bibtex: |
  @misc{heng2026perturb,
    author    = {Heng, Xin},
    title     = {{PERTURB}: When Can We Trust a Feature Explanation?},
    year      = {2026},
    publisher = {SSRN},
    note      = {Preprint},
    doi       = {10.2139/ssrn.7684599},
    url       = {https://ssrn.com/abstract=7684599}
  }
---
