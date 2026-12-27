# The cost of fixed parity reports

[Overview](README.md) · [Model](model.md) · [Parity construction](blocks.md)

Let $`R_{\mathrm{par}}(n,b)`$ denote the optimum worst-case chordal risk with at most $`b`$ fixed binary parities of the phase-flip pattern. For fixed $`0\lt p\lt 1/2`$, put $`M=2^b`$. Then

```math
R_{\mathrm{par}}(n,b)\asymp_p
\max\left\{\frac1{n^2},\frac{\log(2M)}{nM^2}\right\}.
```

Here $`\log`$ is natural and the constants may depend on $`p`$. This page proves the lower bound for every parity matrix, probe, ancilla and readout. The [parity construction](blocks.md) supplies the upper bound after optimizing the matrix.

At $`M\asymp\sqrt n`$ the risk is of order $`(\log n)/n^2`$. The risk reaches order $`n^{-2}`$ if and only if $`M=\Omega(\sqrt{n\log n})`$, or equivalently, as $`n\to\infty`$,

```math
b\ge \tfrac12\log_2 n
+\tfrac12\log_2\log n-O(1).
```

The lower bound has two steps. A measurement on the environment gives a noisy list of candidate charges, where the charge is the number of ones in a computational basis string. A Fourier estimate then bounds how slowly the conditional charge probabilities can vary across adjacent integers.

## 1. What the environment can learn

Use $`n`$ parallel copies of $`\mathrm{diag}(1,e^{i\theta})`$ with independent $`Z`$ flips of probability $`p`$. Write $`e`$ for the binary flip pattern, $`P_e`$ for its probability and $`F(e)`$ for the classical report. Set

```math
c=\sqrt{1-p},\quad d=\sqrt p,\quad \eta=1-2p.
```

We may purify the input and give the purifying system to the reader. Write the input as $`\sum_x |x\rangle|a_x\rangle`$ with $`\sum_x\|a_x\|^2=1`$. Let $`X`$ have probabilities $`\|a_x\|^2`$ and put $`K=|X|`$, with $`|x|`$ denoting Hamming weight.

A purification of the output is

```math
\begin{aligned}
|\Psi_\theta\rangle
&=\sum_x e^{i\theta |x|}|x\rangle|a_x\rangle
|\xi_x\rangle,\\
|\xi_x\rangle
&=\sum_e \sqrt{P_e}(-1)^{e\cdot x}
|F(e)\rangle_B |e\rangle_E .
\end{aligned}
```

The reader gets the probes, ancillas and report $`B`$. Tracing out $`E`$ leaves exactly the required classical mixture. All binary dot products are taken modulo two.

Measure $`E`$ in the Hadamard basis. For outcome $`y`$ and basis input $`x`$, the conditional probability is

```math
\begin{aligned}
&W(y\mid x)\\
&=2^{-n}\sum_{e,e'}\sqrt{P_eP_{e'}}
\,\mathbf 1_{\{F(e)=F(e')\}}\\
&\qquad{}\times(-1)^{(e\oplus e')\cdot(x\oplus y)} .
\end{aligned}
```

For the actual probe, orthogonality of the $`|x\rangle`$ gives this same joint law of charge and outcome by first drawing $`X`$ and then applying $`W`$. In particular the outcome probability is independent of $`\theta`$.

For $`F(e)=Ae`$ over $`\mathbb F_2`$, let $`C`$ be the row space of $`A`$ and $`L=|C|\le M`$. Character orthogonality gives

```math
\mathbf 1_{\{Ae=Ae'\}}
=\frac1L\sum_{v\in C}(-1)^{v\cdot(e\oplus e')}.
```

Substituting and factoring the product over bits yields

```math
\begin{aligned}
W(y\mid x)&=\frac1L\sum_{v\in C}
\prod_{j=1}^n Q(x_j+y_j+v_j),\\
Q(m)&=\tfrac12(c+(-1)^m d)^2.
\end{aligned}
```

Consequently we can generate the joint law as

```math
T=X\oplus V,\qquad Y=T\oplus Z,
```

where $`V`$ is uniform on $`C`$, $`Z`$ has independent Bernoulli bits of parameter $`q`$, and $`X,V,Z`$ are independent. The parameters satisfy

```math
\begin{aligned}
q&=\tfrac12(1-2cd),\\
a&=1-2q=2cd=\sqrt{1-\eta^2}.
\end{aligned}
```

In particular $`0\lt q\lt 1/2`$. Before the final noise, one of the $`L`$ candidate weights $`|T\oplus v|`$ always equals $`K`$.

## 2. From charge probabilities to phase risk

Let $`h_y(k)=\Pr(K=k\mid Y=y)`$ for outcomes of positive probability. Extend it by zero to all integers. Define

```math
\begin{aligned}
D_y&=\sum_{k\in\mathbb Z}
(\sqrt{h_y(k+1)}-\sqrt{h_y(k)})^2,\\
D&=\mathbb E_Y D_Y .
\end{aligned}
```

The worst-case risk is at least $`D`$. To see this, average over a uniform phase on the full circle. Measuring $`E`$ and ignoring the result leaves the reader's state unchanged. Even if we reveal $`y`$, the normalized conditional state has the form

```math
\begin{aligned}
|\psi_{\theta,y}\rangle
&=\sum_{k=0}^n e^{ik\theta}|u_{k,y}\rangle,\\
\|u_{k,y}\|^2&=h_y(k).
\end{aligned}
```

The vectors lie in orthogonal charge spaces. For any estimate POVM $`G_y(d\phi)`$, its first moment $`B_y=\int e^{i\phi} G_y(d\phi)`$ is a contraction. Indeed, Cauchy–Schwarz for the positive operator measure bounds $`|\langle u|B_y|v\rangle|`$ by $`\|u\|\|v\|`$.

Averaging $`e^{i(\phi-\theta)}`$ over phase and readout keeps only matrix elements $`\langle u_{k,y}|B_y|u_{k+1,y}\rangle`$. The real part of the average is at most $`\sum_k\sqrt{h_y(k)h_y(k+1)}`$. Thus the conditional average of $`4\sin^2((\phi-\theta)/2)`$ is at least

```math
2-2\sum_k\sqrt{h_y(k)h_y(k+1)}=D_y.
```

Averaging in $`y`$ proves the claim. This step uses the charge leakage idea in [Quantum Erasure Budget Metrology, Global phase](https://github.com/GoGoKo699/Quantum-Erasure-Budget-Metrology/blob/6898521d143c52e3cd5bf159e87546a413f885ba/science/global-phase.md).

Write $`\Delta h(k)=h(k+1)-h(k)`$. For each $`h=h_y`$,

```math
\|h\|_\infty\le \sqrt{D_y},\qquad
\|\Delta h\|_2\le 2D_y^{3/4}.
```

Indeed, $`2\|h\|_\infty\le\|\Delta h\|_1`$ since the sequence rises from zero and returns to zero. Factor the difference of squares and use $`\|\sqrt{h(\cdot+1)}+\sqrt h\|_2\le2`$ to get $`\|\Delta h\|_1\le 2\sqrt{D_y}`$. The second bound follows from the same factorization with the sum of square roots bounded by $`2\sqrt{\|h\|_\infty}`$. In particular $`D\ge(n+1)^{-2}`$ because $`h`$ has at most $`n+1`$ support points.

## 3. Estimating the list at a finer scale

We now prove $`D\gtrsim_q\log(2L)/(nL^2)`$ for **any** law of $`X`$. A direct count of candidates in intervals of width $`\sqrt n`$ misses the logarithm. We will test narrower intervals by inverting the noise on a restricted band of frequencies. The cost of inversion enters only through a difference of adjacent probabilities.

For real $`r\ge1`$ use the nonnegative function

```math
\begin{aligned}
b_r(s)&=\left(\frac{\sin(s/(2r))}{s/(2r)}\right)^2\\
&=\int_{-1/r}^{1/r}w_r(t)e^{its}\,dt,\\
w_r(t)&=r(1-r|t|)\quad (|t|\le 1/r).
\end{aligned}
```

Here $`b_r(0)=1`$. Uniformly for real $`u`$, $`\sum_{k\in\mathbb Z}b_r(k-u)\lesssim r`$ by the bound $`\min(1,4r^2/s^2)`$. The exact candidate in the list implies

```math
\mathbb E\sum_{v\in C} b_r(K-|T\oplus v|)\ge 1.
```

### Inverting a single noisy bit

Define two functions

```math
\begin{aligned}
A_0(t)&=\frac{1-q-qe^{-it}}a,\\
A_1(t)&=\frac{(1-q)e^{-it}-q}a .
\end{aligned}
```

For a fixed bit $`j`$ and noise bit $`Z_1`$, direct substitution gives $`\mathbb E A_{j\oplus Z_1}(t)=e^{-itj}`$. Hence for a binary string $`s`$, the product $`\Phi_s(t)=\prod_i A_{s_i}(t)`$ satisfies

```math
\mathbb E[\Phi_{Y\oplus v}(t)\mid X,V]
=e^{-it|T\oplus v|}.
```

For each observed string $`y`$ form the real sequence

```math
f_y(k)=\sum_{v\in C}\int_{-1/r}^{1/r}
w_r(t)e^{ikt}\Phi_{y\oplus v}(t)\,dt.
```

Conjugate symmetry makes this real. Taking conditional expectations in the two orders now gives

```math
1\le\mathbb E f_Y(K)
=\mathbb E_Y\sum_k h_Y(k)f_Y(k).
```

### A nonnegative approximation and its correction

Set $`u_s=(|s|-nq)/a`$ and define

```math
g_y(k)=\sum_{v\in C} b_r(k-u_{y\oplus v}).
```

The approximation satisfies $`\sum_k h_y(k)g_y(k)\lesssim Lr\sqrt{D_y}`$. To control the correction $`f_y-g_y`$, observe that $`A_j(t)`$ and $`e^{-it(j-q)/a}`$ agree in value and first derivative at zero. Taylor's theorem on $`|t|\le1`$ gives

```math
\begin{aligned}
|A_j(t)-e^{-it(j-q)/a}|&\le C_q t^2,\\
|A_j(t)|&\le e^{C_q t^2}.
\end{aligned}
```

Telescoping the difference of products therefore yields the uniform estimate

```math
|\Phi_s(t)-e^{-itu_s}|
\le C_q n t^2 e^{C_q n t^2}.
```

Constants denoted by $`C_q`$ may increase below. For one string $`s`$, put

```math
\begin{aligned}
J_s(t)&=\frac{\Phi_s(t)-e^{-itu_s}}{1-e^{-it}},\\
H_s(k)&=\int_{-1/r}^{1/r}
w_r(t)e^{ikt}J_s(t)\,dt .
\end{aligned}
```

The integrand extends continuously at zero. With $`H_y^*(k)=\sum_{v\in C}H_{y\oplus v}(k)`$ we have

```math
f_y(k)-g_y(k)=H_y^*(k)-H_y^*(k-1).
```

Since $`|1-e^{-it}|\gtrsim |t|`$ on this band, Parseval on $`[-\pi,\pi]`$ gives

```math
\begin{aligned}
\|H_s\|_2^2
&\le C_q r^2 n^2 e^{2C_q n/r^2}
\int_{-1/r}^{1/r}t^2\,dt\\
&\le C_q (n^2/r)e^{2C_q n/r^2}.
\end{aligned}
```

Summation by parts, followed by Cauchy–Schwarz, gives

```math
\begin{aligned}
&\left|\sum_k h_y(k)(f_y-g_y)(k)\right|\\
&\le \|\Delta h_y\|_2\,\|H_y^*\|_2\\
&\le C_q L n r^{-1/2} e^{C_q n/r^2}D_y^{3/4}.
\end{aligned}
```

This extra power of $`D_y`$ pays for the inversion. Averaging the two bounds and using concavity yields

```math
1\le C Lr\sqrt D
+C_q L n r^{-1/2}e^{C_q n/r^2}D^{3/4}.
```

## 4. Choosing the frequency band

Take $`r=A\sqrt{n/\log(2L)}`$ for a sufficiently large constant $`A`$ depending only on $`q`$. This ensures $`r\ge1`$ since $`L\le2^n`$. Put $`U=Lr\sqrt D`$ and $`\lambda=n/r^2`$. Then

```math
1\le C U+C_q\frac{\lambda e^{C_q\lambda}}{\sqrt L}U^{3/2}.
```

Choose $`C_q/A^2\le1/4`$. The coefficient of $`U^{3/2}`$ is at most a constant times $`\log(2L)L^{-1/4}`$, bounded uniformly for $`L\ge1`$. Hence $`U\gtrsim_q1`$ and

```math
D\gtrsim_q\frac{\log(2L)}{nL^2}
\ge \frac{\log(2M)}{nM^2}.
```

The last comparison uses monotonicity of $`\log(2t)/t^2`$ for $`t\ge1`$. Together with the support bound this proves the theorem. A public random choice of parity matrix independent of the phase and flips also obeys the lower bound by conditioning on that choice before averaging over the uniform phase.

## 5. Where linearity matters

For a general report $`F`$, the same Hadamard measurement gives a translation-invariant kernel. Let $`N=Y\oplus X`$ be its noise. For each binary string $`s`$, use $`h_s`$ here for the normalized Walsh coefficient

```math
\begin{aligned}
h_s&=\frac{\mathbb E(-1)^{s\cdot N}}{(2cd)^{|s|}}\\
&=\sum_e\frac{\sqrt{P_eP_{e\oplus s}}}{(2cd)^{|s|}}
\mathbf 1_{\{F(e)=F(e\oplus s)\}} .
\end{aligned}
```

The second line follows by summing $`W`$ against the character of $`s`$. Its weights describe independent bits, fair on the support of $`s`$ and Bernoulli with parameter $`p`$ elsewhere. If $`N`$ were an independent sum modulo two of a mask and the same noise $`Z`$ as above, the $`h_s`$ would be the Walsh coefficients of the mask law.

For two bits take $`F(e)=e_1\land e_2`$. Flipping one bit preserves the report precisely when the other bit is zero. Flipping both preserves it on $`01`$ and $`10`$. Thus

```math
\begin{gathered}
h_{00}=1,\qquad h_{11}=1/2,\\
h_{10}=h_{01}=1-p .
\end{gathered}
```

Walsh inversion forces the mass of the mask at $`11`$ to be

```math
\frac{1-2(1-p)+1/2}{4}=\frac p2-\frac18.
```

This is negative for $`0\lt p\lt1/4`$. The example rules out that independent-noise representation in general. It leaves open what bounds other arguments can prove for nonlinear reports.
