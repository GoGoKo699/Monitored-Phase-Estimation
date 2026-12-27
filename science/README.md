# Why the detector changes global phase precision

[Main result](../README.md) · [Background](../learning/README.md) · [Prior work](../references/RELATED_WORK.md) · [Checks](../verification/README.md)

After one parallel exposure, the environments of the probes are separated from the receiver. How should the helper use its bits when it sees noise and cannot see the angle itself?

1. **[One experiment and two bounds](model.md).** The unreported output admits a noisy-angle simulation. Summing the small-window success bound over messages costs a factor of the alphabet size.
2. **[The cost of parity checks](parity.md).** A hypothetical observer of the remaining environment sees a noisy list of possible excitation counts. A positive Fourier kernel and a bound on its inverse through the noise force a logarithmic penalty, even for overlapping checks.
3. **[A matching parity protocol](blocks.md).** Use a coarse estimate to unwrap a sine-weighted register protected by disjoint parities. The cost of a mistake depends on how far the pilot missed.
4. **[The joint protocol](coherent.md).** Encode a single excitation count in several ways. Report a window and a rounded angle. Count every pair of labels and include the overflow cost.
5. **[The spin approximation](spin.md).** Derive the common spin label, the auxiliary Gaussian coordinate and the first correction to the amplitudes. The norm estimate keeps the full quantum superposition.
6. **[The receiver](translation.md).** Translate the label of each representation coherently. One translation works for all frequencies within a window. Bound the phase error by differences across neighboring charges.

## What the logarithm measures

To reach inverse-square error both budgets start at half the base-two logarithm of the probe count in bits. Fixed parities require an additional half logarithm of the logarithm, up to bounded terms. At the same square-root alphabet the risk ratio instead grows like the logarithm of the number of probes.

The comparison is between optimized protocols. They can use different inputs. Whether nonlinear compression of the measured flip string reaches the same order as a joint measurement remains unresolved. The [two-bit AND example](parity.md#5-where-linearity-matters) explains why the proof for linear parities alone cannot decide it.
