---
title: "When Does Diversification Help? Aggregate versus Per-Asset Nonlinear Impact in Multi-Asset Trading"
authors: ["Heng, Xin", "Zhang, Xiaotian Tina"]
date: 2026-09-25 # first version, as printed on the paper
venue: SSRN
theme: economics
ssrn: "7525561"
doi: "10.2139/ssrn.7525561"
pdf: /assets/pdf/diversification.pdf # the posted SSRN file (version of Nov 18, 2026), byte for byte
figure: /assets/img/diversification-figure-1.png
thumb: /assets/img/diversification-figure-3.png
card: /assets/img/diversification-card.png
keywords: [market impact, transaction costs, portfolio trading, nonlinear impact, diversification]
hook: "The central result is that impact pooling changes how the measured value of a nonlinear rule scales with diversification."
# A short intro (sentences from the abstract) and the two results the page leads with. Each
# headline states a finding from the paper; each caption is the paper's own caption.
intro: >-
  Trading moves prices against the trader, and this price impact is concave. For one asset,
  Brokmann et al. (2025) show that a linear trading rule calibrated to an “effective” quadratic
  cost loses only about 0.5–2% of net Sharpe ratio. We ask the same question for correlated
  multi-asset portfolios, where the cost can be charged on the whole portfolio package or on
  each name separately. The literature uses both forms, and neither is settled empirically.
highlights:
  - headline: "Priced as a package, a nonlinear rule’s edge over the best linear rule falls from 2.1% at two names to 0.6% at ten; priced name by name, it stays near 3%."
    figure: /assets/img/diversification-figure-3.png
    label: Figure 3
    caption: "Achieved nonlinear-over-linear gain versus n<sub>eff</sub> under the two cost models (<i>p</i> = 1.3, matched retention)."
  - headline: "For two assets, the cost of staying linear is pinned from both sides: 0.66–2.39% at the square-root law and 2.14–7.23% at stronger curvature."
    figure: /assets/img/diversification-figure-1.png
    label: Figure 1
    caption: "Cost of linearity versus cost exponent <i>p</i>, two assets. Shaded band: lower to upper endpoint of Table 1; at <i>p</i> = 2 both ends are zero."
# Abstract from the posted paper (version of Nov 18, 2026), word for word.
abstract: |
  Trading moves prices against the trader, and this price impact is concave. For one asset,
  Brokmann et al. (2025) show that a linear trading rule calibrated to an “effective” quadratic
  cost loses only about 0.5–2% of net Sharpe ratio. We ask the same question for correlated
  multi-asset portfolios, where the cost can be charged on the whole portfolio package or on
  each name separately. The literature uses both forms, and neither is settled empirically.

  The central result is that impact pooling changes how the measured value of a nonlinear
  rule scales with diversification. Under package pricing, its achieved gain over the best linear
  rule falls roughly as one over the number of independent directions traded: at p = 1.3, from
  2.1% at two names to 0.6% at ten. Under name-by-name pricing it stays near 3%. A broad
  book executed name by name looks safest, yet it is exactly the case in which the measured
  gain does not shrink (Sections 6–11).

  Measured impact does not vanish after the trade; part of it lingers and fades. Adding a
  linear impact channel that decays, from within one period to a realistic power law, makes
  linear rules harder to beat, because a linear charge taxes the large trades a nonlinear
  rule relies on. It also widens the contrast between the cost models: at ten names the
  name-by-name gain rises from about five to seven or eight times the package gain, because
  pooling discounts only the concave part of the cost. How long impact lasts matters; the
  exact shape of its decay does not (Section 8).

  We certify the two-asset cost of linearity from both sides, with a nonlinear policy below
  and an information-relaxation dual bound above: 0.66–2.39% at the square-root law and
  2.14–7.23% at stronger curvature (Section 4). A closed-form elasticity predicts how nonlinear
  the rule should be across a 400-fold range of costs (Section 5). Fitting a separate cost
  coefficient for each kind of trade adds at most 0.45% anywhere measured—less than one-fifth
  of the 2.3-percentage-point measured effect of choosing the cost model. At an aggregate-zero
  point, per-asset impact generally adds a leverage-score condition for one coefficient to
  suffice; we prove this local separation (Section 9, Appendix A.1). The practical order is to
  identify how execution is charged, then decide on nonlinearity, and only then refine the cost
  coefficient.
# SSRN keeps one abstract page and one DOI for all revisions; the dates are the paper's own.
versions:
  - version: Revised
    date: 2026-11-18
  - version: First version
    date: 2026-09-25
bibtex: |
  @misc{heng2026diversification,
    author    = {Heng, Xin and Zhang, Xiaotian Tina},
    title     = {When Does Diversification Help? {Aggregate} versus Per-Asset Nonlinear Impact in Multi-Asset Trading},
    year      = {2026},
    publisher = {SSRN},
    note      = {Working paper},
    doi       = {10.2139/ssrn.7525561},
    url       = {https://ssrn.com/abstract=7525561}
  }
---
