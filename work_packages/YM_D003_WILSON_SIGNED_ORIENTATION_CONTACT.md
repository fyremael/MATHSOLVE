# YM-D003 — signed equilibrium force orientation and the physical contact boundary

**Status:** exact Wilson transported-force identity, strict normalized initial force dissipation comparison at sufficiently large bare beta uniformly over dyadic volumes, and reflected-null sector of the local score. Not a fixed-positive-physical-radius response, mass gap or certification.

Derivation base grandchallenge/MATHSOLVE@773d472743d584eb4a458b28857c5839b5decd97. Consumes protected #1577 and #1580 (39dfa5fb3adae542c4bb722e16fdd4bcca314c52). Exact source and AGENTS readback CONTROL 6efa9fa8ae6848d7bc35c5ecdbd7fe05 and c505eb6c1a8941c68e2493563fe09b18. No changed YM dependencies. Programme #4274 merged 53d292827f56daa4c829909beb6b4ceb8401c02a; #4288 submitted. No controller/certification mutation.

## 1. Exact transported equilibrium force covariance

Use periodic four-dimensional fundamental SU(2) Wilson law mu_beta proportional to exp(-beta H) product Haar, H=sum_p d_p, d_p=1-u_p, ell>=4, V=ell^4, beta>0. Let h_j(x) be the imaginary quaternion force in the left invariant frame of the positive link U_j(x), and F the full force. Use covariant forward transports T_i of #1580. Write Q(s)=E|F(U_s)|^2 under Wilson gradient flow from equilibrium.

For each invariant generator X_e^b, Gibbs integration by parts gives E h_e^b f=beta^-1 E X_e^b f. For i=j consecutive collinear j-links share no plaquette. The next force is independent as a function of the first link. The derivative of Ad_(U_j(x)) on a color vector along e_b is its bracket with e_b; its b component is zero. Hence E<h_j(x),T_j h_j(x)>=0.

For i distinct from j, the parallel links U_j(x), U_j(x+i) share exactly one plaquette. Set A=U_i(x), B=U_j(x+i), C=U_i(x+j), D=U_j(x), P=A B C^-1 D^-1. The transport Ad_A is independent of the two varied links. The mixed derivative of -Re P for left variations e_b at D and Ad_A^-1 e_b at B is Re(e_b P e_b)=-Re P, by differentiating the inverse D and cyclic permutation in the real trace. Summing b=1,2,3 and integrating by parts gives

$$
E\langle h_j(x),T_i h_j(x)\rangle=-3\beta^{-1} E u_{ij}(x),\qquad i\ne j .
$$

For i>j use the plaquette with exchanged axes, whose real part is the same. Summing differences, counting each plaquette twice,

$$
E K(F)=8Q(0)+12\beta^{-1}(6V-EH)=9Q(0).
$$

The last equality is beta Q(0)=12(6V-EH). This matches the normalized free initial covariant gradient rate, without freezing transport or assuming a Gaussian law. For separated force endpoints with a connecting transporter independent of both endpoint links the correlation is zero if the links share no plaquette. Paths using an endpoint link can generate derivative terms. These are initial equilibrium identities only.

## 2. Signed orientation on the actual equilibrium measure

For the horizontal actual force D^*F=0. Define R_0=E[Hess H(F,F)-K(F)] as in #1580. Since Q'(0)=-2 E Hess H(F,F), section 1 and #1577 give exactly

$$
-2R_0=Q'(0)+18Q(0)
=\beta^{-1}\left(120EH-6E\sum_e D_e^2-24E\sum_p d_p^2+20Q(0)\right),
$$

where D_e=6-x_e=sum_(p incident to e) d_p is the staple deficit, not the gauge tangent map. Cauchy-Schwarz gives sum_e D_e^2<=24 sum_p d_p^2. Thus

$$
-2R_0\ge\beta^{-1}\left(120EH-168 E\sum_p d_p^2+20Q(0)\right).
$$

This sign criterion concerns ordinary equilibrium plaquette moments, not assumed horizontal mode weights.

## 3. Volume-uniform weak-bare-coupling sign

Restrict to periodic side ell=2^m, m>=2. Use the classical site-reflection chessboard inequality (Froehlich-Israel-Lieb-Simon, https://inspirehep.net/literature/136161). The closed-unit-cube application to Wilson link fields is also used in the large-field discussion of Bhattacharjee et al., https://hexagonmath.org/2610.00341 (external reference, no adoption of their continuum or mass-gap claims). Across opposite site planes, the Wilson action splits into two mirror-image halves and plane plaquettes, with plane weights split equally. Given the links in the planes, the two half measures factorize. Haar and the action are reflection invariant. Conditional Cauchy-Schwarz gives the reflection folding inequality for closed half-torus observables, allowing shared boundary links. Apply the standard dyadic chessboard inequality in the four coordinates: the expectation of a nonnegative indicator supported in one closed unit cube is at most the V-th root of the expectation of the product of its reflected copies in all V cubes.

Take the indicator d_p>=delta for a specified plaquette in a unit cube. Each disseminated event forces one plaquette in its cube to have deficit at least delta. Each plaquette belongs to at most four closed unit cubes, so the intersection implies H>=V delta/4. Thus P_beta(d_p>=delta)<=Z_beta^(-1/V) exp(-beta delta/4).

For beta>=1 restrict every positive link to geodesic radius beta^-1/2 about identity. Its S^3 Haar mass is at least (8/(3 pi^3)) beta^-3/2 >= beta^-3/2/16 by sin(theta)>=2theta/pi on [0,1]. Every plaquette has chord distance at most 4/sqrt(beta) from identity by telescoping; H<=48V/beta. There are 4V links, so Z_beta>=exp(-60V) beta^(-6V). Consequently

$$
P_\beta(d_p\ge\delta)\le e^{60}\beta^6 e^{-\beta\delta/4}.
$$

This deliberately crude large-field estimate is uniform in dyadic volume; the reflection-positivity method is established.

For a lower first moment, condition on the other links of a plaquette. Its oriented staple is a unit quaternion W and d_p=1-U_e dot W. In the six-staple law let t=beta r<=6 beta and A(t)=E_t q_0. Then E_e U_e=A(t)S/r (zero for r=0). One-link integration by parts gives t E_t(1-q_0^2)=3 A(t). Since 1-q_0^2<=2(1-q_0),

$$
E_e d_p\ge1-A(t)\ge\frac3{2t+3}\ge\frac1{4\beta+1}.
$$

At t=0 the bound also holds. For beta>=4096 set delta=4(60+10 log beta)/beta. The tail estimate gives P(d_p>=delta)<=beta^-4. Splitting the second moment at delta using 0<=d_p<=2 yields

$$
\frac{E d_p^2}{E d_p}\le\delta+4(4\beta+1)\beta^{-4}<\frac14 .
$$

The last inequality follows at beta=4096 using log(4096)<12, and both summands decrease thereafter. No perturbative expansion used. Section 2 therefore proves

$$
Q'(0)+18 Q(0)\ge \frac{78 EH+20Q(0)}{\beta}>0,
$$

and the strict normalized comparison

$$
\frac{Q'(0)}{Q(0)}-\frac{Q'_{\rm free}(0)}{Q_{\rm free}(0)}
=\frac{Q'(0)}{Q(0)}+18>\frac{20}{\beta}
$$

for every beta>=4096 and dyadic torus ell>=4. The actual initial force is biased in expectation toward orientations where curvature reduces dissipation relative to its own covariant diffusion. This does not assert a negative correction in every configuration, a sign for fractional action decay Q(0)/EH, or a distinction from compact Abelian theory. The tail gives EH/V=O(log beta/beta), Q(0) asymptotic to 72V/beta; the exact signed expression bounds the normalized correction above by O(log beta/beta), uniformly in dyadic volume. The positive correction tends to zero. No extrapolation over O(a^-2) smoothing times is justified.

## 4. Physical contact boundary and scalar-channel bridge

For a smooth local insertion R with E[R|U_(not e)]=0, every probe independent of U_e has E[R probe]=0. If R is supported strictly inside a positive-time half-torus, its reflection is such a probe. In the reflection-positive pre-Hilbert form R is null and pairs to zero with all reflected positive-half observables. This extends at fixed finite spatial cutoff to stationary infinite-time Wilson by local integration by parts or stationary limits. It concerns the reflected norm, not Euclidean L2. The physical contact-null observation for local force scores is also in Bhattacharjee et al., https://hexagonmath.org/2610.00341; no novelty claimed for it.

Write A_ef for invariant-frame Hessian blocks. Equivalence modulo contact below means equality tested against all bounded probes independent of the differentiated links. With all local supports inside the positive half, it yields equality of reflected states, without continuum nontriviality or normalization claims.

First, #1572 gives

$$
|h_e|^2\ \equiv\ \frac3\beta x_e .
$$

The residual is -B_e/beta, conditionally centered. The force-square insertion is not necessarily null: its contact-subtracted representative is a staple-energy insertion. Section 1 holds conditionally on the complement of the first link by the same integration, so

$$
|T_i h_j-h_j|^2\ \equiv\
\frac3\beta\left(x_{j,x}+x_{j,x+i}
+2{\bf1}_{i\ne j}u_{ij}(x)\right).
$$

The residual is a sum of terms separately conditionally centered at a differentiated link. The collinear transporter derivative contracted with its own generator is exactly zero. All displayed scalar insertions are gauge invariant.

Second, the signed Hessian contraction has a local scalar reduction. For diagonal A_ee=x_e I_3, integration by parts with x_e times the force gives E_e x_e|h_e|^2=beta^-1 E_e[3x_e^2-|h_e|^2], hence

$$
h_e^T A_{ee}h_e\ \equiv\ \frac{3x_e^2}{\beta}-\frac{3x_e}{\beta^2}.
$$

For distinct e,f sharing unique plaquette p, A_ef^(ab)=X_e^a X_f^b H. With probe O independent of both e,f, integrate by parts on e with h_f^b A_ef^(ab), then on f with X_e^a A_ef^(ab). Distinct-link frames commute, so summing gives

$$
E[O\,h_e^T A_{ef}h_f]
=E\left[O\left(\frac{\|A_{ef}\|_{\mathrm{HS}}^2}{\beta}
+\frac{\Delta_f\Delta_e H}{\beta^2}\right)\right].
$$

By #1577 the mixed norm squared is 2+u_p^2. Each of Delta_e and Delta_f applied to u_p gives -3u_p; other plaquettes depend on at most one differentiated link. Thus

$$
h_e^T A_{ef}h_f\ \equiv\
\frac{2+u_p^2}{\beta}-\frac{9u_p}{\beta^2}.
$$

For nonincident links the block is zero. The mixed residual is orthogonal to probes independent of both links, not necessarily separately conditionally centered at either one. It is reflected-null when its full support is positive-time and differentiated links are strictly inside. The same holds for the diagonal residual. These identities include both orders of a mixed pair.

All terms in the bare signed curvature correction therefore reduce in separated physical correlations to explicit staple and plaquette polynomials. For weighted local sums keep their exact placements. As a check, the unweighted whole-torus expectation of Hess H(F,F)-K(F) equals the expectation of

$$
-\frac{720V}{\beta^2}
+\left(-\frac{60}{\beta}+\frac{120}{\beta^2}\right)H
+\frac3\beta\sum_e D_e^2+\frac{12}{\beta}\sum_p d_p^2.
$$

Sum the diagonal and 12 ordered mixed blocks per plaquette, subtract the scalar K expression, use sum_e x_e=4 sum_p u_p and x_e=6-D_e. This is an expectation identity for a whole torus, not a positive-half state.

For an explicit physical insertion let S_n be the spatial plaquette deficit sum at time n and T_n the temporal plaquette deficit sum beginning at n. Let W_n=(beta/3) sum_(e beginning at n)|h_e|^2 over all four positive directions. If n is at least two lattice steps inside the reflecting half, its support lies inside. Each spatial plaquette counts four times, temporal plaquettes beginning at n three times and beginning at n-1 once. Thus

$$
W_n-E W_n\ \equiv\
-\left(4S_n+3T_n+T_{n-1}-E(4S_n+3T_n+T_{n-1})\right).
$$

The two centered insertions have equal reflected vectors up to sign and equal separated two-point functions when their supports are disjoint. Their spectral measures in the stationary physical Hilbert space agree at the same positive-time placements. No claim of nonzero continuum norm, uniform spectral overlap or gap. Temporal terms cannot simply be replaced by spatial plaquettes.

The bare force covariance and signed force correction do not create an independent physical operator channel beyond these local scalar insertions. A score innovation is reflected-null but contributes to smoothing derivatives because the flowed observable depends on the differentiated link. The flowed law is not the initial Gibbs law; these identities cannot be reapplied to flowed forces. Four-dimensional smoothing also mixes Euclidean time and need not define a positive-time observable. A resolved physical bridge requires controlled time support (e.g. spatial slice smoothing) and spectral retention.

## 5. Boundary

The signed initial bias is actual and uniform in dyadic volume, not a fixed-positive-radius result. The normalized derivative correction tends to zero at large beta. The new physical scalar representatives require genuine long-distance correlation estimates. Do not iterate initial identities as a substitute for physical-scale analysis. Next: physically supported resolved scalar observables and a nonlocal spectral estimate, or a signed response at fixed physical radius with a justified bridge. No new ensemble simulation, independent certification, phase correspondence or protected claim promotion.

## 6. Replay and admission

CONTROL 75d26da608e04adea518a785aab23813, output SHA256 b9ff5149fed1fd6321c8ae0b6787ce7e676c45efb19abc624df59a0b06518ead: 384 rational transported mixed contractions, 384 adjoint derivative cancellations, 128 double Laplace traces, dyadic cube dissemination and temporal incidence for sides 4 and 8, 48 conditional diagonal Taylor coefficients, symbolic signed scalar reduction and threshold arithmetic. Analytic proofs above, not independent certification. Source gate passed. Admission base 7693786fe6d92c499c7ec81de84eb4fc85a38472; intervening SCC/NS-only changes do not touch YM dependencies. Final exact candidate replay recorded in admission.
