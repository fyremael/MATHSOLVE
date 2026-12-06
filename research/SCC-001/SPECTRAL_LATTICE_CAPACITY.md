# SCC-001: spectral lattice capacity at constant error

Status: author-derived exploratory mathematics and exact finite regression, not independent adjudication, Lean certification, or novelty assessment. Continues [collective correlation demand](COLLECTIVE_CORRELATION_DEMAND.md), [ordered feedback capacity](ORDERED_FEEDBACK_CAPACITY.md), and [common feedback rank](COMMON_FEEDBACK_RANK.md). Research base 1ee08beee1fd3cd533fbcd6a5951c8fa9826f2a2. Boolean functions, free affine operations, charged ANDs, arbitrary nonlinear reuse. Removes the exponentially slack-dependent error amplification in the predecessor gate-budget transfer. It does not establish superlinear complexity or a SAT separation.

## 1. A stronger observable with the same lifted capacity

Let F be an actual t-AND circuit on r input bits, with common flag matrix D of rank kappa. Write W_F for the normalized real Walsh coefficients of (-1)^F and Z_F=2^t W_F, an integer vector by the exact common lifted recursion of COMMON_FEEDBACK_RANK.md. For each s>=0 define R_s={a: Z_F(a) is not divisible by 2^(s+1)} and let P_s be the projected support of every surviving lifted summand with at most s inactive gates. Include the affine frequency shift in the projection. The integer lifted summands are signed powers 2^i for i inactive gates, and all those with i>s are divisible by 2^(s+1). Thus

$$
\{a:\text{bit }s\text{ of } Z_F(a)=1\}\subseteq R_s\subseteq P_s.
$$

This holds for negative integers using residues modulo 2^(s+1), for arbitrary projected collisions, and even when contributions cancel. In particular the counting argument in ORDERED_FEEDBACK_CAPACITY.md, equation (A), bounds the larger residue support itself, without needing any estimate on carries. With the actual row information set R and selected-column profile p from that note, write C_(R,p)(s) for the truncated sum of coefficients of product_(j in R)(1+2^(p_j-2)X). Then

$$
\frac{|R_s|}{2^r}\le\frac{|P_s|}{2^r}\le\min(1,2^{2t-r-\kappa} C_{R,p}(s)).
$$

For any real 0<x<=1, profile elimination from that note gives

$$
\frac{|R_s|}{2^r}\le\min(1,2^{2t-r}x^{-s} B(x)^\kappa),
\qquad B(x)=\frac{\sqrt{(1+x/4)(1+x)}}{2}.
$$

This capacity is identical to the previous bit-density upper bound, but applies to a larger observable. No new independence hypothesis, coordinate projection rank condition, or separately optimized representation is introduced.

## 2. Lattice energy transports without slack amplification

Let f be any Boolean target, E=Pr[f!=F] uniform, and fix a nonnegative integer gamma<=t. Set s=t-gamma and L=2^(1-gamma). If a is outside R_s, then W_F(a) belongs to the lattice L Z. Consequently

$$
\sum_{a\notin R_s}\mathrm{dist}(W_f(a),L\mathbb Z)^2\le \sum_a (W_f(a)-W_F(a))^2=4E.
$$

The last equality is normalized Walsh Parseval applied to the difference of the two sign functions. This is a target-dependent quantization-energy bound for arbitrary f, not requiring f to have all coefficients on a prescribed lattice. In particular let O_gamma={a: W_f(a) is an odd integer multiple of 2^(-gamma)} and rho=|O_gamma|/2^r. Every point of O_gamma outside R_s contributes at least 2^(-2gamma) to the energy. Thus

$$
\boxed{\frac{|R_s|}{2^r}\ge \rho-4E\,2^{2\gamma-r}}.
$$

Compare the old individual-bit estimate rho-4E 2^(2t-r): the new estimate has removed the entire factor 4^s. It follows because zero residue means distance to a lattice with spacing 2^(1-gamma), whereas a zero bit s need not put the approximant anywhere near that lattice. The predecessor bit estimate is not invalidated; it concerns a different, smaller observable. Combine this lower bound with the upper bound of section 1 on the same F, same t, same kappa. It is valid even if the target degree is destroyed by a small perturbation.

For a bent target on r=2m bits, take gamma=m and rho=1. Then |R_s|/2^(2m)>=1-4E. In fact no assumption of global bentness of F is required. For t<m all F coefficients are integer multiples of 2^(-t), a sublattice of 2^(1-m) Z; every coefficient of the bent target is at distance at least 2^(-m), so E>=1/4. For t>=m the new estimate is positive for E<1/4 at arbitrary slack s. This removes the exponential loss in the spectral transfer, not the eventual vacuity of the capacity bound as t grows far beyond linear scale.

An exact calibration distinguishes the observables dramatically. Take f(x,y)=x dot y on 2m inputs, m>=2, and flip its value at the zero vector to obtain F. The target Walsh coefficients are all +/-2^(-m). Since the changed point has f=0, every W_F(a)=W_f(a)-2^(1-2m). Compute F with t=3m-1 gates (m dot products, 2m-1 products for the all-zero indicator). At s=t-m, the bit-s density of Z_F is zero, but its nonzero residue density modulo 2^(s+1) is one: both signs of 2^s minus the positive decrement 2^(t+1-2m), strictly less than 2^s, have residue in [1,2^s-1]. Here E=2^(-2m). This is an actual circuit fixture, not merely an arbitrary perturbed coefficient vector; it does not claim this is a minimum circuit. Thus a small error can erase the bit observable while leaving lattice separation intact.

## 3. Constant-error growing gate exclusion

Use the explicit bent cubic family from COLLECTIVE_CORRELATION_DEMAND.md:

$$
f(x,y)=x\cdot y+\sum_{i=1}^{b} y_{3i-2}y_{3i-1}y_{3i},\qquad x,y\in\mathbb F_2^m,\quad m\ge3b.
$$

Its normalized Walsh magnitudes are all 2^(-m), as summing first over x proves. The collective correlation theorem for degree d=3 yields

$$
1-2E\le 2^{\kappa-c_3 b},\qquad c_3=\frac{\log_2(32/11)}{8}>\frac{3}{16}
$$

for E<=1/8. The strict comparison follows from (32/11)^2>8. Thus kappa>3b/16-1, since log2(1-2E)>=log2(3/4)>-1. At t=m+s and x=1/2 the ordered spectral capacity gives

$$
1-4E\le \frac{|R_s|}{2^{2m}}\le 8^s\left(\frac{\sqrt{27}}{8}\right)^\kappa.
$$

Write lambda=log2(8/sqrt(27))>3/5, using 64^4>27^5. Assume b>=27 and s=floor(3b/80)-1>=0. Then the logarithm of the right side is strictly less than 3s-(3/5)(3b/16-1)<=-12/5, while the left side is >=1/2. Contradiction. Padding smaller circuits by zero products is allowed and preserves the output; the proof applies to the padded exact history. Therefore if C_times^(E) denotes the minimum number of ANDs in an approximant of uniform error at most E, then

$$
\boxed{C_{\times}^{(1/8)}(f)\ge m+\left\lfloor\frac{3b}{80}\right\rfloor,\qquad m\ge3b,\quad b\ge27.}
$$

At m=3b this is m+floor(m/80), a growing linear additive improvement over the flat-spectrum gate floor at a fixed 12.5 percent error. The preceding exact result is m+floor(3b/80)+1; the new robust bound is within one unit of that particular proved exact bound, not necessarily within one unit of actual exact complexity. A direct exact construction uses m+2b products. The general explicit inequality at E<1/4 is 3s>=lambda*kappa+log2(1-4E), with kappa>=max(0,ceil(c_3 b+log2(1-2E))). It provides other choices of constants without rounding prematurely. We do not assert optimal constants, a constant-error separation for every Boolean target, or a comparison against all known results.

## 4. Robust common-gauge differential demand

A concurrent protected contribution, [common-gauge residues](COMMON_GAUGE_RESIDUE.md), merge 57dc4031b435f6e504900832efafafd66ca0229f, constructs a single quadratic gauge Q_0 and nested period spaces T_j for the scaled residues. Its construction requires a surjective operand frequency projection M. For an approximant to a bent target with E<1/8 this is automatic: by section 2 the residue density is >1/2, whereas all spectral support is contained in one affine translate of im M. A proper image has density at most 1/2. With r=2m, t=m+s, the gauge theorem at cutoff j=s+1 supplies a common period space T with

    codim T <= (2s+3) kappa + 4s+2.

This uses dim ker M=2s, e<=kappa and |I_j|<=j(kappa+1), so it is valid for the actual approximant. Write Fstar for the Boolean dual sign of the BENT TARGET, and A=2^(-m). After gauging both target and approximant, the target spectrum has signs (-1)^(Fstar+Q_0) and magnitude A; the approximant spectrum has congruent values modulo 4A at a and a+h for each h in T. If those target signs differ, their difference is +/-2A. The difference of the corresponding two gauged errors has magnitude at least 2A, since the approximant difference is a multiple of 4A. The sum of their squared errors is at least 2A^2 by the elementary two-term square inequality. For h!=0 the frequency cube partitions into pairs {a,a+h}. Counting crossing pairs, using 2^r A^2=1 and Parseval, proves

$$
\Pr_a[\Delta_h(F^\star+Q_0)(a)=1]\le4E,\qquad h\in T.
$$

The case h=0 is immediate. Quadratic Q_0 has affine derivatives, hence each h in T has target dual derivative within distance 4E of some affine polynomial. This is a target-conditioned simultaneous differential requirement, not a statement that all such individually admissible directions form a subspace. The bound avoids the extra factor of two from first rounding each spectral entry separately. It is invariant under the affine frequency shifts and constant sign of the actual lift.

For the bent cubic family, the dual is a dot b plus the same disjoint cubic blocks in a. Every direction with a nonzero component on an active cubic block has nonzero quadratic leading derivative. Any nonzero quadratic leading form has polar rank at least two; the absolute bias after adding any affine correction is at most 1/2. To see the latter, square the sign average and average the first differences: only radical directions can give a nonzero inner average, so the squared bias is at most 2^(-polar rank). Hence the affine approximation distance is at least 1/4. For E<1/16 all h in T must lie in the affine-derivative subspace of the target dual, giving

    3b <= (2s+3) kappa + 4s+2.

The ordered capacity and E<1/16 imply 3s-lambda*kappa >= log2(1-4E)>-1, so kappa<5s+5/3. This proves a robust square-root slack obstruction for these dual signs. It is weaker numerically than section 3 on this family for large b, but transports the independent common-period constraint to approximate implementations and applies whenever another bent dual has a certified differential distance. It is not a cumulative state potential; the prior common-gauge reuse obstruction remains in force.

## 5. What survives at large resource budgets

The lattice-energy observable corrects an artificial loss due to digit transport, and the collective demand tolerates constant error. The resulting count still loses force at sufficiently large linear slack: for t>=r, every profile-eliminated bound at 0<x<=1 is at least 2^(t-r) before capping at one, since B(x)>=1/2, x^(-s)>=1 and kappa<=t. More generally for every target eta_d(f)>=2^(-r/2) when d>=2, because linear characters occur among the allowed corrections and normalized Parseval gives a coefficient of magnitude >=2^(-r/2). Hence even an exact value of the scalar correlation demand -log2 eta_d(f) cannot exceed r/2. This is a ceiling on this demand estimator, not a bound on actual feedback rank or on all continuation invariants. The next necessary ingredient for superlinear demand is a collection of target-conditioned tests with joint acquisition capacity, rather than larger scalar correlation or more precise rounding of spectral coefficients. The present result resolves the exponential error-loss obstruction, not that larger problem.

## 6. Exact finite evidence

Run python3 research/SCC-001/spectral_lattice_replay.py (standard library, seed 202612061). Actual projected circuits use an independently evaluated Boolean history and exact Walsh transform, independently compared against signed lifted frequency sums, including dependent input maps and affine frequency shifts. Checks 384 projected histories (150 rank-deficient projections), 5,952 ordered support comparisons using forward and reverse column bases, 2,976 lattice-energy and 2,976 odd-density transfers on both perturbed and unrelated targets, 35 positive margins, 1,148 strict residue-vs-bit fixtures. Five explicit bent one-point perturbations (m=2..6) have bit density zero and residue density one. Checks 1,474 exact rational constant-error budget exclusions for b=27..1500. Additional exact common-gauge fixtures compare the quadratic dot-product approximant with the bent cubic targets, using a common quadratic gauge, 211,032 paired comparisons, 270 direction tests, 240 nonaffine derivative witnesses and ten sharp synthetic lattice-pair instances. Seeds 202612061 and 202612062. PASS capture 783040d9fcea4bfcb93cabe6fbd8ff77; SHA-256 a4acfc629138701a7df12f38529e13e90ff44c016be5cf7d7b3f5ff1f82633e2. Finite tests support but do not replace the general proof or constitute independent mathematical adjudication.

Boundary: LOW_PACKET_RESIDUE_SUPPORT__SLACK_FREE_LATTICE_ENERGY_TRANSPORT__CONSTANT_ERROR_LINEAR_GATE_EXCLUSION__ROBUST_COMMON_GAUGE_DIFFERENTIAL_DEMAND__SCALAR_CORRELATION_DEMAND_CEILING__JOINT_SUPERLINEAR_ACQUISITION_OPEN.
