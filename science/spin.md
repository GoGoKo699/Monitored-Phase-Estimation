# From Dicke weights to a Gaussian phase

[Overview](README.md) · [Joint measurement](coherent.md)

The purpose of this reduction is to keep the *amplitudes* of neighboring Dicke weights coherent. Both parties can read a common spin label locally. In each likely spin sector, one real Gaussian coordinate on the helper's side carries the remaining weight dependence as a linear phase, up to a quadratic amplitude factor and a controlled error.

## Statement

Take $`N=L^2`$ probes with $`L`$ even. Write $`D_{N,k}`$ for the normalized uniform superposition of strings with $`k`$ ones. Put $`t=k-N/2`$ and $`s=t/L`$. Use amplitudes

```math
a_t=L^{-1/2}a(t/L),
```

where $`a`$ is a fixed bandlimited Schwartz function with unit $`L^2`$ norm. The physical input restricts to $`|t|\le N/2`$ and normalizes. This changes the full sequence in norm by $`O(L^{-K})`$ for every fixed $`K`$. Indeed, Poisson summation gives unit squared norm on the full lattice for large $`L`$ because $`|a|^2`$ is bandlimited, and its tails decay faster than every power.

Choose environment coordinates with

```math
\begin{aligned}
|e_0\rangle&=c|0\rangle+d|1\rangle,\\
|e_1\rangle&=c|0\rangle-d|1\rangle,\\
c^2+d^2&=1,\qquad c^2-d^2=\eta,\\
\lambda&=d/c,\qquad 0\lt d\lt c.
\end{aligned}
```

The overlap $`0\lt\eta\lt1`$ stays fixed. Define the spin labels by

```math
\begin{aligned}
j&=0,1,\ldots,N/2,\qquad m=2j,\\
h&=N/2-j,\\
d_j&=\binom Nh-\binom N{h-1},
\end{aligned}
```

with the second binomial zero at $`h=0`$. Take $`\epsilon=1/100`$. Call a spin typical if $`|m-\eta N|\le L N^{2\epsilon}`$. On these spins define

```math
\begin{aligned}
B_j^2&=d_j c^{N+m}d^{N-m}
 \frac{\sqrt{N/m}}{\sqrt{1-\lambda^4}},\\
\gamma_j&=1-\eta N/m,\\
\sigma_j^2&=\frac{(1-\eta^2)N}{\eta m}.
\end{aligned}
```

Use $`B_j\ge0`$ and put $`B_j=\gamma_j=0`$ elsewhere. Let $`\rho_j`$ be the centered Gaussian density of variance $`\sigma_j^2`$ on typical spins. These variances are uniformly bounded above and away from zero for sufficiently large $`N`$.

**Reduction.** There are local isometries independent of the unknown phase and of the input amplitudes. For each physical weight, the joint output, with its signal phase removed, takes the form

```math
\sum_{j}\sum_{b=1}^{d_j}
 \frac{|j,t,b\rangle_R |j,b\rangle_E}{\sqrt{d_j}}
 \otimes F_{jt}.
```

Here $`R`$ is the receiver, $`E`$ the helper, and the vector $`F_{jt}`$ belongs to the helper. It vanishes for $`|t|\gt j`$. The squared norm $`q_j(t)=\|F_{jt}\|^2`$ is the total probability of spin $`j`$. Both parties read $`j,b`$ locally and obtain identical outcomes, preserving superpositions over $`t`$ within each branch. Neither label is sent.

On typical spins set

```math
\begin{aligned}
U_j(s)&=\sqrt{\rho_j(X)}\,e^{isX}\otimes\zeta,\\
\widetilde F_{jt}&=B_j(1+\gamma_j s^2)U_j(s),
\end{aligned}
```

where $`X`$ has Lebesgue measure and $`\zeta`$ is a fixed unit vector. Set $`\widetilde F_{jt}=0`$ on other spins. Extending exact vectors by zero outside physical weights, we have

```math
\sum_{t\in\mathbb Z}|a_t|^2
 \sum_j\|F_{jt}-\widetilde F_{jt}\|^2
 =O(N^{-2}).
```

Thus the joint vector error is $`O(1/N)`$, uniformly in the unknown angle. Orthogonality of the receiver's weight labels makes this estimate valid with arbitrary signal phases. Extra weight labels needed for the comparison can be included as unused receiver dimensions. Also,

```math
\begin{aligned}
\sum_j B_j^2&=O(1),\\
\sum_j B_j^2\gamma_j^2&=O(N^{-1}).
\end{aligned}
```

## Exact spin decomposition

Write $`A`$ for the matrix with columns $`|e_0\rangle,|e_1\rangle`$. Conditional on the original Dicke weight, the joint vector before the local isometries is

```math
\binom Nk^{-1/2}
 \sum_{|x|=k}|x\rangle_R\otimes A^{\otimes N}|x\rangle_E.
```

The phase gate multiplies this vector by $`e^{ik\theta}`$. In the two-dimensional Schur decomposition, the action on spin $`j`$ is

```math
 (\det A)^h\mathrm{Sym}^{m}(A)
 \otimes I_{d_j}.
```

One way to see the decomposition is to add one qubit at a time. A symmetric power of degree $`r`$ tensored with a qubit splits into the symmetric power of degree $`r+1`$ and the power of degree $`r-1`$ times a determinant. The second summand is obtained by inserting an alternating pair and symmetrizing the first $`r`$ slots. Its total symmetrization vanishes, and the insertion is injective because multiplication by the alternating two-variable determinant is injective in the polynomial representation. Dimensions add to $`2(r+1)`$. At $`r=0`$ only the first summand occurs. These maps can be normalized isometrically since their squared norms as operators commute with the unitary action on each irreducible symmetric power. The maps have real coefficients. Diagonal matrices then show that each copy contributes exactly one vector to each weight with $`|t|\le j`$, namely $`D_{m,j+t}`$ after the determinant factor. Subtracting the dimensions of successive weight spaces gives $`d_j`$ above.

Use this real orthonormal basis on both sides. The sum of matched basis pairs in the weight space is invariant under the common real orthogonal change of basis. This proves the claimed label matching. Remove the known sign $`(-1)^h`$ of the determinant factor. Before any further helper isometry the vector $`F_{jt}`$ is therefore

```math
 \sqrt{\frac{d_j}{\binom Nk}}\,(2cd)^h
 A^{\otimes m}|D_{m,j+t}\rangle.
```

## An exact polynomial isometry

On typical spins map the symmetric basis $`D_{m,\ell}`$ to functions on the complex plane with measure $`d^2w/\pi`$ by

```math
 \sqrt{1+1/m}\sqrt{\binom m\ell}
 \frac{(w/\sqrt m)^\ell}
 {(1+|w|^2/m)^{m/2+1}}.
```

Angular orthogonality and the radial beta integral

```math
 \int_0^\infty\frac{u^\ell}{(1+u)^{m+2}}\,du
 =\frac{1}{(m+1)\binom m\ell}
```

give an isometry. Substitution of the two columns of $`A`$ now gives $`F_{jt}=C_{jt}P_{jt}`$ in these coordinates, with

```math
\begin{aligned}
 C_{jt}&=\sqrt{d_j}(2cd)^h c^m
 \sqrt{\frac{\binom m{j+t}}{\binom N{N/2+t}}},\\
 z&=\lambda w/\sqrt m,\\
 P_{jt}(w)&=\sqrt{1+1/m}
 \frac{(1+z)^{j-t}(1-z)^{j+t}}
 {(1+|w|^2/m)^{m/2+1}}.
\end{aligned}
```

The sign of the term linear in $`t`$ follows from counting ones in the input.

## Gaussian approximation in vector norm

In this section assume a typical spin and $`|s|\le N^\epsilon`$. Define

```math
\begin{aligned}
 \beta&=2\lambda L/\sqrt m,\\
 G_{jt}(w)&=\exp\left(
 -\beta s w-\tfrac12\lambda^2 w^2
 -\tfrac12|w|^2\right).
\end{aligned}
```

The required relative error estimate is

```math
 \|P_{jt}-G_{jt}\|
 \le \frac{C(1+|s|)^4}{N}\|G_{jt}\|.
```

For $`|w|\le N^{2\epsilon}`$, expand the logarithm near zero using

```math
 j\log(1-z^2)+t\log\frac{1-z}{1+z}.
```

Together with the radial denominator this gives

```math
 \left|\log\frac{P_{jt}}{G_{jt}}\right|
 \le \frac{C}{N}
 (1+|w|^4+|s||w|^3).
```

Here the logarithm means the sum of the local logarithms. The right side is uniformly small, so the same bound up to a constant applies to $`|P_{jt}/G_{jt}-1|`$. The probability measure proportional to $`|G_{jt}|^2`$ is Gaussian with fixed covariance and mean of size $`O(|s|)`$. Its moments yield the stated relative bound on the disk.

For the complement put $`v=|w|^2/m`$ and $`u=2\mathrm{Re}\,z/(1+|z|^2)`$. Then

```math
\begin{aligned}
 |P_{jt}|^2
 &=\frac{1+1/m}{(1+v)^2}
 \left(\frac{1+\lambda^2v}{1+v}\right)^m H,\\
 H&=(1+u)^{j-t}(1-u)^{j+t}.
\end{aligned}
```

Maximizing at $`u=-2t/m`$ gives $`H\le\exp(Ct^2/m)`$ by Taylor expansion there. The ratio to the power $`m`$ is at most $`\exp[-c_0\min(|w|^2,m)]`$ for a constant $`c_0\gt0`$. The remaining radial factor integrates to $`O(m)`$. Thus the squared tail norm is at most

```math
 C m\exp(C N^{2\epsilon}-c_0 N^{4\epsilon}).
```

The Gaussian itself has an equally negligible relative tail since its center is $`O(N^\epsilon)`$. Its norm is bounded below, completing the proof of the relative estimate.

## Extracting the phase coordinate

Put $`w=x+iy`$, $`A_+=1+\lambda^2`$ and $`A_-=1-\lambda^2`$. Completing the square gives

```math
 \|G_{jt}\|^2=
 \frac{\exp(\beta^2 s^2/A_+)}{\sqrt{1-\lambda^4}}.
```

The complex square in the exponent contributes a phase $`e^{-i\lambda^2xy}`$. Before Fourier transformation the helper multiplies the exact vector and its approximation by $`e^{i\lambda^2xy}`$. This known unitary preserves every error estimate and removes the correlation between the first Fourier variable and the second coordinate in the centered packet. The resulting Gaussian has the form

```math
 e^{-A_+x^2/2-\beta sx}
 e^{-A_-y^2/2-i\beta sy}.
```

After normalization it is the corresponding centered packet shifted in $`x`$ by $`-\beta s/A_+`$ and multiplied by $`e^{-i\beta s y}`$. Apply the unitary Fourier transform in $`x`$ with kernel $`e^{-ipx}/\sqrt{2\pi}`$. Here $`p`$ denotes Fourier frequency and is unrelated to the phase-flip probability. The complete dependence on $`s`$ is now the factor $`e^{isX}`$ with

```math
 X=\beta(p/A_+-y).
```

In the squared modulus of the centered transform, $`p,y`$ are independent normals of variances $`A_+/2`$ and $`1/(2A_-)`$. Hence

```math
 \mathrm{Var}(X)
 =\frac{\beta^2}{1-\lambda^4}
 =\frac{(1-\eta^2)N}{\eta m}.
```

Take the orthogonal coordinate to $`X`$ in the standardized pair of normals, scaling it to unit variance. Incorporate the square root of the measure change into the transformed wave function. The centered transform is positive, so its amplitude is exactly $`\sqrt{\rho_j(X)}\otimes\zeta`$ with $`\zeta`$ the square root of the standard normal density in the second coordinate. This gives $`U_j(s)`$ using only $`j`$ and known parameters.

These operations define a single helper isometry $`V_j`$ from the finite spin space. For a Borel window $`I`$, the actual measurement effect is

```math
 V_j^* (\mathbf 1_I(X)\otimes I_{\mathrm{aux}}) V_j.
```

It is positive and a partition of the real line gives effects summing to identity. A joint measurement with a coarse register can use the same pullback with identity on that register. Integrating over the unreported $`X`$ and the auxiliary coordinate gives the receiver's subnormalized state. The protocol needs only the reported outcome. The continuous space is a convenient representation of a POVM on finite input dimensions.

## The spin amplitude and its first correction

Continue on typical spins with $`|s|\le N^\epsilon`$. For $`r=m,N`$, Stirling's formula gives

```math
\begin{aligned}
 \binom r{r/2+t}
 &=2^r\sqrt{\frac{2}{\pi r}}
 \exp(-2t^2/r+E_r),\\
 |E_r|&\le C(1+|s|^4)/N.
\end{aligned}
```

Indeed the leading entropy remainder is $`O(t^4/r^3)`$, the logarithmic prefactor changes by $`O(t^2/r^2)`$, and the factorial remainder is $`O(1/r)`$. In $`C_{jt}\|G_{jt}\|`$, the factors of two cancel since $`2h=N-m`$. The exponent outside the Stirling errors is

```math
\begin{aligned}
 t^2\left(\frac1N-\frac1m\right)
 +\frac{\beta^2s^2}{2A_+}
 &=t^2\left(\frac1N-\frac{\eta}m\right)\\
 &=\gamma_j s^2.
\end{aligned}
```

Consequently,

```math
\begin{aligned}
 C_{jt}\|G_{jt}\|&=B_j\exp(\gamma_j s^2+E),\\
 E&=(E_m-E_N)/2.
\end{aligned}
```

Put $`z_j=(m-\eta N)/L`$. Since $`|\gamma_j|\le C|z_j|/L`$, this exponent tends to zero uniformly in the stated range. Expanding the exponential to first order and using the relative vector estimate yields

```math
 \|F_{jt}-\widetilde F_{jt}\|
 \le \frac{C B_j}{N}
 (1+|z_j|^2)(1+|s|)^4.
```

In particular the quadratic term in $`s`$ is retained. Dropping it at this stage would generally leave an error of order $`N^{-1/2}`$ in the amplitude.

## Summation and tails

Let $`H\sim\mathrm{Bin}(N,d^2)`$. For typical spins, the definition of $`B_j`$ and $`d_j\le\binom Nh`$ imply

```math
\begin{aligned}
 B_j^2&\le C\Pr(H=h),\\
 z_j&=-2(h-Nd^2)/L.
\end{aligned}
```

The centered binomial has bounded standardized moments of every fixed order, for example by Hoeffding's bound. This proves both stated bounds on sums involving $`B_j`$ and $`\gamma_j`$. It also shows that summing the squared vector estimate over the typical region costs $`O(N^{-2})`$, since $`\sum_t|a_t|^2(1+|s|)^8`$ is uniformly bounded.

To control the exact probability of other spins, draw $`T+N/2\sim\mathrm{Bin}(N,1/2)`$ and average $`q_j(T)`$. After the receiver is traced out, this averaging gives the product environment state with single-site matrix $`AA^*/2=\mathrm{diag}(c^2,d^2)`$. Its spin probabilities satisfy

```math
\begin{aligned}
 \mathbb E q_j(T)
 &=d_j c^{N+m}d^{N-m}
 \sum_{\ell=0}^m \lambda^{2\ell}\\
 &\le \frac{\Pr(H=h)}{1-\lambda^2}.
\end{aligned}
```

For $`|s|\le N^\epsilon`$, Stirling's estimate gives $`\Pr(T=t)^{-1}\le C L\exp(CN^{2\epsilon})`$. Positivity and the binomial tail bound then imply

```math
 \sum_{j\text{ atypical}}q_j(t)
 \le C L\exp(C N^{2\epsilon}-c_1 N^{4\epsilon})
```

for some $`c_1\gt0`$. Finally, for $`|s|\gt N^\epsilon`$ the exact squared norms sum to at most one and the approximating squared norms sum to $`O(1+s^4)`$. The Schwartz decay of $`a`$ makes this contribution smaller than any inverse power of $`N`$. These three regions give the claimed aggregate estimate.

[Return to the joint measurement](coherent.md)
