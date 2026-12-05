# NS-CI-R014-A2-L5-51 — Whole-space nonlinear coherence stability

## Scope and disposition

Tracker MATHSOLVE#59; protected predecessor L5-50 merge 60b8b9d20cd7514e11cbfab43e94c230d6bf399c, proof blob b97459bf26a733e96fe66a62c39298e653d6a504. Integration base 98f7932cbe8c240e9756585f5581978d8c5243d6. This tranche establishes a sufficient initial-snapshot coherence criterion in the actual unforced whole-space NSE, not a proof that the selected overshoots satisfy that criterion. L5-50's scalar reconstruction does not automatically provide this global Fourier contract. No certification or independent-blind attribution.

## 1. Normalization and initial data

In dimensionless variables solve the unforced incompressible equation on R^3 with viscosity 1:

    U_t - Delta U = -P div(U tensor U),   div U=0.

For the Fourier convention f(x)=integral exp(i x dot k) fhat(k) dk, use the Wiener norm ||f||_A=integral |fhat(k)| dk (Euclidean norm for vectors; compatible tensor norm). It dominates ||f||_infty and obeys the product convolution estimate. Leray projection P is contractive in this norm. Constants below depend only on the fixed LP partition and on M>=1, never on R or physical frequency.

Let U(0)=f+g, both real divergence-free Schwartz functions (the same argument works for sufficiently smooth finite-energy data in A). Put R=||f||_infty>=1 and suppose ||f||_A<=M R, ||g||_A<=eta R. The coherent component f has Fourier support in the annulus 1-delta<=|k|<=1+delta, 0<delta<=1/4. No frequency restriction on g. Let w(t)=exp(t Delta) f. In particular ||w(t)||_A<=M R and, on 0<=t<=1,

    ||w(t)-exp(-t) f||_A <= C delta M R.

This follows from the mean-value theorem applied to the scalar heat factors on the annulus. We give two independent sufficient geometric mechanisms for small nonlinear forcing of w.

## 2. Directional and helical depletion

### Directional caps

Suppose fhat is supported in the two balls B(n,delta), B(-n,delta) for some unit vector n. For input wavevectors k,l in this support, choose signs s_k,s_l in {+1,-1}. By incompressibility k dot what(k)=0,

    |what(k) dot l|
    = |what(k) dot (l-s_l s_k k)|
    <= 2 delta |what(k)|.

This holds for opposite caps as well as the same cap. The convolution formula for (w dot grad)w therefore gives

    ||P[(w dot grad)w]||_A <= 2 delta ||w||_A^2 <= 2 delta M^2 R^2.

No restriction is made on the Fourier support of the actual solution after initialization.

### Helical shell

Alternatively allow every angular direction in the annulus, but impose

    i k cross fhat(k) = sigma |k| fhat(k),   sigma in {+1,-1} fixed.

Reality is compatible with this condition because conjugation and k->-k preserve it. The heat flow preserves the eigenpolarization, so

    ||curl w - sigma w||_A <= delta ||w||_A.

The vector identity (w dot grad)w = grad(|w|^2/2) - w cross curl w gives

    ||P[(w dot grad)w]||_A
        = ||P[w cross (curl w - sigma w)]||_A
        <= delta ||w||_A^2 <= delta M^2 R^2.

The equality is of norms (the projected vectors differ in sign); the gradient is removed by P. This mechanism does not require narrow angular caps. Both mechanisms prove the uniform projected heat-reference forcing bound F<=2 delta M^2 R^2 on [0,1]. The underlying exact plane-wave/Beltrami limits by themselves are not nonzero finite-energy whole-space fields, so a finite-width packet and a full nonlinear stability proof are essential.

## 3. Stability against all generated nonlinear modes

Set z=U-w. The mild equation, with signs immaterial to the estimates, is

    z(t)=exp(t Delta)g
       - integral_0^t exp((t-s)Delta) P[(w dot grad)w](s) ds
       - integral_0^t exp((t-s)Delta) P div
          [w tensor z + z tensor w + z tensor z](s) ds.

The heat semigroup contracts A and the derivative multiplier satisfies

    ||exp(t Delta) P div F||_A <= C t^(-1/2) ||F||_A.

This follows by maximizing |k| exp(-t |k|^2); P has symbol norm at most 1. The tensor product estimate then gives, on a bootstrap interval where ||z||_A<=R,

    ||z(t)||_A <= eta R + F t
      + C(2M+1)R integral_0^t (t-s)^(-1/2)||z(s)||_A ds.

Use Y_beta(t)=sup_{0<=s<=t} exp(-beta s)||z(s)||_A. For the forcing term use the actual unweighted integral before bounding it: exp(-beta t) F t <= F/beta. For the convolution term,

    integral_0^infty r^(-1/2)exp(-beta r) dr = sqrt(pi/beta).

Choose beta=B_M R^2, B_M>=1 sufficiently large that C(2M+1)R sqrt(pi/beta)<=1/2. Then

    Y_beta(t)<=2(eta R+F/beta),
    sup_{0<=s<=t}||z(s)||_A<=2 exp(beta)(eta R+F/beta).

For any fixed small tolerance alpha>0, choosing

    delta+eta <= c_(M,alpha) exp(-B_M R^2)

with c_(M,alpha) sufficiently small makes this last bound <=alpha R for every R>=1 (F/beta<=2 delta M^2/B_M and R>=1). This is a conservative sufficient corridor, not a necessary or sharp rate. In particular choose alpha<1 to close the strict bootstrap.

For completeness: smooth finite-energy initial data admit a local H^m solution for integer m>=3. The corresponding A mild solution is continuous and unique locally by contraction with the integrable derivative kernel on a small time interval; H^m embeds continuously into A by Fourier Cauchy-Schwarz for m>3/2. The bootstrap thus applies to the actual local solution. A bounded A norm implies bounded spatial supremum. The standard integer Sobolev product estimate ||U tensor U||_H^m<=C_m ||U||_infty ||U||_H^m, integration by parts against U in H^m, and Young give

    d/dt ||U||_H^m^2 + ||grad U||_H^m^2
        <= C_m ||U||_infty^2 ||U||_H^m^2.

Consequently the H^m norm stays finite on [0,1] by Gronwall, and local continuation closes existence throughout the bootstrap interval and up to t=1. Smoothness follows by higher-order continuation for Schwartz data. This uses no A2 hypothesis or future coherence assumption. The solution is the usual smooth finite-energy NSE solution; weak-strong uniqueness holds in the Leray-Hopf class on its smooth interval. The proof does not extrapolate beyond that interval.

## 4. Actual LP activation and charge

Take a fixed smooth radial Fourier multiplier T with symbol m(k) between 0 and 1, equal to 1 for 3/4<=|k|<=5/4 and supported in 1/2<|k|<2. Then T w=w and

    ||T U(t)||_infty >= ||w(t)||_infty-||T z(t)||_infty
      >= exp(-t) R - C delta M R - alpha R.

Choose alpha<=exp(-1)/4, and reduce c_(M,alpha) so C delta M<=exp(-1)/4. Thus

    inf_[0,1] ||T U(t)||_infty >= exp(-1)R/2.

The exact solution need not remain cap-supported or helical. The estimate controls all nonlinear interference in the stated norm. T has integrable kernel. Under the physical scaling

    u(t,x)=nu lambda U(nu lambda^2 t,lambda x),   lambda>=4,

the filter with symbol m(k/lambda) retains sup amplitude >=c nu lambda R for every physical time 0<=t<=1/(nu lambda^2). Its support intersects only a bounded number of physical LP blocks at frequencies comparable to lambda, regardless of the generated spectrum of U. By the partition of unity and uniform L1 kernel bound at all lambda, at least one of these blocks satisfies

    ||u_p(t)||_infty >= c nu lambda R,   lambda_p comparable to lambda.

For R>=R_* (depending only on fixed selector threshold c_0, filter and partition), this strictly violates ||u_p||_infty < c_0 nu lambda_p. In the strict-high convention of the programme, p<=Q and Lambda>=c lambda (or the inequality is automatic if Q is infinite). The shell may vary in time; no need to select one constant p. Therefore

    integral_0^(1/(nu lambda^2)) Lambda(t)^2 dt >= c/nu.

This is a true unforced finite-energy whole-space NSE selector charge, not a periodic or scalar surrogate. It is conditional on an initial global coherent Fourier component dominating a small residual, not on a condition involving Lambda or the desired future charge.

## 5. Nonvacuity under finite-energy and Leray bounds

Fix unit n and e perpendicular to n. Choose a nonnegative even smooth bump supported in B(0,1/2) with integral 1, and its delta-scaled version b_delta(k)=delta^(-3)b(k/delta). Define

    fhat(k)=a_R [b_delta(k-n)+b_delta(k+n)] P_k e.

This is real-even, smooth compactly supported away from zero and divergence-free. At x=0 the e component of f is at least 2 a_R(1-C delta^2), while ||f||_A<=2 a_R. Normalize a_R>0 so ||f||_infty=R. For delta<=1/4 the comparability M may be taken as a fixed constant, for example M=2 since |k dot e|/|k|<=1/3 in the larger caps. These are Schwartz initial data, not infinite plane waves. Take g=0 and delta positive satisfying the stability corridor. The L2 energy is finite and <=C R^2 delta^(-3) by Parseval. For each R choose lambda sufficiently large that

    ||u(0)||_2^2=nu^2 lambda^(-1)||f||_2^2 <= E_0

for a fixed prescribed E_0>0. The exact smooth energy identity bounds both the physical energy supremum and nu integral ||grad u||_2^2 dt by this fixed initial budget (with the usual factor 1/2). The selector charge lower bound remains c/nu as lambda and R grow. Thus the sufficient class is nonempty even with uniform finite energy and Leray dissipation budgets; the large normalized spatial extent needed by the narrow cap can be scaled down in physical space. This is a family of separate initialized trajectories, not infinitely many episodes on one trajectory.

The helical class also has finite-energy examples: use a smooth Fourier bump away from the origin with its conjugate reflection, applying the helical projector (P_k+sigma i k cross/|k|)/2 to a fixed transverse real vector, with support sufficiently close to a point on the unit sphere. The projection has nonzero real part at that point; reality and the eigencondition follow from its symbol. Normalizing as above yields bounded A-to-sup ratio for narrow enough bumps. No exact single-radius nonzero L2 Beltrami field is asserted.

## 6. Interface with L5-50 and remaining gap

If an actual selected packet at the escaping physical scale lambda=N/(h epsilon) has, after translating, rotating and normalizing, the initial decomposition above with sufficiently large R and the specified coherence/residual corridor, the actual NSE then preserves an activated shell for a viscous time 1/(nu lambda^2). This is the duration scale of the L5-49 plateau. The theorem does not require a scalar evolution or an assumption of future threshold violation. But the local band-projection lower bound from L5-50 alone does not imply the global A-norm ratio, small complementary component, directional cap or common helicity, or the exponential corridor. In particular, other comparably strong bands may be present. The initialization/selection condition is a serious substantive restriction.

Earlier L5-16 excludes a generic absolute same-band forcing improvement, and L5-29 shows pointwise scalar shell data do not force polarization depletion. The present result converts two exact depletion mechanisms into a nonlinear finite-energy persistence theorem. It does not reopen those failed generic arguments. Nor does it derive the creation of an escaping packet by actual NSE, prove a parabolic residence theorem for arbitrary active shells, prove disjointness/packing, or prove A2.

Next: replace the global Fourier coherence corridor by a local signed interference observable that can be estimated from selected whole-space dynamics, or quantify the cost when coherence fails. In particular, distinguish interaction defects caused by other directions/helicities from transport by lower modes (which can be removed by a moving frame). A2 open, L5 active, L3/L4 closed, MATHCERT interface-only; independent blind cohort untouched.

Candidate disposition:
DIRECTIONAL_OR_HELICAL_FOURIER_COHERENCE_YIELDS_ACTUAL_WHOLE_SPACE_PARABOLIC_SELECTOR_CHARGE__INITIAL_SELECTION_AND_LOCAL_INTERFERENCE_OPEN.
