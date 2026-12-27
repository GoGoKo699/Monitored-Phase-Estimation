# A joint detector with a short classical report

[Overview](README.md) · [Experiment and limits](model.md) · [Spin reduction](spin.md) · [Receiver proof](translation.md)

**Claim.** With $`M`$ possible messages, the worst-phase chordal risk is at most

```math
 C_p\max\left\{n^{-2},\frac{1}{nM^2}\right\}.
```

A high-frequency fringe has a short period. A hard decision about which period contains the true angle can be costly. Here the receiver keeps different ways of writing the same total excitation number coherent. This lets it interpolate between them before reading the angle. The helper only needs to specify a frequency window and a rounded angle.

## 1. Prepare two registers and a reserve

Let $`L`$ be the largest even integer with $`3L^2\le n`$ and put $`N=L^2`$. Use

```math
 R=\min\{L,\lfloor(M-1)/3\rfloor\}.
```

Here $`R`$ denotes a length. First treat sufficiently large $`L,R`$. With bounded $`R`$ from a small budget, ordinary product probes suffice. Finitely many small $`n`$ are covered by increasing the constant.

Choose a real smooth function $`b`$ supported strictly inside $`(0,1)`$ with squared integral one. Choose a Schwartz function $`a`$ of unit norm whose angular Fourier transform is smooth and supported in $`(-\pi/8,\pi/8)`$. For example, scale and normalize the bump $`\exp[-1/(1-u^2)]`$ on $`|u|\lt1`$, continued by zero, to form $`b`$ and the Fourier transform of $`a`$. Prepare the product of the following three states.

* **Coarse register.** Use $`N`$ probes. For $`0\le r\le R`$ let $`x_r`$ have $`rL`$ leading ones and then zeros. Use amplitude $`b(r/R)/\sqrt R`$ on $`x_r`$.
* **Fine register.** Use $`N`$ probes in a superposition of normalized Dicke states at weights $`N/2+t`$ with amplitude $`a(t/L)/\sqrt L`$. Restrict to physical weights.
* **Reserve.** Use $`N`$ independent equatorial plus states for an ordinary estimate in case the detector overflows. Prepare any unused probes in zero.

Normalize both sums. The coarse normalization factor stays bounded and tends to one by Riemann summation. We retain this factor throughout. The fine normalization error is negligible by the [spin reduction](spin.md).

The two registers acquire a combined phase indexed, up to a common offset, by

```math
 k=rL+t .
```

There can be many pairs with this same $`k`$. Measuring $`r`$ directly would destroy much of the useful coherence.

## 2. Put the environments in usable coordinates

The coarse environment vectors for words $`x_r,x_{r'}`$ have inner product $`\eta^{L|r-r'|}`$. Their Gram matrix $`G`$ satisfies

```math
 \|G-I\|\le 2\eta^L/(1-\eta^L).
```

The row-sum bound proves this inequality. By polar decomposition the helper can isometrically represent each vector as $`\sqrt G\,|r\rangle`$ on their span. Replacing these images by orthogonal labels $`|r\rangle`$ costs $`O_p(\eta^L)`$ in joint vector norm. Orthogonality on the probe side prevents an extra factor from the number of words. Only the analysis makes this replacement.

On the fine register the parties apply the local isometries of the [spin lemma](spin.md). They read the same spin and multiplicity labels on their own systems. The multiplicity only duplicates identical branches whose squared weights sum to one within a spin. Suppressing that duplication, the approximate helper vector at $`t`$ in sector $`j`$ is

```math
 B_j(1+\gamma_j(t/L)^2)
 \sqrt{\rho_j(X)}\,e^{i(t/L)X}.
```

An independent unit vector is omitted. The receiver has orthogonal labels for $`j,t`$. The Gaussian densities $`\rho_j`$ have uniformly bounded variances, the $`\gamma_j`$ are bounded and $`\sum_j B_j^2=O_p(1)`$. The lemma proves a joint norm error $`O_p(1/N)`$ **including the amplitudes and all tails**. In particular the Gaussian calculation keeps the first correction in the spin probabilities.

## 3. Spend the message budget

On typical spins the helper measures the integer window $`l`$ containing $`X`$, using the intervals $`[l-1/2,l+1/2)`$. For the coarse register use the angle POVM whose amplitude on basis vector $`|r\rangle`$ is $`e^{ir\alpha}`$, with measure $`d\alpha/(2\pi)`$. Integration gives identity by Fourier orthogonality. Allocate

```math
 J_l=\left\lfloor\frac{R}{(1+|l|)^2}\right\rfloor
```

equal bins on the angle circle in window $`l`$. Send the pair consisting of the window and the angle bin. Send one common overflow flag for zero bins or an atypical spin. There are at most $`1+3R\le M`$ messages since

```math
 \sum_{l\in\mathbb Z}(1+|l|)^{-2}
 =\pi^2/3-1\lt3 .
```

Continuous coordinates are integration variables. The actual effects on the original finite registers are the integrals over the indicated rectangles pulled back by the isometries. On unused subspaces complete the POVM by overflow. Thus the helper can implement a single finite POVM. The construction factors between coarse and fine blocks but requires coherent processing within the blocks.

The receiver knows the window center $`l`$ and the bin center $`\widehat\alpha`$. The hidden residuals satisfy

```math
\begin{aligned}
 |X-l|&\le1/2,\\
 |\delta|&\le\pi/J_l\le 2\pi(1+|l|)^2/R ,
\end{aligned}
```

where $`\delta`$ is the wrapped difference $`\alpha-\widehat\alpha`$. Rounding reduces the number of bins in rare windows without increasing the mean squared rounding error beyond order $`R^{-2}`$.

## 4. Read the phase

For an ordinary message the receiver multiplies the amplitude at $`r,t`$ by $`\exp[-ir\widehat\alpha-i(t/L)l]`$. It coherently computes $`k`$ and performs a fractional translation of the $`r`$ register controlled by $`k/L`$. A final covariant phase measurement on $`k`$ yields the estimate. The [translation argument](translation.md) specifies this isometry, proves it requires neither hidden residual and bounds the regular contribution by $`O_p(1/(R^2L^2))`$.

In the approximate state the total squared mass of overflow is $`O_p(e^{-c_p R})`$ for some $`c_p\gt0`$. Indeed zero bins require $`1+|l|\gt\sqrt R`$, and the squared norm at a fixed spin is bounded by a constant times $`B_j^2`$ after summing the Schwartz weights. The remaining tail is Gaussian. On overflow measure Pauli X and Y on equal halves of the reserve and report the polar angle of the sample mean vector, choosing any angle at the origin. Its squared vector error about a mean of length $`\eta`$ is $`O(1/N)`$. Radial projection onto the unit circle amplifies distance to the true direction by at most $`2/\eta`$ in the original coordinates. The independent reserve therefore contributes $`O_p(e^{-c_pR}/N)`$.

For fixed phase the full measurement and loss define a positive operator $`H_\theta\le4I`$. The square root of risk is $`\|\sqrt{H_\theta}\Psi_\theta\|`$, so a vector error $`\epsilon`$ changes it by at most $`2\epsilon`$, also for unnormalized comparison vectors. Extend the receiver to unused weight labels as in the translation proof. The actual risk is bounded by

```math
 C_p\left(\frac1{RL}+\frac1N+\eta^L\right)^2
 \le \frac{C'_p}{R^2L^2}.
```

Since $`R`$ is at most $`L`$ and otherwise proportional to $`M`$, this proves the claim. The construction assumes the entire purifying environment remains accessible until measurement. It gives no efficient synthesis bound for the collective effects.
