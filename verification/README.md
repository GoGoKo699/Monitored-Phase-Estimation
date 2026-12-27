# Finite checks

[Project overview](../README.md) · [Check script](run_checks.py) · [Dependencies](requirements.txt)

From the repository root, use Python 3.10 or later in an isolated environment.

```sh
python -m pip install -r verification/requirements.txt
python verification/run_checks.py
```

The checks are deterministic. A successful run ends with `All finite checks passed.` The script uses double precision. Each numerical comparison has an explicit tolerance or a finite test range in the code.

## What the checks cover

- **Spin decomposition.** Enumerate all phase errors acting on small Dicke states and diagonalize the resulting density matrices. Compare the full spectra, including multiplicities, with independently computed polynomial spin coordinates.
- **Gaussian approximation.** For $`N=L^2`$ up to 1600, sum Hamming distances within and across weight shells. Compare the exact sector amplitudes with the centered amplitudes and their first correction. Separately test the Gaussian prefactor and the overlaps of weights $`N/2`$ and $`N/2+3L/5`$. This diagnostic extends the approximation to every positive spin and sets its spin-zero term to zero, avoiding a moving asymptotic cutoff.
- **Phase coordinate.** Fourier transform the corrected complex Gaussian on a 256 by 256 grid. Test the cross covariance, frequency variance and complex phases at two displacements.
- **Parity information.** Compute the five-bit environment readout directly for two overlapping parity rows. Compare every transition probability with the noisy list model. Test the single-bit inverse and integrate the triangular kernel with 32 quadrature nodes per half. For two-bit AND, solve for the putative mask weights. The negative entry rules out the same independent-noise representation.
- **Pilot and fine readout.** Combine exact binomial pilot probabilities with a 2048-point grid for the fine error. Check the sine-state chordal cost, the nearest-alias rule, and three finite circular risks, including one near the wrap point.
- **Charge translation.** Use a sinc power of angular bandwidth $`14\pi/120`$, multiplied by a quadratic and a residual phase. Check the translated amplitudes against direct samples on a 512-site Fourier grid. For three envelope lengths compare adjacent-charge energy with the midpoint integral of the analytic derivative. The packet has polynomial tails and the grid is finite. This tests the translation identity and the energy calculation.

These checks cover selected identities and finite examples. The uniform tail estimates, limiting rates and optimization over measurement strategies require the [analytical arguments](../science/README.md).
