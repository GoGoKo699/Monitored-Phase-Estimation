# What a short environment report can tell the receiver

[Project](../README.md) · [Results and assumptions](../science/model.md) · [BibTeX](references.bib)

How many possible messages suffice for Heisenberg scaling over the full circle? For a fixed phase-flip probability strictly between zero and one half, a joint environment measurement needs an alphabet of order √n for n probes. **Fixed parities of the flip record need order √(n log n) messages.** The optimum for arbitrary nonlinear processing of a measured flip record remains open.

## Local sensitivity and the full circle

[Albarelli et al., Eqs. (16)–(17)](https://arxiv.org/pdf/1803.05891#page=5) show how perfect monitoring restores the noiseless quantum Fisher information of a GHZ probe under parallel dephasing. The total jump count enters only through its parity. [Albarelli, Rossi and Genoni, Eq. (22)](https://arxiv.org/pdf/1910.12549#page=8) give the conditional evolution for general probes in terms of individual detector counts and residual dephasing. The [GHZ example](../science/model.md#why-one-parity-can-suffice-locally) shows why restoring the slope of a fringe still leaves an unknown period.

[Sheng, abstract of version 2](https://arxiv.org/abs/2608.02333v2), addresses compression that preserves quantum Fisher information and describes a monitored qubit family with logarithmic terminal memory for its statistical model. Here the criterion is the worst expected squared error of an angle, averaged over every report and readout at each true phase.

## From a phase estimate to a message budget

The review by Demkowicz-Dobrzański, Jarzyna and Kołodyński develops [covariant measurements and periodic cost in IV.B.2](https://arxiv.org/pdf/1405.7703#page=19), [the sine state and fringe ambiguity in V.B](https://arxiv.org/pdf/1405.7703#page=21) and [local dephasing from imperfect visibility in VI.A.3](https://arxiv.org/pdf/1405.7703#page=28). [Van Dam et al., Procedure 1](https://arxiv.org/pdf/quant-ph/0609160#page=2) and [Eq. (12)](https://arxiv.org/pdf/quant-ph/0609160#page=4) give a binary phase register, Fourier readout and sine amplitudes. The [parity protocol](../science/blocks.md) protects each digit with one block parity and uses a separate pilot to select the period. Its risk bound includes the squared error when the pilot chooses incorrectly.

Without monitoring, [Hayashi, Liu and Yuan, Theorem 1](https://arxiv.org/pdf/2110.01844#page=4) characterize the inverse-probe-count damping threshold for global Heisenberg scaling. Here the dephasing strength stays fixed. [Górecki et al., Theorem 3](https://arxiv.org/pdf/2403.10248#page=4) and [Appendix D](https://arxiv.org/pdf/2403.10248#page=8) bound the unmonitored Holevo information through quantum Fisher information. Adding a classical report increases the information by at most the logarithm of its alphabet size. Combining this observation with the entropy bound for wrapped error gives the same message-dependent lower bound on risk, up to constants.

The [direct proof](../science/model.md#universal-lower-bounds) bounds the chance of landing in any prescribed error radius. The [joint detector](../science/coherent.md) attains the risk bound using a [spin decomposition](../science/spin.md) and a [receiver that aligns amplitudes at equal total charge](../science/translation.md). The stronger [parity lower bound](../science/parity.md) uses linearity to obtain a noisy list of possible charges and inverts the noise over a limited frequency range.

## Related models and proof techniques

- [Monitored Sensing Communication](https://github.com/GoGoKo699/Monitored-Sensing-Communication/blob/4ff74d003c774b4e0fc7bf24f62e5a20d27ba44d/science/protocols.md#a-single-central-bit) uses one central bit to retain a fraction of the local frequency information from transverse flip times. The encoding uses a known operating point.
- [Quantum Erasure Budget Metrology](https://github.com/GoGoKo699/Quantum-Erasure-Budget-Metrology/blob/6898521d143c52e3cd5bf159e87546a413f885ba/science/global-phase.md#converse-for-arbitrary-probes) relates full-circle loss to neighboring charge amplitudes after revealing an erased string. The parity proof adapts that argument to a measurement of the environment left after reporting.
- [Noisy Environment Feedback](https://github.com/GoGoKo699/Noisy-Environment-Feedback/blob/9f34b9e82d42f27c8f71e9d3c198c0e561246477/science/biased-feedback.md#model-and-the-exact-asymmetric-channel-law) compares coherent detection with reading error labels for biased dephasing. Its receiver restores quantum data through a noisy classical report channel. Here the report arrives intact and the receiver estimates a phase.
