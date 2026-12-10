# YM-D003 — covariant diffusion and critical curvature control of tangent transport

**Status:** finite-cutoff covariant Hodge comparison with explicit local curvature potential; physical-scale conditional form and force-transport bound. No actual running-ensemble small-energy estimate, signed bulk response, spectral gap or certification.

Base grandchallenge/MATHSOLVE@96364da46b2c9daa960104ef9e507b903176c1cc. Consumes protected #1577 at 9e2c236aef43e65a61711057273d117751957292; one intervening NS-only change, exact readback CONTROL 11fdda5b586748f79d039f6c00b8540e and c53d0a6cb7fd4acfa4ec4b61236724e2. Prior guide #4263 merged 4c5ff7cbffd6579917d598cc13dab6c6ce7b8b91; #4274 submitted. No controller or claim promotion.

## 1. Exact covariant difference geometry

On the four-dimensional periodic lattice of side ell>=4, use unit quaternions and the product unit-sphere metric. Write the link tangent v_i(x) in left logarithmic coordinates, so its velocity is v_i(x) U_i(x), with v_i(x) imaginary. Under gauge changes it transforms by adjoint action at x. Let T_i f(x)=Ad_(U_i(x)) f(x+i), unitary on site color fields, and nabla_i=T_i-I. T_i acts separately on each tangent component. Define

$$
C_{ij}v=\nabla_i v_j-\nabla_j v_i,\qquad D\phi_i=-\nabla_i\phi,\qquad D^*v=-\sum_i\nabla_i^*v_i .
$$

D is the infinitesimal gauge action. Define the covariant gradient energy K(v)=sum_(i,j)||nabla_i v_j||^2, with counting measure and no mesh factors. Let P_ij(x)=U_i(x)U_j(x+i)U_i(x+j)^-1 U_j(x)^-1, delta_p=|P_p-1|=sqrt(2(1-u_p)). Then the exact discrete Hodge expansion, obtained by expanding all squares, is

$$
\sum_{i<j}\|C_{ij}v\|^2+\|D^*v\|^2
=K(v)+2\sum_{i<j}\langle v_i,[T_i,T_j^*]v_j\rangle .
$$

The diagonal terms use ||nabla_i^* v_i||=||nabla_i v_i||. For the cross terms the difference is [nabla_i,nabla_j^*]=[T_i,T_j^*]. At x the two transports in the commutator go from x+i-j to x through two opposite paths around the plaquette based at x-j. Their difference has operator norm at most 2 delta_p: for a unit quaternion q, ||Ad_q-I||<=2|q-1| by telescoping q z q^-1-z, and conjugation/inversion preserve delta. Thus each cross term is bounded in magnitude by 2 delta_p times the sum of squared magnitudes of the two tangent edges involved, namely v_i(x),v_j(x+i-j), both belonging to that plaquette. Consequently the absolute error in the Hodge expansion is at most 2 sum_p delta_p sum_(e in p)|v_e|^2. The commutator vanishes for flat adjoint transport and identically in Abelian adjoint transport.

## 2. Compare with the actual Wilson Hessian

Write H=sum_p (1-u_p)=1/2 sum_p |P_p-1|^2. Along a product geodesic with left velocities v, each factor of P (or its inverse) has derivative norm |v_e| and second derivative norm |v_e|^2; unit quaternion multiplication preserves norms. Put M_p=sum_(e in p)|v_e|. The second derivative norm of P is at most M_p^2, by the product rule. At a plaquette based at x in plane i,j, its left logarithmic derivative is

$$
P'P^{-1}=v_i+T_i v_j-\mathrm{Ad}_{P}(v_j+T_j v_i).
$$

It differs from C_ij v by (I-Ad_P)(v_j+T_j v_i), with norm at most 2 delta_p M_p. Both logarithmic derivative and C_ij v have norm at most M_p. Thus the difference of their squared norms is bounded by 4 delta_p M_p^2. The exact geodesic Hessian of the deficit is |P'|^2+<P-1,P''>. The residual term has magnitude at most delta_p M_p^2. Since M_p^2<=4 sum_(e in p)|v_e|^2, summing gives

$$
\left|\langle v,(\mathrm{Hess}H+DD^*)v\rangle-K(v)\right|
\le 22\sum_p\delta_p\sum_{e\in p}|v_e|^2 .
$$

All norms and operators are gauge covariant or invariant. This is a comparison of the actual Hessian, not an approximate action or a gauge-fixed perturbative Hessian. The constant 22 is deliberately nonsharp. No small curvature, independent links or weak coupling assumed. At a flat connection the error vanishes exactly. For compact Abelian theory there is still a plaquette residual Hessian, although adjoint transport commutators vanish; therefore not every error is specifically non-Abelian. Nor does the bound assert a preferred sign of the curvature correction.

For F=grad H, gauge invariance gives D^*F=0 at every configuration. Along the actual flow the force is its own tangent transport (PR 1577) and d|F|^2/ds=-2 Hess H(F,F). It therefore satisfies the exact two-sided differential estimate

$$
\left|\frac{d}{ds}|F|^2+2K(F)\right|
\le 44\sum_p\delta_p\sum_{e\in p}|F_e|^2 .
$$

At each s, taking expectation under the pushforward of the original Gibbs law is legitimate. In particular this directly controls the signed deviation of force evolution from covariant diffusion by a local force-weighted curvature budget. It is not yet a comparison to free heat trace, because K(F) is a covariant gradient of the actual evolved force and its distribution need not equal that of Maxwell.

## 3. The critical four-dimensional physical-block estimate

Assume k divides ell, k>=2. Partition sites into disjoint cubes B of side k sites. Each tangent edge is assigned to its initial site. Let H_B be the sum of Wilson deficits over the union of plaquettes incident to at least one edge assigned to B, counting each plaquette once. Each plaquette contributes to at most four H_B. Put w(x)=(sum_i |v_i(x)|^2)^1/2, N_B=sum_(x in B) w(x)^2, and K_B=sum_(x,x+j in B),i |T_j v_i(x)-v_i(x)|^2. The scalar reverse triangle inequality gives |w(x+j)-w(x)|^2<=sum_i |T_j v_i(x)-v_i(x)|^2.

There is an absolute C_S, independent of k, such that

$$
\left(\sum_{x\in B}w(x)^4\right)^{1/2}
\le C_S(K_B+k^{-2}N_B).
$$

For completeness reflect the nonnegative scalar values in each face onto a periodic torus of side 2k, using the sequence 0,...,k-1,k-1,...,0 in each coordinate. Each original value occurs 16 times, and the internal edge energy is replicated 16 times (the reflection seam differences are zero). Interpolate by multilinear interpolation in each unit cube. The continuous L4 integral bounds the sum of fourth powers below by an absolute factor, since the interpolant is a nonnegative weighted sum of corner values, each coefficient having a fixed positive fourth-power integral. Jensen bounds its L2 integral above by the site sum of squares, and the L2 derivative integrals above by the edge energy by the same convexity on the transverse coordinates. Apply the standard four-dimensional periodic Sobolev inequality ||f||_4^2<=C(||grad f||_2^2+(2k)^-2||f||_2^2), obtained by rescaling the unit-torus Sobolev embedding H^1 into L^4. Divide out the reflection multiplicity, absorbing fixed factors in C_S. This proves the stated inequality also for k=2.

At x define W(x)=22 sum_(i,p incident to (x,i)) delta_p, with at most 24 terms. The squared L2 norm on B is at most 22^2 times 24 times 4 times 2H_B, since delta_p^2=2d_p and a plaquette touches at most four assigned links. The error in section 2 is at most sum_x W(x)w(x)^2. Cauchy-Schwarz and the block inequality therefore give the ALL-CONFIGURATION local form bound, with C_*=22 sqrt(192) C_S:

$$
\left|\langle v,(\mathrm{Hess}H+DD^*)v\rangle-K(v)\right|
\le C_*\sum_B \sqrt{H_B}(K_B+k^{-2}N_B).
$$

This is stronger in scope than assuming pointwise small plaquette curvature: a few large plaquettes or a whole correlated region can contribute, but its cost is the critical block L2 curvature norm. The bound uses ordinary Wilson deficits, not a proposed renormalized scalar action. No independence or distribution of H_B assumed. The exponent is critical in four dimensions: for smooth curvature the sum of plaquette deficits over a physical block scales as its integral of |F_curv|^2. No positive power of the mesh multiplies the right side.

If H_B<=h for every block, write theta=C_* sqrt(h). Since sum_B K_B<=K(v), for theta<1,

$$
\langle v,(\mathrm{Hess}H+DD^*)v\rangle
\ge (1-\theta)K(v)-\theta k^{-2}\|v\|^2 .
$$

In physical units, divide the form by a^2. At L=ka fixed, the negative part is bounded by theta/L^2 times the norm squared, independently of the lattice mesh and volume. No positive lower spectral bound on K(v) is assumed. This is a critical small-local-curvature stability bound, not a mass term. In particular flat Maxwell has theta=0 but may have arbitrarily soft modes. The block threshold is sufficient, not necessary; nothing proves that it is typical in the flowed Wilson law.

## 4. Gauge-damped tangent evolution without changing physical derivatives

Along the actual Wilson flow let D_s denote the infinitesimal gauge action at U_s. The linearized covariant tangent equation is nabla_s v=-Hess H(U_s)v. Gauge equivariance gives J_s D_0 phi=D_s phi for every time-independent vertex field phi. Differentiating in s gives nabla_s(D_s phi)=-Hess H(U_s)D_s phi. Therefore the damped equation

$$
\nabla_s v=-(\mathrm{Hess}H(U_s)+D_sD_s^*)v
$$

has solution of the form v_s=J_s v_0+D_s phi_s, with phi_0=0 and phi'_s=-D_s^*v_s. This follows by the displayed derivative rule and uniqueness of the finite-dimensional linear ODE; there is no need for D_s to be injective, or to choose a gauge slice. For any differentiable invariant observable O, dO_(U_s)(D_s phi_s)=0, so the damped evolution yields exactly the same derivative d(O composed with Phi_s)_U(v_0) as J_s. It need not yield the same full tangent norm. In particular the actual force itself solves the damped equation because D_s^*F(U_s)=0 identically.

On any interval [s1,s2] where all H_B(U_s)<=h with theta<1, the form estimate gives, for every damped tangent vector,

$$
\frac{d}{ds}\|v_s\|^2+2(1-\theta)K(v_s)
\le 2\theta k^{-2}\|v_s\|^2 .
$$

Multiplication by exp[-2 theta(s-s1)/k^2] and integration bounds the damped tangent norm by exp[theta(s2-s1)/k^2] times the initial norm, and the correspondingly weighted gradient integral by the initial squared norm divided by 2(1-theta). In physical units with s2-s1=(t2-t1)/a^2 and L=ka this amplification bound is exp[theta(t2-t1)/L^2], independent of the cutoff. The conclusion applies to all invariant observable derivatives along paths in the stated sector; it is not a bound on the full equilibrium expectation of those derivatives. This advances the physical-length scaling of the tangent comparison without claiming a continuum flow or gap.

## 5. A signed non-Abelian discriminator at fixed physical scale

Take constant links U_1=cos(theta_1)+e_1 sin(theta_1), U_2=cos(theta_2)+e_2 sin(theta_2), U_3=U_4=1, with perpendicular quaternion axes. This is an actual Wilson configuration. The action on this two-angle subspace is H=2V sin^2(theta_1) sin^2(theta_2). At equal angles theta, put z=sin^2(theta). A homogeneous angle variation v with components c_1 e_1,c_2 e_2 is horizontal because each component is fixed by transport in its own direction. The subspace is totally geodesic (products of fixed great circles), so the restricted Hessian divided by V is the matrix with diagonal 4z(1-2z) and off-diagonal 8z(1-z), by differentiating the exact action. The covariant gradient energy divided by V is 4z(c_1^2+c_2^2). The symmetric and antisymmetric angle modes therefore have respective Hessian Rayleigh quotients

$$
\lambda_+=12z-16z^2,\qquad \lambda_-=-4z .
$$

These are Rayleigh quotients of the full gauge-damped Hessian on the specified vectors; no assertion of its full spectrum. For 0<z<1/2, the positive mode's Hessian exceeds its diffusion Rayleigh quotient, whereas the antisymmetric mode has negative Hessian and difference -8z from diffusion. Taking theta=a A with fixed A>0 and dividing the quotients by a^2 gives limits 12A^2 and -4A^2, respectively, while diffusion gives 4A^2 for both. This is genuine fixed-physical-scale sign indefiniteness, including for horizontal variations of a smooth noncommuting connection, not a large bare-curvature artifact. It vanishes for the corresponding commuting constant connections. Even at arbitrarily small block curvature energy (choose LA small), the sign cannot be obtained from the magnitude estimate alone.

The force at equal angles lies in the symmetric mode: opposing staples cancel transverse components and the remaining force is the great-circle angle derivative of H divided by the angle metric. The two identity directions have zero force. Thus theta'=-4 sin^3(theta) cos(theta), and for 0<z<1/2 its force dissipation is strictly faster than its own covariant diffusion would predict. This is a pointwise comparison to covariant diffusion, not to the free ensemble heat trace. Both sign phenomena persist on open sets by continuity (for the negative direction use the gauge-damped form; horizontality outside the homogeneous family is not asserted). Such sets have positive finite Wilson Gibbs measure at finite beta, but no uniform probability estimate. Non-Abelian curvature can create either sign even in this simple smooth sector. A mechanism for slowing the quantum ensemble response must therefore be selective in the joint orientation of curvature and force. It cannot follow merely from the existence of noncommutative geometry or a pointwise universal slowing inequality.

## 6. Actual ensemble balance, with no uniform smallness assumption

Let Q(s)=E_beta |F(U_s)|^2, as in #1577. Taking expectation in the all-field local estimate and integrating gives

$$
\left|Q(s_2)-Q(s_1)+2\int_{s_1}^{s_2} E_\beta K(F(U_s))\,ds\right|
\le 2 C_*\int_{s_1}^{s_2} E_\beta\sum_B\sqrt{H_B(U_s)}
(K_B(F(U_s))+k^{-2}N_B(F(U_s)))\,ds .
$$

This compares to covariant diffusion, not to a free Gaussian expectation. It provides a local energy-weighted route that avoids a maximum over all blocks. More explicitly for a threshold h, the contribution on H_B<=h is at most sqrt(h) times the unweighted sums; the complementary part is the actual expectation of the same force-weighted quantity on H_B>h. A small probability of bad blocks is insufficient for the latter bound, because the force or its gradient can concentrate there. One needs control of this joint quantity at fixed physical smoothing times. The unsigned bound cannot determine whether the correction slows or accelerates diffusion; the exact commutator and plaquette Hessian residual in sections 1 and 2 retain the sign for further analysis. Even if the bad-block charge vanishes, a comparison of actual covariant force diffusion to the free heat trace and a physical transfer-energy bridge remain necessary.

The new form bound exhibits the curvature scale relevant to tangent evolution and proves a mesh-independent amplification estimate on a precise sector. It does not establish that the quantum ensemble occupies that sector, nor a positive bulk response or a mass gap. The research target is to acquire an actual estimate of the local force-weighted curvature budget at physical scales, retaining the signed commutator contribution. If only conditional stability is obtainable, do not present it as discovery of an infrared mass-generating mechanism.

## 7. Verification and trust boundary

Analytic derivations above use the actual finite Wilson geometry and standard four-dimensional scalar Sobolev embedding. Regression CONTROL 91a50daa41454ae58bcb5cf27652ed4a, output SHA256 1a4061d8de3227abc22ad7c46ab11e4d4b580d0abe55cb249bafc43fc3dba688: 128 exact rational oriented plaquette differential and residual comparisons, nine floating full-lattice Hodge and gauge-damped Hessian checks (three periodic sizes, pure gauge/random/near-identity), and symbolic homogeneous horizontal mode signs. Source gate passed. The numeric checks are not a proof of the form bound, the actual Gibbs-sector probability, or the continuum limit. No new ensemble simulation. Independent verification remains required.

Next decisive target: the signed force-curvature correlation on the actual flowed Wilson law, at fixed physical time, rather than an assumption that curvature slows diffusion. Need an actual force-weighted local curvature estimate and a signed orientation or transport comparison; no inference from small probability alone. Even that response does not itself imply physical Hamiltonian coercivity. The mathematical boundary is the lack of actual renormalized collective response control. No controller or certificate change.
