---
title: "Gravity Without Gravitons in a Balloon Universe"
kind: Notes
date: 2026-12-09
math: true
hook: "In this study, we let a real quantum computer run the exact quantum gravity of a tiny two-dimensional universe, and gravity left all three of its fingerprints right where the math said it would, down to a clock entangled with light."
thumb: /assets/img/blog/gravity-without-gravitons-figure-2.png
card: /assets/img/blog/gravity-without-gravitons-card.png
# Source: Xin's write-up lazy_agent/ballon/docs/papers/ballon-blog.tex (lazy_agent commit 5f411a90,
# 9 Dec 2026). Published 9 Dec 2026, the day the paper went public on Zenodo (user's call). The
# full-paper links use the permanent Zenodo DOI 10.5281/zenodo.25021454 (always the latest version; user, 9 Dec); when arXiv announces, set both to
# https://arxiv.org/abs/<id> with link text "arXiv:<id>" and say "on arXiv" in the opening.
---

In this study, we let a real quantum computer run the exact quantum gravity of a tiny two-dimensional universe, and gravity left all three of its fingerprints right where the math said it would, down to a clock entangled with light. To our knowledge, no quantum computer had done this before for any universe with light in it. This is the short version; the full paper, with the math, is on Zenodo: [doi:10.5281/zenodo.25021454](https://doi.org/10.5281/zenodo.25021454).

## The hardest experiment in physics

Gravity and quantum mechanics are both superbly tested, but nobody has ever caught them working together. The usual hero of quantum gravity is the graviton, the particle that would carry gravitational waves the way photons carry light. Gravitons interact with matter so feebly that Freeman Dyson argued that detecting even a single one may be impossible in practice.

Our starting point was a brand-new theory: in November 2026, the physicist Venkatesa Chandrasekaran proposed building quantum gravity from light cones, the paths of flashes of light through spacetime, with several of its proofs worked out alongside OpenAI’s GPT-6 Astra. Its predictions for our four-dimensional universe are still far beyond any experiment. So we followed its light-cone approach into a simpler universe, one where gravitons do not exist at all. There, quantum gravity boils down to a rule simple enough for today’s quantum computers to run exactly. Then we ran it on a real IBM quantum computer, and the results landed where we had predicted, in writing, before pressing go.

## An ant on a balloon

Picture an ant living on the skin of a balloon. The rubber surface is its whole universe: it can walk forward, back, left and right, but “up” means nothing to it. Physicists love two-dimensional universes like this, because something remarkable happens in them: Einstein’s gravity can no longer make waves. In our universe, spacetime behaves like a drum skin. It bends around masses, and it can also ripple on its own; gravitons are the quanta of those ripples. On the balloon, space behaves like a sheet of paper. You can fold it, but it cannot ripple. No waves, so no gravitons.

Gravity has not gone away, though. A star on the balloon folds space into a cone, as if someone had cut a wedge out of the paper and taped the edges together (Figure 1). Circles around the star come out shorter than they should, and light passing by is bent. Light gravitates too: its energy reshapes space and slows clocks, and as the light moves, the folds move with it. (To keep the math simple, our balloon is really a flat, round sheet. The physics is the same.)

<figure class="post-figure">
  <img src="/assets/img/blog/gravity-without-gravitons-figure-1.png" alt="Four drawings from left to right: a flat disk with a mass at its center; the same disk with a wedge cut out; the disk folded into a cone with the mass at its tip, labeled lighter star; and a narrower, taller cone labeled heavier star." loading="lazy">
  <figcaption><span class="fig-label">Figure 1.</span> Gravity without waves. A mass removes a wedge from flat space and folds it into a cone; a heavier mass removes a bigger wedge. The cone shows the shape of space, not a direction the ant can travel.</figcaption>
</figure>

## Quantum gravity without gravitons

Now make the light quantum. Put a single photon in a superposition: in the balloon and not in the balloon, both at once. Space follows both possibilities, so a clock at the edge of the balloon ticks at two rates at once, slower if the photon is there and faster if it is not. The clock and the photon become entangled: you cannot describe one without the other. Not a single graviton is involved. In our universe, quantum gravity mixes two things: quantum ripples of space, which are the gravitons, and the quantum shape of space. The balloon pulls them apart. It removes the ripples and keeps the shape, which inherits the light’s quantum uncertainty. That is what we mean by quantum gravity without gravitons, and why the title is not a contradiction.

## One rule runs the whole universe

In the 1990s, Abhay Ashtekar and his collaborators showed that this universe, gravity and light together, can be solved exactly. All of its quantum gravity collapses into one rule for the light’s total energy $$E$$:

$$H = \frac{1 - e^{-gE}}{g},$$

where $$g$$ sets how strong gravity is. Read the rule as a tax on energy. A little light pays almost nothing, but the more light you add, the more each extra photon is taxed, and the total can never pass $$1/g$$. The same tax slows clocks: each photon slows a clock by a fixed factor. Following Chandrasekaran’s light-cone approach, we arrived at the same rule.

The rule has one more gift: it never creates or destroys a photon. Light on the balloon vibrates in fixed patterns, like the notes of a drum, and we pick four of them, called A, B, C and D. If each pattern holds either zero photons or one, each is exactly a qubit, the basic unit of a quantum computer. Four light patterns make four qubits, with nothing left out. A quantum computer can therefore run this universe’s gravity exactly, with no approximation.

## What the quantum computer saw

On December 1, 2026 (UTC), we ran the balloon on ibm\_fez, one of IBM’s 156-qubit quantum processors: a real quantum machine, not a simulation on an ordinary computer. It took about two minutes of machine time. Before running anything, we wrote down and dated our predictions and the rules for passing or failing. Pattern A served as the clock. We filled B, C and D with photons in every combination and measured how fast the clock ran.

**Fingerprint one: slowdowns multiply.** One photon in B made the clock run at 31% of its speed with no other light; one photon in C, at 17%. Gravity’s rule says that with both photons the two slowdowns multiply, like stacked discounts, which predicts 5.4%. The chip measured 5.0% (Figure 2a). Across all eight combinations, four measurements predicted the other four to within 0.026 radians (the unit of how far the clock’s hand has turned), with nothing adjusted. We had promised agreement within 0.06.

**Fingerprint two: effects that pairs cannot make.** Because slowdowns multiply rather than add, gravity creates effects that appear only when three or four light patterns hold photons at once. Weak gravity cannot produce them: kept to first order in its strength, gravity acts only between pairs of patterns, and even at second order it cannot make the four-way effect. Exact gravity predicts a three-way effect of 0.90 radians and a four-way effect of 0.82. The chip gave 0.87 and 0.79, both within 4%.

To make sure the chip was not simply agreeing with anything, we also ran two impostor universes on it, with weak gravity, in circuits of the same size: one built from pairs of patterns (gravity to first order) and one from triples (second order). Their four-way effects came out at 0.05 and 0.11, far below the real one (Figure 2b). And gravity’s multiplication rule failed on them: it missed every prediction for the pairs universe, by up to 2.22 radians, and the three-photon one for the triples universe, by 0.73.

**Fingerprint three: a clock entangled with light.** On December 3 we ran the quantum test. We put patterns B, C and D in a superposition of empty and full, both at once, so the clock had to tick at two rates at once. Gravity alone does this: switch it off, and the clock never becomes entangled with the light. The chip’s state matched the entangled state gravity predicts with a score of 0.84, where no unentangled state can pass 0.5. Then we subtracted the most that faulty measurements could possibly have added, whatever the chip did, and the score was still at least 0.575. The entanglement is certified, not just estimated. Our guess for the size of that subtraction was a little low, which made the test harder, and it still passed. When we deliberately turned the superposition into a mere mixture, the score fell to 0.44, below the line, as it should.

**Again, on different qubits.** Then we repeated the first test on four completely different qubits of the same chip. The three- and four-way effects came out at 0.89 and 0.84, against exact values of 0.90 and 0.82, and four measurements again predicted the other four. Across all three runs, every pass-or-fail rule we wrote down in advance was met.

<figure class="post-figure">
  <img src="/assets/img/blog/gravity-without-gravitons-figure-2.png" alt="Two bar charts. (a) Probe clock speed as a percent of its speed with no other light: 31% with a photon in B, 17% with a photon in C, 5.4% predicted by the rule for both, and 5.0% measured for both. (b) Size of the four-way effect in radians: 0.79 for exact gravity against an exact prediction of 0.82, 0.11 for the cubic theory and 0.05 for the pairwise theory, with error bars." loading="lazy">
  <figcaption><span class="fig-label">Figure 2.</span> Results from IBM’s ibm_fez processor. (a) The clock’s speed with a photon in pattern B, in pattern C, and in both. The hatched bar is gravity’s prediction for both: the product of the two single slowdowns, computed from the unrounded measurements (30.95% and 17.34%), with nothing fitted. (b) The four-way effect in exact gravity and in two impostor theories run on the same chip. Error bars are 95% ranges from counting statistics.</figcaption>
</figure>

## What this means, and what it doesn’t

We cannot build another universe. But we can build a quantum system that obeys that universe’s law of quantum gravity, and the chip is such a system: its qubits followed the balloon’s rule faithfully, entanglement included. What is new: an exactly solved quantum theory of gravity made sharp predictions, quantum ones included, and a real, noisy quantum computer confirmed them, while impostor theories failed on the same chip. This is the balloon’s gravity, not ours: the chip has not detected a graviton, and it has not shown that gravity in our universe is quantum.

Removing a dimension also sorts quantum gravity’s puzzles by where they come from. Exact simulation is hard because of **gravitational waves**: without them, gravity never moves light between patterns, so four qubits hold everything. Step-by-step calculations can still give infinite answers on the balloon, with no gravitons anywhere, so that trouble comes from **quantum mechanics**. And whose clock defines time is a question about **the shape of space**: the same events run at different rates against different distant clocks.

## What comes next

**A balloon on a lab bench.** Picture two facing mirrors, one on a spring. Light pushes the mirror out, lowering every light frequency by the same factor, and with a spring of just the right shape the cavity follows the balloon’s rule exactly. The spring stands in for Einstein’s equations, so it is still a model, but here the light really does reshape its own space.

**Let the balloon expand.** Expansion stretches the light and creates photons in pairs, and no exact solution is known; a quantum computer would then compute something nobody could hand it in advance.

## Further reading

- The full paper: [doi:10.5281/zenodo.25021454](https://doi.org/10.5281/zenodo.25021454).
- A. Ashtekar and M. Varadarajan, Striking property of the gravitational Hamiltonian, Phys. Rev. D 50, 4944 (1994).
- A. Ashtekar, Large quantum gravity effects: unforeseen limitations of the classical theory, Phys. Rev. Lett. 77, 4864 (1996).
- V. Chandrasekaran, An algebraic quantization of gravity from the null cone, [arXiv:2611.34924](https://arxiv.org/abs/2611.34924) (2026).
- S. Carlip, Quantum gravity in 2 + 1 dimensions, [arXiv:2312.12596](https://arxiv.org/abs/2312.12596) (2023).

<p class="post-note"><strong>Acknowledgment.</strong> This work was carried out independently and received no funding. We acknowledge the use of IBM Quantum services for this work. The views expressed are those of the author, and do not reflect the official policy or position of IBM or the IBM Quantum team. AI assistance: OpenAI’s GPT-6.2 and Anthropic’s Claude helped with the derivations, the hardware experiment, the analysis and the writing; the author directed the work and takes responsibility for it.</p>
