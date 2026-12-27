# Thirty steps from a fringe to a message budget

[Study guide](README.md) · [Worked bridge](BRIDGE.md) · [Proofs](../science/README.md)

The first twelve steps connect a single dephasing event to an estimation problem on the full circle. The remaining eighteen follow the two different mechanisms that set the precision. Section numbers point to the [interferometry review](https://arxiv.org/pdf/1405.7703v3). In the second part they identify background concepts. The linked project pages supply the new arguments.

## Background and preliminaries

### M01 · What is being measured?

Track the relative phase of a single equatorial qubit through a diagonal gate. Identify angles differing by a full turn.

Start here · Review IV.B.2 · [Experiment](../science/model.md)

### M02 · How does dephasing hide the angle?

Trace out one environment and recover the visibility from the overlap of its two conditional states. This fixes the marginal channel.

Builds on M01 · Review VI.A.3 · [Experiment](../science/model.md)

### M03 · How does a flip become a record?

Measure that environment in the flag basis. Check that the probabilities do not depend on the input even though the conditional sign does.

Builds on M02 · Review VI.A.3 · [Experiment](../science/model.md)

### M04 · What is one message?

Distinguish the number of possible labels from its base-two logarithm. Separate helper outcomes, local labels and the receiver’s final estimate.

Builds on M03 · Review IV.B.2 · [Experiment](../science/model.md)

### M05 · Why measure distance on a circle?

Compare two angles on opposite sides of zero. Relate the squared chord to the first cosine moment and to the squared shortest arc.

Builds on M01 · Review IV.B.2 · [Experiment](../science/model.md)

### M06 · Why can a perfect fringe mislead?

Correct a GHZ sign with one parity and count the remaining identical angles. Explain the coexistence of a steep slope and a poor global estimate.

Builds on M03, M05 · Review V.B · [Experiment](../science/model.md)

### M07 · What carries the signal?

Group basis strings by excitation number. Equal weights share the same phase, leaving a degeneracy that can later store a coherent label.

Builds on M01, M06 · Review V.B · [Experiment](../science/model.md)

### M08 · How does a covariant measurement work?

Integrate the phase vectors to the identity. See why an input phase translates the output distribution without changing its shape.

Builds on M05, M07 · Review IV.B.2 · [Block protocol](../science/blocks.md)

### M09 · Which coherences matter?

Average the first cosine moment to retain neighbors only. Rewrite the loss as a sum of squared changes, including both endpoints.

Builds on M08 · Review V.B · [Charge translation](../science/translation.md)

### M10 · Why choose a sine envelope?

Verify the three-term recurrence with zero endpoints. Use it to explain the inverse-square cost of a contiguous register.

Builds on M09 · Review V.B · [Block protocol](../science/blocks.md)

### M11 · What does a uniform prior buy?

Turn uniform-prior success into a minimax lower bound. Bound the window probability by the dimension of the accessible phase span.

Builds on M05, M07 · Review IV.B.2 · [Experiment](../science/model.md)

### M12 · What would a complete comparison require?

Use conditional states to separate the unreported, fixed-parity and joint experiments. Specify the loss, counted resources and the two proof directions for each law.

Builds on M04, M06, M10, M11 · Review VI.A.3 · [Experiment](../science/model.md)

## Narrative and innovation

### M13 · Can a noisy phase stand in for the probes?

Simulate the marginal using Gaussian rotations and retain only the wrapped sample mean. Explain why this step concerns the unreported channel.

Builds on M02, M11, M12 · Review VI.A.3 · [Experiment](../science/model.md)

### M14 · How much can any message add?

Dominate each subnormalized branch by the marginal. Combine the resulting radius bound with the exposure limit to locate the best possible crossover.

Builds on M13 · Review IV.B.2 · [Experiment](../science/model.md)

### M15 · How can a parity protect a digit?

Fill a block with one binary digit and compute its charge. Show that a single sign correction removes every error on that block.

Builds on M03, M07, M10 · Review V.B · [Block protocol](../science/blocks.md)

### M16 · How is the right period chosen?

Combine a coarse pilot with the sine readout. Bound the actual angular error on wrong-period events using the pilot distance.

Builds on M06, M15 · Review V.B · [Block protocol](../science/blocks.md)

### M17 · Where does the logarithm first arise?

Choose the charge spacing so the truncated pilot error competes with the fine error. Check the spacing against the probe and bit budgets.

Builds on M16 · Review V.B · [Block protocol](../science/blocks.md)

### M18 · What escapes after a parity is sent?

Purify the classical report. Expand equality of two syndromes as a character sum and identify the hidden random mask and independent bit noise.

Builds on M03, M12, M15 · Review VI.A.3 · [Parity bound](../science/parity.md)

### M19 · Why does a noisy list imply a risk bound?

Reveal a hypothetical environment outcome and condition on the resulting list. Relate its posterior charge distribution to adjacent amplitude changes.

Builds on M09, M18 · Review IV.B.2 · [Parity bound](../science/parity.md)

### M20 · How can one test a narrower interval?

Invert a noisy bit on a restricted frequency band. Use the nonnegative kernel to retain at least one true candidate before averaging.

Builds on M18, M19 · Review IV.B.2 · [Parity bound](../science/parity.md)

### M21 · Why is the inverse stable enough?

Subtract the estimated center, sum by parts and track the three-quarter power of the energy. Match the spacing penalty from the pilot.

Builds on M17, M20 · Review V.B · [Parity bound](../science/parity.md)

### M22 · What fails for nonlinear reports?

Apply Walsh inversion to the two-bit AND example. Explain why a negative mask weight limits the proof without settling the intermediate model.

Builds on M18, M21 · Review VI.A.3 · [Parity bound](../science/parity.md)

### M23 · How can a probe avoid a hard choice of period?

Write a charge as a coarse multiple plus a fine offset. Preserve different representations of that charge and count the reserve probes.

Builds on M07, M14, M16 · Review V.B · [Joint protocol](../science/coherent.md)

### M24 · Which spin labels are already shared?

Change basis on both sides of a Dicke shell. Explain the matching real bases, the determinant factor and why neither party sends the spin label.

Builds on M07, M23 · Review VI.A.3 · [Spin reduction](../science/spin.md)

### M25 · What phase must be removed before Fourier transformation?

Pass from the symmetric polynomial to a Gaussian. Cancel the mixed phase and identify the real coordinate that carries the offset.

Builds on M24 · Review VI.A.3 · [Spin reduction](../science/spin.md)

### M26 · How accurate must the approximation be?

Keep the first spin-amplitude correction. Combine typical-spin errors with the binomial and packet tails to bound the vector norm before measuring.

Builds on M09, M25 · Review VI.A.3 · [Spin reduction](../science/spin.md)

### M27 · Which two labels cross the boundary?

Count angle bins by frequency window. Weigh the rounding error against the fourth Gaussian moment and bound overflow with the reserve.

Builds on M04, M23, M26 · Review IV.B.2 · [Joint protocol](../science/coherent.md)

### M28 · Can the receiver shift without the true frequency?

Show the packet stays inside one Fourier period after the reported correction. Construct one translation from total charge alone.

Builds on M08, M25, M27 · Review IV.B.2 · [Charge translation](../science/translation.md)

### M29 · Why does the joint protocol attain the lower bound?

Bound the commutator in the integrated norm, convert the derivative into phase loss and include every approximation and fallback term.

Builds on M14, M26, M28 · Review V.B · [Charge translation](../science/translation.md)

### M30 · What has the measurement changed?

Compare the two optima at a square-root alphabet and translate the gap to bits. Identify the physical access assumptions and explain why nonlinear reporting remains open.

Builds on M12, M21, M22, M29 · Review V.B · [Synthesis](../science/README.md)
