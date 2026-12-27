# Reading the phase without the hidden coordinates

[Science guide](README.md) · [Joint detector](coherent.md) · [Spin coordinates](spin.md)

We prove the regular-outcome bound for the approximate state of the [joint protocol](coherent.md). A single translation works for every frequency within a reported window. That uniformity is why the receiver can use a finite message.

## The amplitudes at a fixed charge

Work at a typical spin $`j`$. For the calculation only, resolve the helper's outcomes into exact coordinates $`X,\alpha`$. In the receiver state we **integrate density matrices** over those hidden coordinates. This gives precisely the conditional state for the reported window and bin. No control below depends on the finer outcomes.

After the two reported phases have been removed, set

```math
\begin{aligned}
 s&=k/L,\qquad z=X-l,\\
 f(u)&=a(u)(1+\gamma_j u^2)e^{iuz},\\
 v_s(r)&=f(s-r),\\
 D_r&=b(r/R)e^{i\delta r}.
\end{aligned}
```

The translated variable is now the total charge in units of $`L`$. Indeed $`t/L=s-r`$. Write $`D`$ for diagonal multiplication by $`D_r`$ on square-summable sequences indexed by all integers. Before translation, the vector in the $`k`$ sector is

```math
 e^{ik\theta}\frac{C_R B_j\sqrt{\rho_j(X)}}{\sqrt{RL}}
 Dv_s ,
```

where $`C_R`$ is the bounded coarse normalization factor. We suppress the independent unit vector from the spin representation and the multiplicity copies. The integration measure is $`dX\,d\alpha/(2\pi)`$. The model comparison extends the ideal $`t`$ to all integers, while $`D`$ vanishes outside the physical coarse range.

## A common shift

Take the sequence Fourier convention $`\widehat v(\omega)=\sum_r v(r)e^{-ir\omega}`$. Multiplication by a quadratic preserves the Fourier support of $`a`$ by differentiation. Since $`|z|\le1/2`$, the continuous function $`f`$ has frequencies within $`[-\pi/8-1/2,\pi/8+1/2]`$. This interval lies strictly inside $`(-\pi,\pi)`$.

By Fourier inversion, $`f(s-r)`$ is a superposition of $`e^{-ir\xi}e^{is\xi}`$ on that band. There are no folded frequencies in the sequence transform. In particular,

```math
 \widehat v_s(\omega)=e^{-is\omega}\widehat v_0(\omega)
 \qquad(-\pi\lt\omega\lt\pi).
```

Choose a smooth real periodic function $`g`$ equal to $`\omega`$ on the entire band, for instance by multiplying the ramp by a smooth cutoff supported inside the period and extending periodically. Let $`K`$ be the self-adjoint Fourier multiplier by $`g`$ and put $`W_s=e^{isK}`$. Then

```math
 W_sv_s=v_0,\qquad v'_s=-iKv_s .
```

The smooth extension matters. The convolution kernel $`K_h`$ has $`\sum_h |hK_h|\lt\infty`$ by repeated integration by parts. A discontinuous periodic ramp need not satisfy that estimate.

The receiver uses the isometry

```math
 |r,t\rangle\longmapsto |k\rangle W_{k/L}|r\rangle .
```

Distinct charges are orthogonal. At fixed charge any two distinct inputs have different $`r`$, and the common unitary preserves orthogonality. For the physical input only finitely many pairs occur. One can take the finite span of their translated ancillary vectors, or realize their Gram matrix in finite dimension. The final angle POVM also pulls back to this finite space. The extension to all integer pairs merely specifies one consistent measurement for the error estimate.

## A bound that also works for short registers

Let $`A(s)=W_s Dv_s`$. Differentiating cancels the variation internal to the packet.

```math
 A'(s)=iW_s[K,D]v_s .
```

The commutator is small because $`D`$ changes slowly with $`r`$. In fact,

```math
\begin{aligned}
 \|D_{\cdot-h}-D_\cdot\|_2
 &\le C |h|\sqrt R\, (R^{-1}+|\delta|).
\end{aligned}
```

Here the norm is on the diagonal sequence. For one step, the envelope changes by at most $`\|b'\|_\infty/R`$ on $`O(R)`$ sites and the exponential by at most $`|\delta|`$. Telescope unit steps for general $`h`$.

For each $`h`$ the corresponding commutator summand at index $`r`$ is

```math
 K_h(D_{r-h}-D_r)f(s-r+h).
```

Integrate its square over real $`s`$ and sum in $`r`$. A change of variable gives exactly $`|K_h|^2\|D_{\cdot-h}-D_\cdot\|_2^2\|f\|_2^2`$. Now apply the triangle inequality in the joint norm and sum the absolute first moment of the kernel. The Schwartz envelope and bounded $`\gamma_j`$ make $`\|f\|_2`$ uniformly bounded. Thus

```math
 \int_{\mathbb R}\|A'(s)\|^2 ds
 \le C R(R^{-1}+|\delta|)^2 .
```

Using a joint norm here avoids paying for the full length of the fine register when $`R`$ grows much more slowly than $`L`$.

## From the derivative to the loss

For any vector amplitudes $`u_k`$, the covariant readout takes the squared norm of $`\sum_k e^{ik(\theta-\phi)}u_k`$ with measure $`d\phi/(2\pi)`$. Its integrated chordal loss is exactly

```math
 \sum_k\|u_{k+1}-u_k\|^2.
```

Multiply the series by $`1-e^{i(\theta-\phi)}`$ and use Parseval. The identity includes the squared norm of an unnormalized branch and applies by continuity to square-summable amplitudes. On each interval of length $`1/L`$, Cauchy–Schwarz gives

```math
 \sum_k\|A((k+1)/L)-A(k/L)\|^2
 \le \frac1L\int_{\mathbb R}\|A'(s)\|^2ds .
```

Multiplying by the squared prefactor of the sector vector, the cost density is at most

```math
 \frac{C B_j^2\rho_j(X)}{L^2}
 (R^{-1}+|\delta|)^2 .
```

For any regular window, $`|\delta|\le2\pi(1+|l|)^2/R`$. Integrating over all its bins uses total angle measure one. Integrating over windows costs at most a constant times the fourth absolute moment plus one of a uniformly bounded-variance centered Gaussian. Finally $`\sum_j B_j^2`$ is bounded. This proves $`O_p(1/(R^2L^2))`$ uniformly in $`\theta`$. The [overflow and approximation bounds](coherent.md) finish the argument.
