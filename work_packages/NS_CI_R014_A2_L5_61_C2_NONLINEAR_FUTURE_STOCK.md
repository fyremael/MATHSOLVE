# NS-CI-R014-A2-L5-61 — Contractive nonlinear future stock and the collective-smallness boundary

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-60 merge d959a388be6da88c44851a1c24e88313cac0c087, proof blob 30e4d20aa8b4be4eb3e07c7c5e904bc9f87c8eef; integration base f48c0c071486a4ce99bdc1278dec924036391bcc. Construct a convergent nonlinear future-observation functional for a fixed autonomous remote high-pass tail in a small collective critical Fourier norm. Prove its scale-uniform normalized stock estimate, Lipschitz sensitivity and forced stock inequality along an actual smooth solution interval satisfying the same collective condition. Construct actual activated strict-high initial data with uniformly bounded kinetic energy and arbitrarily large collective norm. The autonomous tail is an auxiliary projected equation, not the physical full unforced equation; its complement is an actual source. No inference of collective smallness from A2, uniform complementary budget, packing or certification.

## 1. Collective Fourier space and autonomous tail

Use the fixed smooth real even high-pass H=1-S_K0 of L5-57, with symbol between zero and one, zero at |xi|<=K0 and one at |xi|>=2K0. Let T(t) be the L5-53 compensated bank with output support lambda/4<=|xi|<=4lambda, t in its parabolic window J. Take K0>=8 lambda (and any larger fixed remote comparison required previously). For r=-1,0,1 use the Fourier-L1 norms

    X^r(f)= integral |xi|^r |fhat(xi)| dxi

with fixed Fourier normalization and Euclidean vector norm. All constants below may include Fourier normalization and bank constants but not K0, lambda or terminal frequency. X^-1 is invariant under the Navier-Stokes spatial-amplitude scaling f(x)->K f(Kx). On the high-supported real solenoidal subspace consider the autonomous auxiliary equation

    z_sigma=nu Delta z+N(z),
    N(z)=-H P div(z tensor z),    z(0)=h.

Write Phi_sigma(h) for its mild solution. It is not necessary that H be an orthogonal projection: the Fourier estimates use its bounded symbol. The high support is invariant because H kills the low output of the nonlinear term. The pressure projector preserves solenoidality, and the equation preserves reality.

Let a=nu K0^2/4 and define the norm

    Y(z)=sup_(sigma>=0) e^(a sigma) X^-1(z(sigma))
           +nu int_0^infty e^(a sigma) X^1(z(sigma)) d sigma.

Use continuous X^-1 representatives, with the second term Lebesgue integrable. The complete space can equivalently be built from weighted Fourier L1 functions of time. The linear heat estimate for high-supported input f is Y(e^(nu sigma Delta) f)<=C X^-1(f): for |xi|>=K0, nu |xi|^2-a>=3 nu |xi|^2/4, and direct integration in sigma of the weighted multiplier gives the second term. The same Fubini calculation gives, for a high-supported source g,

    Y(int_0^sigma e^(nu(sigma-r)Delta) g(r) dr)
       <= C int_0^infty e^(a r) X^-1(g(r)) dr.

Continuity in X^-1 follows by strong continuity of heat multipliers and the integrable source. The projected derivative cancels the inverse-frequency weight, so for N(z,w)=-H P div(z tensor w),

    X^-1(N(z,w))<=C X^0(z) X^0(w),
    X^0(z)^2<=X^-1(z) X^1(z).

The second inequality is Cauchy-Schwarz with respect to the positive measure |zhat| dxi. It implies

    int e^(2a sigma) X^0(z)^2 d sigma<=Y(z)^2/nu.

Cauchy-Schwarz in time, and e^(a sigma)<=e^(2a sigma), therefore bound the bilinear Duhamel map in Y by C Y(z)Y(w)/nu. Picard contraction on the ball of radius 2C X^-1(h) gives a unique global small mild solution for X^-1(h)<=epsilon_* nu, with epsilon_* an absolute sufficiently small constant. In particular

    Y(Phi(h))<=C X^-1(h),
    Y(Phi(h)-Phi(g))<=C X^-1(h-g)                               (1)

for any two data in the same small ball, by subtracting the mild equations and absorbing the bilinear difference. The fixed point is the limit of the full nonlinear iterations, not a finite Taylor truncation.

For each subinterval the Fourier scalar norm inequality applied to the heat equation with integrable X^-1 source gives

    X^-1(z(b))+nu int_a^b X^1(z) <=
          X^-1(z(a))+C int_a^b X^-1(z) X^1(z).

This follows frequency by frequency from the absolute-value inequality for the linear forced ODE, then integration; the source is integrable in the weighted L1 space. Choose epsilon_* small enough in view of the Y bound that C sup X^-1(z)<=nu/2. Then the X^-1 norm is nonincreasing and the small initial-data ball is invariant. Time translation gives the semigroup law by uniqueness of the mild small solution (the shifted weighted norm is bounded by the global Y bound; alternatively absorb the difference on successive intervals). This establishes a globally defined autonomous small-data flow. Its Fourier integrability is all that is required for the observable below. If the initial datum is also L2, the Picard iterates are uniformly in L-infinity L2 intersect L2 homogeneous H1: the forced heat energy estimate with tensor source gives the norm sup||z||2+sqrt(nu)||grad z||L2_t L2 <= C||h||2+C nu^-1/2||z_previous tensor z_previous||L2_t L2; the latter is bounded by C nu^-1/2 ||z_previous||L2_t X^0 sup||z_previous||2, hence absorbed for small epsilon_* using (1)'s uniform Picard ball. Weak compactness and the Fourier fixed-point convergence identify a finite-energy representative. No full NS energy identity is asserted for this auxiliary smooth high-pass equation.

## 2. Positive nonlinear future stock

For t in J define the nonnegative functional

    S_NL(t,h)=int_0^infty
        || -T(t) exp(-nu sigma Delta) P div[
               Phi_sigma(h) tensor Phi_sigma(h)] ||_bank d sigma.

The inverse heat factor remains a compact output multiplier; the field Phi itself is not evolved by inverse heat. The bank norm is the supremum over positions and the original compact angular/radial label space. The output symbol, including the derivative, has magnitude bounded by C lambda exp(16 nu lambda^2 sigma), since the actual observation time t remains in its original parabolic window. With K0>=8lambda, 2a>=16 nu lambda^2. Thus Fourier convolution and (1) give

    S_NL(t,h)<=C lambda int e^(2a sigma) X^0(Phi_sigma(h))^2 d sigma
              <= C lambda/nu X^-1(h)^2.                       (2)

The response is a continuous spatial function vanishing at infinity for a.e. sigma, by its integrable Fourier transform, and is measurable; the norm integral converges. The initial observed bank amplitude is A0=nu lambda R. Therefore

    S_NL(t,h)/A0 <= C [X^-1(h)/nu]^2 / R.                      (3)

Unlike the global L2 majorant of L5-58 this is uniform in lambda and remote cutoff on the collective small ball. It does not assert that all strict-high tails belong to that ball. It measures potential observable interference including correlations generated in the autonomous nonlinear future; there is no reason for it to vanish merely because the present pair force vanishes. In particular, the L5-59 and L5-60 narrow-cap fixtures can be made small in X^-1 by reducing their high amplitudes. Their pure cubic and quartic coefficients imply a nonzero auxiliary future observed force at small sigma, since the lower-order heat terms cannot reach the designated output. Thus these hidden correlations contribute to the functional without being separately enumerated. This is a convergence statement about the nonlinear flow, not an asserted power-series identity for every tail.

The same output estimate on the difference of two products, then Cauchy-Schwarz in time in the weighted X^0 norms and (1), gives the uniform local Lipschitz bound

    |S_NL(t,h)-S_NL(t,g)|
       <= C lambda/nu [X^-1(h)+X^-1(g)] X^-1(h-g).             (4)

This uses the difference of the full nonlinear flows, not their linear heat approximations. Spatial translations commute with H, P, heat and the nonlinear field and preserve the bank supremum, hence the stock is translation-invariant. No nonuniform deformation bound is established.

## 3. Exact expenditure and forced replenishment

Let F(t,z)=-T(t) P div(z tensor z). If t,t+d belong to J, the semigroup identity and compensation T(t+d)=T(t) exp(-nu d Delta) on the fixed output give

    S_NL(t+d,Phi_d(h)) + int_0^d ||F(t+r,Phi_r(h))||_bank dr
        = S_NL(t,h).                                         (5)

Indeed changing the auxiliary time variable from sigma to sigma+d in the first integral yields exactly the tail of the original stock integral. This is a true positive expenditure law for the autonomous nonlinear evolution, including its internal regeneration. No separate pure cubic or quartic source is needed. It differs from L5-59's heat-only law by the choice of the future flow.

For actual dynamics let u be a classical finite-energy solution on a compact subinterval I of J, sufficiently smooth that h=Hu is continuous in X^-1 and X^0, with h in L2_t X^0 and with complementary source

    J_h=-H P div(v tensor v+v tensor h+h tensor v), v=u-h,

integrable in X^-1. These hold for a smooth solution with uniformly bounded sufficiently high Sobolev norms on I; the high support avoids zero in h, J_h, and Fourier Cauchy-Schwarz gives X^0 of u from H^m, m>3/2. The actual h solves h_t=nu Delta h+N(h)+J_h. Suppose sup_I X^-1(h)<=epsilon nu with epsilon<=epsilon_*, further small enough for the estimates below.

On a subinterval [s,s+d] compare h(s+r) to Phi_r(h(s)). Their difference e(r) has zero initial value and solves the mild difference equation with source J_h. On finite intervals the unweighted Y norm (a=0) of the actual field is not assumed small globally. Instead the Fourier scalar inequality for e, and X^0 products, give

    X^-1(e(b))+nu int X^1(e)
      <= int X^-1(J_h)
          +C int [X^0(h)+X^0(Phi)] X^0(e).

For a uniform short-interval bound, apply the unweighted linear Duhamel estimate and Cauchy-Schwarz in time:

    Y_0(e) <= C int X^-1(J_h)
       + C nu^-1/2 (||h||L2_r X^0+||Phi||L2_r X^0) Y_0(e).

Here Y_0 is sup X^-1 plus nu times int X^1 on the comparison segment. It is finite by the classical hypothesis (take m>5/2 for X^1) and the autonomous mild estimate. The actual L2 norm is uniformly small on sufficiently short segments by absolute continuity (or continuity in X^0), and the autonomous norm is uniformly <=C epsilon sqrt(nu) by (1). Choose epsilon small and then segment length small enough for the second term to be absorbed. Thus

    sup X^-1(e)+nu int X^1(e) <= C int_segment X^-1(J_h),
    ||e||L2_r X^0 <= C nu^-1/2 int_segment X^-1(J_h).          (6)

At the right endpoint the actual and reference fields are both in the collective ball by hypothesis and invariance. Applying (4) to them bounds the discrepancy between their stocks by C epsilon lambda int_segment X^-1(J_h). The integral of the force difference on the segment is at most

    C lambda (||h||L2_r X^0+||Phi||L2_r X^0)
                      nu^-1/2 int_segment X^-1(J_h).

To pass to a vanishing mesh, the coefficient in parentheses tends to zero uniformly in the segment start: for the actual field by absolute continuity; for the reference field, use the mild solution map continuity from (1) into L2([0,infinity);X^0) (the interpolation inequality bounds differences) and compactness of {h(s):s in I} in X^-1. The images form a compact set in this L2 space, whose norm on [0,d] tends uniformly to zero by a finite-net argument. Apply (5) on each segment, compare the endpoint stock and force using (4),(6), sum, and pass to zero mesh. The scalar endpoint stocks telescope without differentiating the functional. This proves the actual conditional ledger

    S_NL(b,h(b)) + int_a^b ||F(t,h(t))||_bank dt
       <= S_NL(a,h(a))
           + C epsilon lambda int_a^b X^-1(J_h(t)) dt.        (7)

It is valid for any endpoints in I. In normalized units the source coefficient is C epsilon/(nu R). No assumption of Fréchet differentiability of the norm integral is needed. The source includes complementary transport, so this is not a transport-reduced mixed budget. It is an exact autonomous law plus a quantitative perturbation inequality on a smooth interval, not a general Leray result under A2. The fixed cutoff and original bank are unchanged; changing them requires separate stock accounting.

## 4. Strict-high shell thresholds do not imply collective smallness

The key hypothesis of (1)-(7) is not supplied by the campaign's strict-high definition. Fix a nonzero real solenoidal Schwartz field f with compact Fourier support in an annulus bounded away from zero. Choose dyadic scales K_i=K_* 2^(m i) for i=1,...,N, with fixed m large enough that the Fourier supports and their LP neighbors are disjoint. Let

    h_N(x)=delta nu sum_(i=1)^N K_i f(K_i x).

For sufficiently small fixed delta>0 (depending on c0, f and the LP partition), every nonzero shell of h_N has ||Delta_p h_N||inf<=C delta nu lambda_p<c0 nu lambda_p/2. This uses the uniform L1 LP kernels and the fact that a shell meets at most one scaled support. The energy and collective norm are exactly additive over disjoint Fourier supports (squared for energy):

    ||h_N||2^2=delta^2 nu^2 ||f||2^2 sum_i K_i^-1 <=C delta^2 nu^2/K_*,
    X^-1(h_N)=N delta nu X^-1(f).

Thus the energy is uniformly bounded in N while the critical Fourier norm is unbounded. Add the same activated low packet of L5-58 at fixed lambda with A0=nu R lambda, R sufficiently large. Choose K_* sufficiently large compared with K0=L lambda and the low-packet support, so H removes the low packet and preserves h_N. All high blocks remain strictly subthreshold at t=0, the selector is comparable to lambda independently of N by support and activation, and K0 can be chosen larger than the required LP comparison constant. Each finite N is actual smooth finite-energy solenoidal initial data with a local classical solution, and strict margins persist on a positive interval by high Sobolev continuity (no uniform interval length). This construction has no claim of large actual observable stock, failure of the autonomous flow for large X^-1, or divergence along one trajectory. It refutes the inference of the small collective norm from a per-shell bound plus bounded kinetic energy, even at an activated bank. The A2 integral on a sufficiently short local smooth interval is finite but this does not furnish collective smallness there.

## 5. Frontier

A single convergent nonlinear future stock now absorbs every order of its internal renewal exactly, with a scale-uniform relative allowance on a collective small-data ball. The actual complement enters (7) as an explicitly priced source. The genuine remaining boundary is to derive an appropriate collective contractivity condition from the actual selected dynamics, or build a more local/spectral correlation-sensitive norm for which strict-high shell smallness suffices. The disjoint-scale separator rules out simply replacing per-shell control by X^-1 smallness. It is not a counterexample to any larger-data nonlinear future functional. A second open obligation is to bound complementary replenishment modulo transport by the common physical budgets, without reinitializing stock across changing banks and cutoffs. No A2 closure, certification, or claim of all-orders impossibility. L5 active; L3/L4 closed; MATHCERT interface-only; independent blind cohort untouched.

Disposition:
COLLECTIVE_SMALL_CRITICAL_FOURIER_TAIL_HAS_CONVERGENT_NONLINEAR_FUTURE_STOCK__EXACT_AUTONOMOUS_EXPENDITURE_AND_CONDITIONAL_FORCED_LEDGER__PER_SHELL_SMALLNESS_DOES_NOT_IMPLY_COLLECTIVE_CONDITION__COMMON_BUDGET_OPEN.
