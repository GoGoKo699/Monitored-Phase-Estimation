# Model and limits on all measurements

[Overview](README.md) · [Parity bound](parity.md) · [Parity construction](blocks.md) · [Joint measurement](coherent.md) · [Related work](../references/RELATED_WORK.md)

A receiver wants an angle on the full circle. A helper can look at the systems that caused dephasing and send one classical message. How many different messages does the receiver need to get a given precision?

## One parallel experiment

The unknown parameter is $`\theta\in\mathbb R/(2\pi\mathbb Z)`$. The receiver prepares an arbitrary state of $`n\ge1`$ probe qubits and a protected reference of arbitrary dimension. Each probe undergoes $`U_\theta=\mathrm{diag}(1,e^{i\theta})`$ once, in parallel. Its interaction with a fresh environment qubit is specified on a basis bit $`x\in\{0,1\}`$ by

```math
\begin{aligned}
|x\rangle&\longmapsto
 e^{ix\theta}|x\rangle|\epsilon_x\rangle,\\
|\epsilon_x\rangle&=c|0\rangle+(-1)^x d|1\rangle.
\end{aligned}
```

The noise level $`0\lt p\lt1/2`$ is known and fixed. Write

```math
\begin{gathered}
c=\sqrt{1-p},\qquad d=\sqrt p,\\
\eta=c^2-d^2=1-2p .
\end{gathered}
```

The environments start independent of each other and the input. Tracing out one environment multiplies the corresponding off-diagonal entries by $`\langle\epsilon_0|\epsilon_1\rangle=\eta`$. Measuring it in the computational basis instead gives a Bernoulli flip bit $`e`$ of parameter $`p`$ and the conditional operation $`Z^e U_\theta`$, where $`Z=\mathrm{diag}(1,-1)`$. On all probes this gives independent bits even for an entangled input.

The helper holds the environments only. We compare two choices of measurement.

- **Fixed parities.** The helper reads the computational basis record $`e\in\mathbb F_2^n`$ and reports $`Ae`$ over $`\mathbb F_2`$ for a binary matrix fixed before the experiment. There are at most $`b`$ rows, for a nonnegative integer $`b`$. This gives at most $`M=2^b`$ messages.
- **Joint measurement.** The helper can apply any positive operator-valued measure (POVM) to the environments together. It has at most $`M`$ outcomes for any positive integer $`M`$. Its effects are positive operators summing to the identity. The reported outcome is the only message.

The receiver can perform any final joint measurement on probes and reference, chosen using the report, and return an angle $`\widehat\theta`$. There is no prior entanglement between helper and receiver, no feedback and no quantum transmission. The devices are chosen independently of the unknown angle. A shared random seed independent of the experiment can be included by conditioning on it in the lower bounds. The budget counts probes and possible helper messages. It places no limit on the number of receiver outcomes or the computational cost of a collective operation.

## Loss and results

Let $`\delta(\phi,\theta)\in[0,\pi]`$ denote shortest angular distance. The loss is the squared chordal distance

```math
\begin{aligned}
\ell(\phi,\theta)&=4\sin^2((\phi-\theta)/2),\\
\frac{4}{\pi^2}\delta(\phi,\theta)^2
&\le\ell(\phi,\theta)\le\delta(\phi,\theta)^2 .
\end{aligned}
```

For either class the minimax risk is

```math
\inf_{\text{allowed protocols}}\ \sup_{\theta}
\mathbb E_\theta\,\ell(\widehat\theta,\theta).
```

All outcomes count, including any failures or fallback estimates. Denote these optima by $`R_{\mathrm{par}}(n,b)`$ and $`R_{\mathrm{joint}}(n,M)`$. Write $`\asymp_p`$ for upper and lower bounds by positive constant multiples depending only on $`p`$. Logarithms without subscripts are natural.

**Theorem 1.** For every integer $`b\ge0`$ and $`M=2^b`$,

```math
R_{\mathrm{par}}(n,b)\asymp_p
\max\left\{\frac1{n^2},\frac{\log(2M)}{nM^2}\right\}.
```

The lower bound uses [a noisy list of possible charges](parity.md). The upper bound uses [binary blocks and a pilot estimate](blocks.md).

**Theorem 2.** For every positive integer $`M`$,

```math
R_{\mathrm{joint}}(n,M)\asymp_p
\max\left\{\frac1{n^2},\frac1{nM^2}\right\}.
```

The two lower bounds appear below. The [joint measurement](coherent.md), [spin approximation](spin.md) and [receiver analysis](translation.md) give the matching protocol. Both theorems also hold for mean squared shortest angular distance by the loss inequalities.

At $`M\asymp\sqrt n`$ the joint measurement reaches order $`n^{-2}`$ while fixed parities incur an extra factor of order $`\log n`$. A helper who simply processes the computational record by an arbitrary nonlinear function can implement every fixed parity scheme, and its measurement is a special case of a joint POVM. These theorems leave the optimum of that class open.

## Why one parity can suffice locally

Take the Greenberger–Horne–Zeilinger (GHZ) state $`(|0^n\rangle+|1^n\rangle)/\sqrt2`$. The only effect of the flip pattern on the relative sign is its total parity. With that one bit the receiver corrects the sign, leaving

```math
\frac{|0^n\rangle+e^{in\theta}|1^n\rangle}{\sqrt2}.
```

A measurement in the two superposition states with relative phases $`\alpha`$ and $`\alpha+\pi`$ gives probabilities $`(1\pm\cos(n\theta-\alpha))/2`$. At a working point with $`\cos(n\theta-\alpha)=0`$ the classical Fisher information is $`n^2`$.

For $`n\ge2`$, angles separated by $`2\pi/n`$ produce identical data. Under a uniform prior, averaging $`e^{-i\theta}`$ over each such orbit gives zero. Thus **every** estimator for this probe has uniform-prior chordal risk exactly $`2`$, even with the entire environment available. The local sensitivity gives no information about which orbit point generated the observation. See [Related work](../references/RELATED_WORK.md) for the local monitoring setting.

## Universal lower bounds

Let $`S(r)`$ be the probability of $`\delta(\widehat\theta,\theta)\le r`$ under a uniform prior on the circle, with $`0\le r\le\pi`$. The worst-case risk is at least the prior average, hence at least

```math
\frac{4r^2}{\pi^2}\big(1-S(r)\big).
```

We bound $`S(r)`$ in two ways.

### Only $`n+1`$ charges are available

For this bound give a single observer all systems, including a purification of the input. The pure output can be written

```math
|\Psi_\theta\rangle=\sum_{k=0}^n e^{ik\theta}|u_k\rangle .
```

Indeed each computational string contributes its Hamming weight $`k`$ to the exponent, and all other operations are independent of the phase. The projection $`\Pi`$ onto the span of these fixed vectors has rank at most $`n+1`$. For every $`\theta`$,

```math
|\Psi_\theta\rangle\langle\Psi_\theta|\le\Pi .
```

Given any estimate POVM $`G(d\phi)`$, replace the state by this upper bound inside the success integral. For each $`\phi`$ the allowed arc of true angles has prior mass $`r/\pi`$. Swapping the integrals gives

```math
S(r)\le\frac r\pi\int\mathrm{Tr}[\Pi G(d\phi)]
\le\frac{(n+1)r}{\pi}.
```

Taking $`r=\pi/(2(n+1))`$ gives risk at least $`1/(2(n+1)^2)`$.

### Each message contributes at most the unmonitored success

Let $`\rho_\theta`$ be the receiver's state when the helper is ignored. For a joint measurement let $`\tau_{\theta,m}`$ be the subnormalized receiver state for message $`m`$. Completeness of the helper POVM implies

```math
\sum_{m=1}^M \tau_{\theta,m}=\rho_\theta,
\qquad 0\le\tau_{\theta,m}\le\rho_\theta.
```

For the receiver's POVM selected by $`m`$, replacing $`\tau_{\theta,m}`$ by $`\rho_\theta`$ can only increase that branch's contribution to success. The result is the success of a legitimate unmonitored receiver. Summing gives $`S(r)\le M S_0(r)`$, where $`S_0`$ is the supremum of unmonitored success for the same input. The bound concerns subnormalized states and needs no lower bound on any message probability.

To bound $`S_0`$, simulate the unmonitored channel using independent real Gaussian phase errors

```math
G_i\sim\mathcal N(0,\sigma^2),\qquad
\sigma^2=-2\log\eta .
```

Applying $`U_{\theta+G_i}`$ and averaging gives the correct channel since $`\mathbb E e^{iG_i}=\eta`$. Equality of the single-qubit maps gives equality on entangled inputs with a reference. Any unmonitored observation can therefore be simulated from the random angles.

In fact the single statistic $`T=(\theta+\bar G)\bmod 2\pi`$ suffices, with $`\bar G=n^{-1}\sum_i G_i`$. The centered residual vector $`(G_i-\bar G)_i`$ is jointly Gaussian and independent of $`\bar G`$ by zero covariance. Given $`T`$ we can draw fresh residuals from this fixed law, add them to $`T`$ and apply the resulting rotations. Periodicity removes the missing integer multiple of $`2\pi`$.

The error in $`T`$ has a wrapped Gaussian density $`w_n`$ with respect to angular length. Its Fourier coefficients are the characteristic function of $`\bar G`$ at integer frequencies. Thus

```math
\begin{aligned}
2\pi\|w_n\|_\infty
&\le 1+2\sum_{j\ge1}e^{-\sigma^2j^2/(2n)}\\
&\le 1+\sqrt{2\pi n}/\sigma .
\end{aligned}
```

The last step bounds the decreasing sum by a Gaussian integral from zero. Under the uniform prior the posterior density given $`T=t`$ is $`w_n(t-\theta)`$. Whatever estimate is generated from $`t`$, its radius-$`r`$ arc has posterior mass at most $`2r\|w_n\|_\infty`$. It follows that

```math
S(r)\le M S_0(r)\le C_p M r\sqrt n .
```

Choose $`C_p\ge1`$ and $`r=1/(2 C_p M\sqrt n)`$. Failure then has probability at least one half, giving risk at least $`1/(2\pi^2 C_p^2 n M^2)`$. Combining with the charge bound proves the lower half of Theorem 2 for all message alphabets.
