# Fixed parities achieve the bound

[Overview](README.md) · [Model](model.md) · [Parity lower bound](parity.md) · [Joint measurement](coherent.md) · [Related work](../references/RELATED_WORK.md)

The receiver makes two estimates. A group of individual probes locates the angle roughly on the circle. The remaining probes encode a multiple $`D\theta`$ with high precision. A parity report for each binary digit removes all phase flips on that encoding. The first estimate selects one of the $`D`$ possible angles consistent with the second.

For $`M=2^b`$ we prove a worst-case squared angular error bounded by

```math
C_p\max\left\{\frac1{n^2},\frac{\log(2M)}{nM^2}\right\}.
```

This also bounds the chordal risk by the [loss comparison](model.md). Throughout, $`\delta`$ is shortest angular distance. All probability and expectation bounds are uniform in the true angle.

## 1. A pilot with an exponential tail

Assume $`n\ge8`$ and use two groups of $`m=\lfloor n/4\rfloor`$ probes each, prepared independently in $`|+\rangle=(|0\rangle+|1\rangle)/\sqrt2`$. Measure Pauli $`X`$ on the first group and $`Y`$ on the second. No message is required for these probes. With contrast $`\eta=1-2p`$, the sample means form a complex number

```math
z=\bar X+i\bar Y,\qquad
\mathbb E_\theta z=\eta e^{i\theta}.
```

Take the pilot angle $`\widetilde\theta=\arg z`$, with value zero when $`z=0`$. Write $`U=\delta(\widetilde\theta,\theta)`$. Projection onto the circle of radius $`\eta`$ gives

```math
\frac{2\eta}{\pi}U
\le \eta|e^{i\widetilde\theta}-e^{i\theta}|
\le 2|z-\eta e^{i\theta}|.
```

The projected point is at least as close to $`z`$ as the true point, which gives the second inequality even at zero. If $`U\ge t`$, some coordinate of $`z`$ deviates from its mean by at least $`\eta t/(\sqrt2\pi)`$. Hoeffding's bound for averages of independent signs, a union bound and $`m\ge n/8`$ give

```math
\begin{aligned}
\Pr_\theta(U\ge t)&\le 4e^{-\gamma n t^2},\\
\gamma&=\eta^2/(32\pi^2).
\end{aligned}
```

For any $`s\ge0`$, integrate the tail of $`U^2`$ above $`s^2`$ to get

```math
\begin{aligned}
&\mathbb E_\theta[U^2\mathbf1_{\{U\ge s\}}]\\
&\le 4s^2 e^{-\gamma n s^2}
+\int_s^\infty 8t e^{-\gamma n t^2}\,dt\\
&=4\left(s^2+\frac1{\gamma n}\right)e^{-\gamma n s^2}.
\end{aligned}
```

In particular the pilot alone gives order $`1/n`$ when $`b=0`$. For $`n\lt8`$ a constant estimate has squared error at most $`\pi^2`$, absorbed in the claimed bound by increasing its constant. We take $`b\ge1`$ and $`n\ge8`$ below.

## 2. A binary phase register protected by parities

Let $`K=2^a`$ be the largest power of two at most $`\min(M,n/2)`$. Choose an integer spacing $`D\ge1`$ obeying $`DK\le n/2`$. Its value will be fixed in the last step.

Use $`a`$ disjoint blocks of sizes $`D,2D,\ldots,2^{a-1}D`$. For $`0\le j\lt K`$ let $`|j\rangle_B`$ be the computational string whose block $`i`$ is filled with copies of the binary digit $`j_i`$, with $`j=\sum_{i=0}^{a-1}2^i j_i`$. The string has weight $`Dj`$. In total the blocks use $`D(K-1)`$ probes, leaving room for the pilot. Any unused probes can be set to $`|0\rangle`$.

Prepare the normalized sine state

```math
\begin{aligned}
|\psi\rangle&=\sum_{j=0}^{K-1}u_j |j\rangle_B,\\
u_j&=\sqrt{\frac{2}{K+1}}\,
\sin\left(\frac{\pi(j+1)}{K+1}\right).
\end{aligned}
```

Normalization follows by summing the squared sines, which gives $`(K+1)/2`$. The helper returns the parity $`s_i`$ of the flips in block $`i`$ for every $`i`$. These are fixed disjoint parity rows. They use $`a\le b`$ bits. The error on term $`j`$ is the sign $`(-1)^{\sum_i j_i s_i}`$. For each reported one, applying $`Z`$ to a single representative qubit of that block cancels the sign. The resulting state is exactly

```math
\sum_{j=0}^{K-1}u_j e^{ijD\theta}|j\rangle_B.
```

The binary encoding and sine amplitudes use standard phase estimation methods discussed in [Related work](../references/RELATED_WORK.md).

## 3. Measuring the fine angle

On the encoded span use the phase POVM

```math
\begin{aligned}
|v_\phi\rangle&=\sum_{j=0}^{K-1}e^{ij\phi}|j\rangle_B,\\
G(d\phi)&=|v_\phi\rangle\langle v_\phi|\frac{d\phi}{2\pi}.
\end{aligned}
```

Integration gives the identity on this span by Fourier orthogonality. The state always lies there, so any completion on the orthogonal complement works. Denote the measured angle by $`\Phi`$ and its error by $`V=\delta(\Phi,D\theta)`$. The density at $`\phi`$ is

```math
\frac1{2\pi}
\left|\sum_j u_j e^{ij(D\theta-\phi)}\right|^2 .
```

Its first cosine moment about $`D\theta`$ is $`\sum_{j=0}^{K-2}u_j u_{j+1}`$. With zero endpoints $`u_{-1}=u_K=0`$, the sine vector obeys

```math
u_{j-1}+u_{j+1}
=2\cos\left(\frac{\pi}{K+1}\right)u_j.
```

Multiply by $`u_j`$ and sum to evaluate the moment. Hence

```math
\begin{aligned}
\mathbb E_\theta\,4\sin^2(V/2)
&=2-2\cos\left(\frac{\pi}{K+1}\right)\\
&\le\frac{\pi^2}{(K+1)^2},\\
\mathbb E_\theta V^2&\le\frac{\pi^4}{4(K+1)^2}.
\end{aligned}
```

## 4. Resolving the repeated periods

Among the $`D`$ solutions of $`D\phi=\Phi\bmod 2\pi`$, output the one closest to the pilot, with any fixed rule for ties. Let $`W=\delta(\widehat\theta,\theta)`$. If $`D=1`$, $`W=V`$ and the pilot can be omitted. For $`D\ge2`$, the candidates are equally spaced by $`2\pi/D`$. The point selected is always within $`\pi/D`$ of the pilot, so

```math
W\le U+\pi/D .
```

Set $`s=\pi/(2D)`$. The following cases include every run.

- If $`U\lt s`$ and $`V\lt\pi/2`$, a candidate lies at distance $`V/D`$ from the true angle. Its pilot distance is strictly below $`\pi/D`$, so it is the unique nearest candidate. Then $`W=V/D`$.
- If $`U\lt s`$ and $`V\ge\pi/2`$, the general bound gives $`W\le 3\pi/(2D)\le3V/D`$.
- If $`U\ge s`$, the same general bound gives $`W\le3U`$.

Thus

```math
\mathbb E_\theta W^2
\le \frac9{D^2}\mathbb E_\theta V^2
+9\mathbb E_\theta[U^2\mathbf1_{\{U\ge s\}}].
```

Keeping the squared pilot error on the last event is important. Charging a constant error for every wrong period would lose the factor $`D^{-2}`$ when the pilot is just outside the correct interval.

## 5. Choosing the spacing

Fix $`0\lt\kappa\le1`$ so that $`\gamma\pi^2/(4\kappa^2)\ge2`$. Choose

```math
\begin{aligned}
D_*&=\min\left\{\kappa\sqrt{\frac{n}{\log(2K)}},
                     \frac{n}{2K}\right\},\\
D&=\max\{1,\lfloor D_*\rfloor\}.
\end{aligned}
```

The budget $`DK\le n/2`$ holds since $`K\le n/2`$. If $`D\ge2`$, the first term in the minimum ensures

```math
\gamma n s^2=\frac{\gamma\pi^2 n}{4D^2}
\ge 2\log(2K).
```

Therefore the truncated pilot second moment is $`O_p(D^{-2}K^{-2})`$ by Step 1. Indeed $`1/(\gamma n)\le s^2`$ and the exponential is at most $`(2K)^{-2}`$. The fine error has the same order after division by $`D^2`$. For $`D=1`$ Step 3 already gives this bound.

Finally $`D\ge D_*/2`$, so

```math
\begin{aligned}
\mathbb E_\theta W^2
&\lesssim_p\frac{1}{D^2K^2}\\
&\lesssim_p\max\left\{\frac{\log(2K)}{nK^2},
\frac1{n^2}\right\}.
\end{aligned}
```

If $`M\le n/2`$ then $`K=M`$. Otherwise $`K\gt n/4`$ and $`\log(2K)\le\log n`$, so the last maximum is $`O(n^{-2})`$. This proves the upper bound with the stated number of messages in all regimes. The [finite checks](../verification/README.md) test the phase cost and the rule for choosing the nearest candidate.
