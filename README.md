# How much must a phase monitor report?

One bit can restore a perfect interference fringe on $`n`$ dephased qubits. The fringe still repeats $`n`$ times around the circle. How much must the monitor tell the receiver to identify the angle itself?

**At the same budget of order $`\sqrt n`$ possible messages, a joint measurement of the environment reaches inverse-square error. Every fixed set of error parities incurs an extra factor of order $`\log n`$ in the error.**

## Global precision

Each probe experiences the unknown phase once and an independent phase flip of fixed known probability $`0\lt p\lt1/2`$. The helper sends one classical message after the exposure. We optimize the probe and the receiver for worst-case mean squared angular error on the full circle. Every run counts.

| What the helper can do | Number of possible messages needed for inverse-square error |
|---|---|
| Read all flip flags and report fixed binary parities | $`\Theta(\sqrt{n\log n})`$ |
| Measure the purifying environments jointly | $`\Theta(\sqrt n)`$ |

The table counts **possible messages**. In bits, both budgets start at $`\tfrac12\log_2 n`$. Fixed parities cost an additional $`\tfrac12\log_2\log n`$ bits, up to bounded terms. The [two risk laws](science/model.md) cover all budgets.

### Why the difference?

A [parity protocol](science/blocks.md) uses blocks of increasing size. One bit corrects each block. A separate group of probes tells the receiver which period of the fine fringe to use. Even a rare wrong period can dominate the error. The [converse](science/parity.md) shows the logarithmic cost persists for arbitrary overlapping parity checks and entangled inputs.

The [joint detector](science/coherent.md) reports a frequency window and a rounded angle. The probe represents each excitation count in several ways. The receiver [aligns those amplitudes](science/translation.md) across adjacent counts without knowing either exact measurement coordinate.

The helper needs coherent access to the environments for the second construction. No quantum system is sent. **It remains open whether arbitrary nonlinear processing of a measured flip record can achieve the same precision.** The results count probes and messages. They assume unrestricted local processing and give no implementation cost for a collective detector.

## Read and reproduce

* [Science guide](science/README.md) connects the bounds, constructions and [spin approximation](science/spin.md).
* [Study guide](learning/README.md) gives a [four-probe example](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).
* [Related work](references/RELATED_WORK.md) distinguishes local sensitivity from global error. [BibTeX](references/references.bib) and a [reading map](llms.txt) are included.

Run in a fresh Python environment from the repository root.

```sh
python -m pip install -r verification/requirements.txt
python verification/run_checks.py
```

The [finite checks](verification/README.md) compare exact small states, noise inversion, the pilot, the Gaussian phase coordinate and the receiver shift. The asymptotic claims follow from the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
