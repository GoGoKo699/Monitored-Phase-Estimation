"""Finite checks for global monitored phase estimation. No stochastic sampling."""
import os
if __name__ == "__main__":
    # These are small matrices, so parallel BLAS startup can dominate the checks.
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ.setdefault(key, "1")

from math import comb, sqrt, pi
from itertools import product
import numpy as np
from numpy.testing import assert_allclose
from scipy.special import gammaln, logsumexp
from scipy.stats import binom


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def signs(n):
    z = np.arange(1 << n)
    return 1 - 2 * ((z[:, None] >> np.arange(n)) & 1)


def noise_amplitudes(n, p):
    w = (signs(n) < 0).sum(axis=1)
    return np.sqrt(p**w * (1-p)**(n-w))


def schur_spectrum(n, t, p):
    """Symmetric polynomial coordinates, one vector per spin, expanded by multiplicity."""
    eigenvalues = []
    for h in range(n//2 - abs(t) + 1):
        m = n - 2*h
        b = m//2 + t
        mult = comb(n, h) - (comb(n, h-1) if h else 0)
        coeff = np.array([1.])
        for j in range(m):
            coeff = np.convolve(coeff, [sqrt(1-p), (-1 if j < b else 1)*sqrt(p)])
        vec = coeff * np.sqrt([comb(m, b)/comb(m, i) for i in range(m+1)])
        val = (4*p*(1-p))**h * (vec @ vec) / comb(n, n//2 + t)
        eigenvalues.extend([val]*mult)
    return np.sort(eigenvalues)


def check_phase_coordinate():
    """Direct Fourier samples of the corrected complex Gaussian of the spin lemma."""
    eta = .6
    lam = sqrt((1-eta)/(1+eta))
    beta = 2*lam/sqrt(eta)
    a = 1+lam**2
    x = np.arange(-128, 128)/8
    freq = 2*pi*np.fft.fftfreq(x.size, d=1/8)
    y = x[:, None]
    w = x+1j*y
    X = beta*(freq/a-y)
    def transform(s):
        packet = np.exp(-beta*s*w - (lam*w)**2/2 - abs(w)**2/2)
        corrected = packet*np.exp(1j*lam**2*x*y)
        field = np.fft.fft(np.fft.ifftshift(corrected, axes=1), axis=1)
        return field/np.linalg.norm(field)
    field = transform(0)
    prob = abs(field)**2
    covariance = np.sum(prob*freq*y)
    assert_allclose(covariance, 0, atol=1e-12)
    assert_allclose(np.sum(prob*X**2), (1-eta**2)/eta**2, atol=1e-11, rtol=0)
    for s in [-1.2, .7]:
        assert_allclose(transform(s), field*np.exp(1j*s*X), atol=1e-12, rtol=0)
    print(f"Gaussian phase coordinate  covariance {covariance:.2e}  variance {np.sum(prob*X**2):.8f}")


def check_schur():
    for n, t, p in [(6, 1, .2), (8, -1, .2), (10, 0, .2), (8, 2, .07), (6, -3, .4)]:
        # Enumerate every phase flip on the occupied Dicke shell.
        x = np.flatnonzero((signs(n) < 0).sum(axis=1) == n//2+t)
        phase = np.array([(-1)**i.bit_count() for i in range(1 << n)])
        amp = phase[x[:, None] & np.arange(1 << n)] * noise_amplitudes(n, p) / sqrt(len(x))
        rho = amp @ amp.T
        eig = np.linalg.eigvalsh(rho)
        pred = schur_spectrum(n, t, p)
        assert_allclose(pred, eig, atol=1e-11, rtol=0)
        assert_allclose(eig.sum(), 1, atol=1e-12, rtol=0)
        print(f"Schur n={n} t={t} p={p}  max eigenvalue gap {max(abs(pred-eig)):.2e}")


def lc(n, k):
    return gammaln(n+1) - gammaln(k+1) - gammaln(n-k+1)


def sector_masses(n, t, p):
    """Independent distance expansion of the spin norms, in log space."""
    eta = 1-2*p
    q = np.zeros(n//2+1)
    for h in range(n//2-abs(t)+1):
        m = n-2*h
        j = np.arange(m//2-abs(t)+1)
        poly = logsumexp(lc(m//2+t, j) + lc(m//2-t, j) + 2*j*np.log(eta))
        mult = lc(n, h) + np.log((m+1)/(n-h+1))
        q[h] = np.exp(mult + h*np.log(1-eta**2) + poly - lc(n, n//2+t))
    assert_allclose(q.sum(), 1., atol=2e-10, rtol=0)
    return q


def check_cross_weight(n, t, p, exact):
    """Cross-weight matrix elements from Hamming distances between two shells."""
    eta = 1-2*p
    h = np.arange(n//2)
    m = n-2*h
    log_mult = lc(n, h)+np.log((m+1)/(n-h+1))
    b2 = np.exp(log_mult+(n-h)*np.log1p(-p)+h*np.log(p)
                +.5*np.log(n/m)-.5*np.log1p(-(p/(1-p))**2))
    correction = 1+(1/n-eta/m)*t**2
    approx = np.sqrt(b2)*correction
    check(n*np.linalg.norm(np.append(approx, 0)-exact) < 1, "Gaussian prefactor")
    pred = b2*correction*np.exp(-.5*(1-eta**2)*t**2/(eta*m))
    overlap = np.zeros_like(b2)
    for k in range(n//2-t+1):
        M = m[k]
        a, b = M//2+t, M//2
        # A weight-a string loses i+t ones and gains i ones to reach weight b.
        i = np.arange(M//2-t+1)
        poly = logsumexp(lc(a, i+t)+lc(M-a, i)+(2*i+t)*np.log(eta))
        norm = .5*(lc(M, a)-lc(M, b)-lc(n, n//2+t)-lc(n, n//2))
        overlap[k] = np.exp(log_mult[k]+k*np.log1p(-eta**2)+norm+poly)
    gap = n*np.sum(abs(overlap-pred))
    check(gap < .3, "Gaussian cross-weight matrix elements")
    return gap


def check_correction():
    p = .2
    eta = 1-2*p
    for L in (10, 20, 30, 40):
        n, t = L**2, 3*L//5
        exact = np.sqrt(sector_masses(n, t, p))
        base = np.sqrt(sector_masses(n, 0, p))
        m = n-2*np.arange(n//2)
        approx = np.zeros_like(base)
        approx[:-1] = base[:-1]*(1 + t*t*(1/n - eta/m))
        raw = n*np.linalg.norm(exact-base)
        fixed = n*np.linalg.norm(exact-approx)
        check(fixed < 1 and fixed < raw/5, f"sector correction L={L}")
        gap = check_cross_weight(n, t, p, exact)
        print(f"Sector L={L}  N times errors  centered {raw:.5f}  corrected {fixed:.5f}"
              f"  Gaussian overlap {gap:.5f}")


def pinched_x(n, p, label):
    """Rows are x, columns are y. Sum branch probabilities after a Hadamard readout."""
    parity = np.array([(-1)**i.bit_count() for i in range(1 << n)])
    a = np.arange(1 << n)
    H = parity[a[:, None] & a] / sqrt(1 << n)
    amp = sqrt(1 << n)*H*noise_amplitudes(n, p)
    return sum(((amp[:, label == m]) @ H[label == m])**2 for m in np.unique(label))


def bit_channel(n, q):
    w = np.array([i.bit_count() for i in range(1 << n)])
    dist = w[np.bitwise_xor.outer(np.arange(len(w)), np.arange(len(w)))]
    return q**dist * (1-q)**(n-dist)


def check_parity():
    n, p = 5, .13
    q = .5 - sqrt(p*(1-p))
    rows = (0b01011, 0b10110)
    C = [0, *rows, rows[0]^rows[1]]
    x = np.arange(1 << n)
    wt = np.array([i.bit_count() for i in x])
    label = wt[x & rows[0]] % 2 + 2*(wt[x & rows[1]] % 2)
    obs = pinched_x(n, p, label)
    bsc = bit_channel(n, q)
    pred = sum(bsc[x ^ c] for c in C)/len(C)
    assert_allclose(obs, pred, atol=1e-13, rtol=0)
    # Integrate both halves of a triangle. Keep each hidden shift fixed.
    nodes, weights = np.polynomial.legendre.leggauss(32)
    r = 1.7
    theta = (nodes+1)/(2*r)
    z = np.exp(-1j*theta)
    a0 = (1-q-q*z)/(1-2*q)
    a1 = ((1-q)*z-q)/(1-2*q)
    assert_allclose((1-q)*a0+q*a1, 1, atol=1e-14, rtol=0)
    assert_allclose(q*a0+(1-q)*a1, z, atol=1e-14, rtol=0)
    inverse = sum(a0**(n-wt[x ^ c, None])*a1**wt[x ^ c, None] for c in C)
    for shift in C:
        avg = bsc[x ^ shift] @ inverse
        integral = ((avg*z**(-wt[:, None])).real @ ((1-r*theta)*weights))
        direct = sum(np.sinc((wt-wt[x ^ shift ^ c])/(2*pi*r))**2 for c in C)
        assert_allclose(integral, direct, atol=2e-12, rtol=0)
        check(integral.min() >= 1-2e-12, "true shift contribution")
    print(f"Parity X readout  max gap {np.max(abs(obs-pred)):.2e}  inverse kernel verified")

    # For AND, test whether a nonnegative mixture of translated BSC rows exists.
    for p in (.07, .125, .2):
        q = .5-sqrt(p*(1-p))
        and_law = pinched_x(2, p, np.array([0, 0, 0, 1]))[0]
        mix = np.linalg.solve(bit_channel(2, q).T, and_law)
        assert_allclose(mix[3], p/2-1/8, atol=1e-13, rtol=0)
        check(mix[3] < 0, "AND inverse mass at 11")
        print(f"AND p={p}  inverse mass at 11  {mix[3]:.6f}")


def wrap(t):
    return (t + pi) % (2*pi) - pi


def check_pilot():
    # Exact binomial counts for the pilot, with angle zero assigned to a zero vector.
    p, shots, d, K = .1, 48, 3, 8
    j = np.arange(K)
    a = sqrt(2/(K+1))*np.sin(pi*(j+1)/(K+1))
    grid = 2*pi*np.arange(2048)/2048
    fine_prob = abs(np.exp(1j*np.outer(grid, j)) @ a)**2/len(grid)
    assert_allclose(fine_prob.sum(), 1., atol=1e-13, rtol=0)
    loss = fine_prob @ (4*np.sin(grid/2)**2)
    assert_allclose(loss, 2-2*np.cos(pi/(K+1)), atol=1e-13, rtol=0)
    counts = np.arange(shots+1)
    axis = 2*counts-shots
    pilot = np.arctan2(axis[None, :], axis[:, None]).ravel()
    for theta in (.17, 2.12, 2*pi-.01):
        px, py = (1 + (1-2*p)*np.array([np.cos(theta), np.sin(theta)]))/2
        weights = np.outer(binom.pmf(counts, shots, px), binom.pmf(counts, shots, py)).ravel()
        err = wrap(pilot[:, None] - theta)
        good = (abs(err) <= pi/(2*d)) & (abs(wrap(grid)) <= pi/2)
        out = wrap(err + wrap(grid - d*err)/d)
        check(np.all(abs(out) <= abs(err) + pi/d + 1e-12), "nearest alias distance")
        assert_allclose(out[good], np.broadcast_to(wrap(grid)/d, out.shape)[good],
                        atol=1e-12, rtol=0)
        mse = weights @ ((out**2) @ fine_prob)
        check(loss/d**2 <= mse < .1, "pilot mean square")
        print(f"Pilot theta={theta}  fine chordal cost {loss:.6f}  grid circular MSE {mse:.6f}")


def packet(u, z, alpha):
    # sinc(u / 120)^14 has angular bandwidth 14*pi/120. Handle the removable zero.
    base = np.sinc(u/120)
    slope = np.divide(np.cos(pi*u/120)-base, u, out=np.zeros_like(u), where=(u != 0))
    phase = np.exp(1j*z*u)
    f = (1+alpha*u*u)*base**14*phase
    df = phase*(2*alpha*u*base**14 + (1+alpha*u*u)*14*base**13*slope) + 1j*z*f
    return f, df


def check_translation():
    # A Fourier grid on a large cyclic interval for the unwindowed identity.
    size = 512
    pos = np.rint(np.fft.fftfreq(size)*size)
    omega = 2*pi*np.fft.fftfreq(size)
    taper = np.clip((abs(omega)-1.25)/1.5, 0, 1)
    ramp = omega*(1-10*taper**3+15*taper**4-6*taper**5)
    L = 32
    alpha = .006
    for z, s in product((-.47, .18, .49), (-.375, 1., 7.13)):
        v = packet(s-pos, z, alpha)[0]
        recovered = np.fft.ifft(np.fft.fft(v)*np.exp(1j*s*ramp))
        assert_allclose(recovered, packet(-pos, z, alpha)[0], atol=2e-9, rtol=0)

    # Evaluate in Fourier space. Only the R nonzero slots of the envelope enter.
    # Sum differences on the integer charge grid and integrate the derivative
    # separately at cell midpoints. Divide both by the measured squared norm.
    for R in (8, 16, 32):
        r = np.arange(1, R)
        x = r/R
        D = np.exp(4-1/(x*(1-x)) + 1j*.9*r/R)
        matrix = D[:, None]*np.exp(-1j*r[:, None]*omega)/sqrt(size)
        total = energy = derivative = 0.
        for z in (-.48, .29):
            prev = np.zeros(size)
            for k in np.array_split(np.arange(-112*L, (112+R)*L+1), 48):
                s = k[:, None]/L
                v = packet(s-r, z, alpha)[0]
                u = (v @ matrix)*np.exp(1j*s*ramp)
                total += np.sum(abs(u)**2)
                energy += np.sum(abs(np.diff(u, axis=0, prepend=prev[None, :]))**2)
                prev = u[-1]
                v, dv = packet(s-r-.5/L, z, alpha)
                derivative += np.sum(abs(dv @ matrix + 1j*ramp*(v @ matrix))**2)/L**2
            energy += np.sum(abs(prev)**2)
        cost = energy/total
        scaled = (R*L)**2*cost
        check(abs(energy/derivative-1) < 2e-4, "charge and derivative energies")
        check(1 < scaled < 100, "scaled finite packet cost")
        print(f"Translation R={R}  scaled cost {scaled:.5f}  discrete/integrated {energy/derivative:.8f}")


if __name__ == "__main__":
    check_schur()
    check_phase_coordinate()
    check_correction()
    check_parity()
    check_pilot()
    check_translation()
    print("All finite checks passed.")
