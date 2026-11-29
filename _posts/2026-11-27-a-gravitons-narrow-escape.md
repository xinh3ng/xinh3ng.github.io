---
title: "A Graviton’s Narrow Escape — Following the Quantum Gravity Breakthrough from Stanford and GPT-6 Astra"
short_title: "A Graviton’s Narrow Escape"
dek: "A thought experiment with two entangled calcium ions near a black hole’s event horizon"
kicker: Calcium ions in free fall
kind: Notes
date: 2026-11-27
math: true
hook: "Even a perfect reading of the mean energy fits two different accounts of gravity."
thumb: /assets/img/blog/graviton-escape-vs-mass.png
card: /assets/img/blog/a-gravitons-narrow-escape-card.png
# Source: Xin's write-up "Entangled Ions Near a Black Hole" (PDF dated 27 Nov 2026; revision of 29 Nov).
---

On November 25, Stanford physicist Venkatesa Chandrasekaran posted a proposal for quantizing gravity and credited months of work with OpenAI’s GPT-6 Astra on several calculations and proofs. The collaboration made news. Suppose an AI helps derive a new theory and a detector later reads exactly what the theory predicts. How would we know that gravitons carried the energy to the detector? We took that question from Xin Heng’s *Hidden Premise* and designed a thought experiment with two entangled calcium ions falling toward a black hole. <span class="sources">[Chandrasekaran’s preprint, Section 6.2](https://arxiv.org/html/2611.34924v1#S6.SS2) · [Reporting on the collaboration](https://www.businessinsider.com/stanford-physicist-openai-astra-quantum-gravity-smart-people-say-2026-11)</span>

Section 6.2 of the Stanford preprint gives a formula for how weak gravitational fluctuations at two locations are correlated. Our ions occupy those two locations. An excited ion can emit a photon of energy $$h\nu$$, where $$\nu$$ is the transition frequency and $$h$$ is Planck’s constant. The same transition rearranges mass. With the usual coupling of gravity to matter, it can also release that energy as one graviton. The two possible emission sites can interfere. We calculate how much gravitational energy reaches a distant receiver, averaged over many drops. <span class="sources">[Atomic graviton emission](https://arxiv.org/abs/gr-qc/0605052)</span>

Why calcium? Physicists have already entangled calcium-40 ions, and the 729 nm transition we use is well measured. In our setup two ions about 5.1 micrometers apart share one excitation. A laser pulse can flip the relative phase between “A emits” and “B emits” while leaving the energy in the trap fixed. Why a black hole? Near the horizon only a narrow range of directions lets radiation escape. That makes the phase flip matter to a distant observer. We chose four million solar masses, about the mass of Sagittarius A\* at the center of the Milky Way. The model assumes zero spin and gives a horizon radius of about 12 million kilometers. <span class="sources">[Calcium Bell-state experiment](https://doi.org/10.1103/PhysRevLett.92.220402) · [Calcium transition strength](https://doi.org/10.1103/PhysRevA.95.053415) · [Event Horizon Telescope](https://eventhorizontelescope.org/blog/astronomers-reveal-first-image-black-hole-heart-our-galaxy)</span>

Give the receiver every advantage. Let it measure the mean energy exactly, then flip the ions’ phase and measure again. The graviton calculation predicts that the brighter setting delivers 68.2 times as much energy. Classical Einstein waves driven by the same atomic transition predict the same factor, with no adjustment after the flip. **Even a perfect reading of the mean energy fits two different accounts of gravity.** In the language of *Hidden Premise*, these are two possible worlds for what carried the energy. We can tell which setting was brighter. At this order, both readings together still leave open which world we live in.

Think of what the receiver throws away when it adds up the energy. An extra term in a model could shift power from one side of the escape cone to the other. If it preserved the total in each setting, both readings would stay the same. Measuring direction could expose that change. Our two calculated accounts agree even on the angular pattern at this order, which makes them harder to separate.

*What would a distant observer see on a clock?* In a separate timing run the trap sends one 729 nm flash straight out at 1.10 horizon radii and another at 1.01. The clock on the trap measures 3.64 seconds between flashes. Far away, they arrive 190.4 seconds apart, at wavelengths of 15.7 µm and 147 µm. For this fall from rest at infinity the frequency ratio is $$g = 1 - \sqrt{r_s/r}$$, where $$r_s$$ is the horizon radius, and the arrival interval is $$\int d\tau/g$$. <span class="sources">[MIT lecture on signals from an infalling clock](https://ocw.mit.edu/courses/8-033-introduction-to-relativity-and-spacetime-physics-fall-2024/mit8_033_f24_lec20.pdf)</span>

## How the Stanford proposal reaches the ions

Picture a flash of light expanding in every direction. Trace the light front through time and you have what physicists call a *light cone*. Chandrasekaran builds his theory by describing a region using two intersecting surfaces traced out by light, then applying quantum rules to the geometry. For our calculation we use the limit in which a smooth black-hole geometry supplies the background and the radiation is weak. Equation (6.10) gives the leading quantum correlation between small changes in the geometry at two points.

$$G^{+}(x, x') = (\delta_I g)(x) \left( \Sigma^{IJ} + \frac{i\hbar}{2} J^{IJ} \right) (\delta_J g)(x') + O(\hbar^2).$$

The middle of the formula describes the initial fluctuations. $$\Sigma$$ describes their spread, and $$i\hbar J/2$$ accounts for the fact that reversing the order of two quantum field operators can change their product. The two $$\delta g$$ factors carry those fluctuations to the two ion sites. The preprint treats gravity in vacuum. We add the usual interaction with matter and use the leading short-wavelength form of this correlation near the falling trap. That places the calculation in the regime shared by the preprint and standard weak-field quantum gravity. <span class="sources">[Chandrasekaran, Section 6.2 and Appendix D.1](https://arxiv.org/html/2611.34924v1)</span>

*Where the atom enters.* In the falling trap the interaction energy is $$H_{\text{int}} = \tfrac{1}{2} I^{ij} \mathcal{E}_{ij}$$, where $$I$$ is the mass quadrupole and $$\mathcal{E}$$ the tidal field. Differentiating $$G^{+}$$ gives the tidal correlation at the two ion sites. Its component at the atomic frequency sets the emission rate. The cross terms between sites give interference.

The wavelength is 729 nm and the ion spacing about 5 µm. Both are far shorter than the curvature length here, over $$10^{10}$$ m. We use the locally flat emission law with negligible incoming gravitons at this frequency, then follow the outgoing waves along the same paths that light would take. For the $$4s\,{}^{2}S_{1/2},\ m = +1/2$$ and $$3d\,{}^{2}D_{5/2},\ m = +5/2$$ sublevels, the calculated reduced electric quadrupole is $$9.729\, e a_0^2$$. The same electrons carry mass and charge, giving $$I^{ge} = -(m_e/e)\, Q^{ge}$$ for a fixed nucleus. Summing the two gravitational polarizations at $$\omega = 2\pi(411.04\ \text{THz})$$ gives

$$\Gamma^{(1)}_g = \frac{2G\omega^5}{5\hbar c^5} \sum_{ij} \lvert I^{ge}_{ij} \rvert^2 = 8.2204 \times 10^{-43}\ \text{s}^{-1}.$$

This is a rate while the ion is excited. It competes with an optical decay on a timescale of about a second. The squared matrix element measures how strongly this particular change of orbital couples to a tide. Nuclear recoil and relativistic corrections to the mass moment are omitted here. <span class="sources">[Calculated calcium matrix element](https://arxiv.org/pdf/physics/0409038) · [Measured optical frequency](https://pubmed.ncbi.nlm.nih.gov/19257267/)</span>

For two ions, radiation in direction $$\theta$$ acquires the interference factor $$D_s = 1 + sV\cos(2\pi d\cos\theta/\lambda)$$. Here $$d$$ is their radial separation, $$s = \pm 1$$ is the prepared sign, and $$V = 0.985$$ allows for a modeled 20 nm rms spread in relative position. To get the mean energy at infinity, weight each emission by the chance the excitation has survived, the directions that escape, and the energy the receiver gets.

$$\overline{E}_\infty = \Gamma^{(1)}_g h\nu \int_0^T e^{-\gamma_s \tau}\, d\tau \int_{\text{escape}} w_g(\theta)\, D_s\, \frac{\nu_\infty}{\nu}\, d\Omega.$$

Here $$w_g = 5(1 + 6\cos^2\theta + \cos^4\theta)/(64\pi)$$ for the selected transition and $$\gamma_s$$ is the total decay rate, dominated by light. The result averages over all preparations, including those that deliver zero energy.

## Can Einstein’s waves reproduce the signal?

Try to reproduce the weak-field prediction without quantizing gravity. The target is $$1.34 \times 10^{-64}$$ joules per drop, the mean energy reaching infinity from the brighter state. Keep the ions, their phase and the fall, and let Einstein’s classical waves carry the energy. If they deliver the same average, even a receiver that measures it perfectly leaves open whether gravity comes in quanta.

Start with a number measured in a real ion trap. Calcium’s excited state lives for 1.1649 s, and a measured fraction 0.998 of its decays feed the selected optical line. The line rate is therefore $$0.8567\ \text{s}^{-1}$$. At the known line frequency, this rate fixes the strength of the transition. We use that measured transition to drive a classical gravitational wave. <span class="sources">[Measured calcium branching fraction and lifetime](https://doi.org/10.1103/PhysRevA.95.053415)</span>

Both radiation formulas depend on how rapidly the orbital shape changes. For gravity the power is $$G\langle \overset{...}{I}_{ij} \overset{...}{I}_{ij} \rangle/(5c^5)$$. For light it is $$k_e\langle \overset{...}{Q}_{ij} \overset{...}{Q}_{ij} \rangle/(20c^5)$$, with $$k_e$$ the Coulomb constant and both tensors in the same trace-free convention. In the ratio the details of the common electronic motion cancel. For one ion, integrated over all directions,

$$\frac{P_g}{P_{\text{E2}}} = \frac{4 G m_e^2}{k_e e^2} = 9.6024 \times 10^{-43}.$$

Multiply the optical line rate by this ratio and the energy per transition. That fixes the classical wave power. In units of $$h\nu$$ per second it is $$8.2267 \times 10^{-43}$$. Add the two waves with the prepared relative phase, then sum their redshifted energy over the directions that escape. Gravity and light radiate into different angular patterns, so the ratio above must be applied at the source. A separate numerical integration in a different frame gives the classical results below. <span class="sources">[Semiclassical calculation for hydrogen](https://arxiv.org/pdf/gr-qc/0605052)</span>

| Mean gravitational energy at infinity per preparation | Plus state | Minus state |
| --- | --: | --: |
| Stanford low-energy field + calculated atomic transition | $$1.3387 \times 10^{-64}$$ J | $$1.9625 \times 10^{-66}$$ J |
| Classical waves + measured atomic transition | $$1.3397 \times 10^{-64}$$ J | $$1.9640 \times 10^{-66}$$ J |

The 0.076% difference comes from the two atomic calibrations. The squared transition strength has about 1% experimental uncertainty. With identical atomic inputs the two means coincide at this order. To see why, divide the plus column by the minus column in each row. The atomic normalization cancels. The two independent calculations give the same energy ratio, 68.2147. Both use the same angular radiation pattern, interference between sites and redshift on the way out. The black hole selects directions where the phase matters enormously, and both accounts predict how much it matters. <span class="sources">[Underdetermination of scientific theory](https://plato.stanford.edu/entries/scientific-underdetermination/)</span>

One quantum input still matters. Either ion’s average mass distribution is stationary at the optical frequency. Using only that average in Einstein’s equation gives zero line power. Our classical-wave model uses the independently calibrated atomic *transition* and its phase as a source. It supplies a rival prediction for this receiver’s mean energy. A nonzero line would rule out the stationary source while leaving the other two accounts in play.

*When does the energy that gets out actually leave?* Of all the gravitational energy that reaches infinity from the plus state, 84.3% leaves in the first second on the falling clock and only 0.22% in the last. Counting escaping gravitons gives 78.8% and 0.67%, respectively. Early in the drop the excitation is more likely to survive, more directions lead out, and the radiation loses less energy to redshift. The distant receiver records arrivals later.

## What the black hole changes

Place the pair 5.105 µm apart along the radial direction, exactly seven emission wavelengths. The trap and ions fall together, with the center on a radial geodesic from rest at infinity. Prepare the excitation at $$1.10\, r_s$$ and end the measurement at $$1.01\, r_s$$, where $$r_s = 2GM/c^2$$. Both events are outside the horizon. At 4 million solar masses the pair spends 3.64 seconds in this shell. The outward cone that reaches infinity narrows from 7.39° to 0.744° in the falling frame. <span class="sources">[Schwarzschild escape cone](https://adsabs.harvard.edu/pdf/1966MNRAS.131..463S)</span>

At seven wavelengths the two outward amplitudes add for the plus state and nearly cancel for the minus state. The local probabilities of emitting a graviton are $$9.20 \times 10^{-43}$$ and $$9.11 \times 10^{-43}$$, respectively. The probabilities that it reaches infinity are $$1.15 \times 10^{-44}$$ and $$1.60 \times 10^{-46}$$. Most local emission directions wash out the phase difference. A distant observer samples only the narrow outward cone, where the same phase change gives a 72-fold difference in escaping counts. Reduce the separation by just half a wavelength, 0.365 µm, and the brighter state switches.

| Black-hole mass (solar masses) | Time in the shell | Probability of an escaping graviton, plus state |
| --- | --: | --: |
| $$10^5$$ | 0.0911 s | $$5.61 \times 10^{-46}$$ |
| $$4 \times 10^6$$ | 3.64 s | $$1.15 \times 10^{-44}$$ |
| $$4 \times 10^7$$ | 36.4 s | $$1.84 \times 10^{-44}$$ |
| $$4 \times 10^8$$ | 364 s | $$1.93 \times 10^{-44}$$ |
| Arbitrarily large mass, same fractional radii | Grows with mass | $$1.94 \times 10^{-44}$$ |

For this orbit the shell time is $$T = (2r_s/3c)(1.10^{3/2} - 1.01^{3/2})$$. The reason for saturation is the ion’s lifetime. At a fixed fractional radius $$x = r/r_s$$, the local radial tidal gradient is $$2GM/r^3 = c^2/(x^3 r_s^2)$$. Ten times the mass gives one hundredth the tidal gradient and ten times the travel time. The escape cone at a given $$x$$ stays the same for the specified orbit. Once nearly every excitation has decayed near the starting radius, making the trip longer buys little. The large-mass limit follows by holding the cone at its starting value throughout the decay. Even this ideal limit improves on our reference probability by only a factor of 1.69.

<figure class="post-figure">
  <img src="/assets/img/blog/graviton-escape-vs-mass.png" alt="Escape probability per pair, in units of 10 to the minus 44, against black-hole mass from 100,000 to beyond a billion solar masses. The curve rises and levels off near the large-mass limit of about 1.94; the reference fall at 4 million solar masses sits at 1.15." loading="lazy">
</figure>

*Would the black hole pull the ions apart?* Imagine two freely falling marks two meters apart along the radial direction, roughly a person’s height. At the inner edge of our shell, their accelerations differ by just 0.00125 m/s². Across the ion pair the difference is $$3.19 \times 10^{-9}$$ m/s². The ions are confined. Balancing that outward tide against a 1.15 MHz harmonic trap and their electric repulsion shifts the equilibrium spacing by only $$2.0 \times 10^{-23}$$ m. Our interference calculation already allows 20 nm of relative position uncertainty. For this black hole, ordinary control of the trap matters far more to the fringe than tidal stretching does. <span class="sources">[Tidal gravity at human scales, NASA](https://www.nasa.gov/sites/default/files/atoms/files/black_hole_math.pdf)</span>

## What the ion pair can show us on Earth

The brighter state releases 1.70 eV if it emits a graviton. An escaping graviton delivers an average of 0.0726 eV at infinity. Even a perfect all-sky receiver needs $$8.7 \times 10^{43}$$ preparations per expected escaping graviton. Finding both ions in the ground state usually means the energy went into light.

On Earth, flip the Bell sign and count that light. Collect 729 nm photons for one second between 30° and 32° from the ion axis, near a bright fringe of the plus state. Full azimuthal collection and unit efficiency give the following predictions.

| One-second optical measurement | Plus state | Minus state |
| --- | --: | --: |
| Photon probability per preparation | 0.00583 | 0.000120 |
| Expected counts per million preparations of each sign | 5,835 | 120 |

<figure class="post-figure">
  <img src="/assets/img/blog/graviton-optical-fringe.png" alt="Photons per degree per 1,000 pairs against angle from the ion axis, from 25 to 37 degrees. Inside the 30 to 32 degree collection band the plus state is near its peak of about 3, while the minus state is close to zero." loading="lazy">
</figure>

Adding two quantum amplitudes or two calibrated classical fields gives the same 48.8-fold contrast. Common losses reduce the counts. Phase errors and background can change the contrast. Related interference has been measured with two trapped ions. <span class="sources">[Richter et al., two-ion emission](https://doi.org/10.1103/PhysRevResearch.5.013163)</span>

*Can one excitation make two detectors click?* Put a 50:50 beam splitter after the collector and count preparations in which *both* output detectors fire during the one-second window. Turn off the excitation and readout beams during collection. The ideal plus-state pair emits at most one photon on this line, so it gives zero source coincidences. A weak coherent laser reference with the same mean collected energy gives 8.49 coincidences per million preparations. Its mean photon number entering the splitter is $$p = 0.005835$$, so the double-click probability is $$(1 - e^{-p/2})^2$$. At 10% detection efficiency per output the reference falls to 0.085 coincidences per million. A real test must measure detector backgrounds and double-excitation errors. <span class="sources">[Single-photon beam-splitter experiment](https://doi.org/10.1209/0295-5075/1/4/004)</span>

The splitter recovers information the average discards. For gravity we would need, for example, correlations between gravitational detections that violate a classical-wave bound, with detector response and noise independently checked. The tabletop test concerns photons. The gravitational test lies far beyond this setup’s reach. Even evidence for gravitons would leave open which quantum theory describes them. <span class="sources">[Carney, Domcke and Rodd on graviton detection](https://doi.org/10.1103/PhysRevD.109.044009)</span>

Imagine tomorrow’s message from the black hole. Both readings match. Declaring a graviton discovery would assume that only gravitons could give those readings. One rival that predicts both is enough to defeat that inference. In the language of *Hidden Premise* (Section 3.3), the verdict on what carried the energy is “can’t tell yet.” An AI can get the physics right all the way to the receiver. To learn which world we live in, we must ask the receiver a question the two worlds answer differently.
