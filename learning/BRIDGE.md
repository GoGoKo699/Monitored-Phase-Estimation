# Four probes, one sign and four identical answers

[Guide](README.md) · [Milestones](MILESTONES.md) · [Experiment](../science/model.md)

## Turn a photon count into a qubit weight

In [Section V.B of the review](https://arxiv.org/pdf/1405.7703#page=21), $`N`$ is a fixed total photon count. A basis state with $`k`$ photons in the sensing arm acquires $`e^{ik\theta}`$. Here the analogous label $`k`$ counts excited qubits. Many strings have this weight. We can choose one representative, take their symmetric superposition or keep an additional label distinguishing them. Only the weight determines the phase.

Take four qubits in an equal superposition of the all-zero and all-one strings. After the helper reports the total flip parity, the receiver removes the sign. The relative phase is now $`4\theta`$. The angles

```math
 0,\qquad \pi/2,\qquad \pi,\qquad 3\pi/2
```

give exactly the same state. At any fixed guess, the cosines of its four errors cancel. Their mean squared chord is therefore 2. A perfect local correction still leaves a global ambiguity.

## Put the missing weights back

Imagine first that no errors occur. Choose one state at every weight from zero through four. By [IV.B.2](https://arxiv.org/pdf/1405.7703#page=19) the covariant readout compares phases through Fourier amplitudes. For real normalized amplitudes $`u_0,\ldots,u_4`$ the mean loss is

```math
 2-2\sum_{k=0}^3u_k u_{k+1}.
```

For the two endpoint weights every product vanishes. With the sine amplitudes of Eq. (105), the vector is

```math
 \frac1{\sqrt3}
 \left(\frac12,\frac{\sqrt3}2,1,\frac{\sqrt3}2,\frac12\right).
```

The sum is $`\sqrt3/2`$, so the loss drops to $`2-\sqrt3`$. This is an ideal comparison. Under dephasing, the sign on an intermediate string depends on which sites were flipped. The total parity cannot correct all these signs.

## Pay for what the detector tells you

The visibility model in [VI.A.3](https://arxiv.org/pdf/1405.7703#page=28) describes the channel after the environment is ignored. Here the single-qubit contrast is $`\eta=1-2p`$. The additional resource is access to the purifying environment, followed by a limited classical message.

The [parity protocol](../science/blocks.md) uses one sign per binary digit. For example, blocks of sizes two and four carry weights 0, 2, 4 and 6. Their two parities correct all four components. The remaining factor of two means a half turn is still invisible. Separate probes must decide which half of the circle is correct. An occasional mistake can dominate the squared loss. The [lower bound](../science/parity.md) shows that even overlapping checks cannot remove the cost of this ambiguity.

The [joint detector](../science/coherent.md) takes another route. Suppose a coarse step is four and the total charge relative to the center is seven. It can arise from coarse index one and offset three, or index two and offset minus one. These alternatives acquire **the same signal phase**. The receiver can mix them without losing the signal. When the charge increases from seven to eight, a change of basis can align the two sets of amplitudes. The [translation proof](../science/translation.md) shows why this works even though the helper reports only a window and a rounded angle.

This is where the review hands over to the research question. Which part of the discarded environment still reveals the weight, and how closely can the receiver align adjacent weights using a finite report?
