# YM-D003-MRS-R002-R2P1-C4 — anisotropic marked moments and asymmetric transport

| Field | Result |
|---|---|
| Result status | Proved conditional mixed-slice moment bound, sharp envelope obstruction, finite-window estimate and asymmetric transport extension |
| Conditional on | Prior rectangular small-field envelope; coarse normalized insertion; retained vertical weight on the coarse temporal label; specified local activity normalization and no unaccounted graph multiplicities; actual coupling-window and Jacobian comparison hypotheses stated below |
| Strongest supported claim | A single vertical reserve does not pay for an isotropic temporal second moment. The source's finite anisotropic window can nevertheless give summable asymmetric mass feedback, if the marked graph and coupling-transfer bounds hold. Complete unrestricted free-slice recombination eliminates the artificial temporal slicing loss exactly. |
| Not claimed | Actual full MRS marked graph estimate, actual source-normalized Jacobian or nonlinear admissible flow, C4/C5 closure, continuum construction or physical mass gap |
| Support-route class | Negative result for the envelope-only argument, conditional analytic estimate, supporting exact finite verification |
| Foundation | Classical integration and finite-dimensional real normed linear algebra; constructive measure/source chart and actual marked activity bounds deferred |
| Certification | Provisional native research, not independent certification |
| First executable step | Determine whether the mass-marked two-point local activities of MRS V.D/E can be recombined before localization, or retain a separately charged large-field ancestor reserve; verify the residual weights in the actual forest grammar. |

Exact Solve base 0352f46d88b2a6e82b0e6fda71df26140ec075bb. Consumes C2-HV and C3-B/C, C4 mixed mark PR 1408, reverse reference response PR 1425 (007ee10e4ecfcf8a1abafd75f06145ade1ed7c67), weighted transport PR 1426 (5b12582fbb3735798380a019d63847a66107173b). Forge source authorities 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45.

## 1. Object and source-specific obstruction

The artificial mass dial in the regulated Yang–Mills action affects the running kinetic coefficients. Momentum Taylor derivatives of a two-point activity measure its position-space moments. A long thin temporal slice can enlarge a second time moment even if its unweighted activity is small. The mathematical question is whether the existing scale reserve pays for that enlargement, and if not, what weaker bound is enough for tuning.

Source reinspection: Magnen, Rivasseau and Sénéor (MRS), CMP 155 (1993), 325–383, DOI 10.1007/BF02097397, [author-uploaded text](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff), II.A effective coupling ansatz, II.B pp. 334–335 and (II.21a-b), V.D/E pp. 364–366, VII pp. 374–375. Section II.B gives a lower temporal index N_i by taking the integer part of i minus |log(lambda*)|/log M, and upper label i+1; the lowest temporal cutoff includes zero temporal momentum. Use ell_i in (0,1) for the coupling parameter in this index rule; the HTML superscript is imperfectly rendered, so the exact identification of ell_i with the running canonical g_i is a separate source-normalization check. For integer i the window gives max(i-alpha,0) <= ceil(log_M(1/ell_i)), with an additional fixed constant harmless if endpoint/index conventions change. V.D retains temporal slicing near large-field ancestors at the same i; otherwise the small-field boxes can be isotropic. VII uses a simplified small-field kernel for power counting and supplies a factor M^(-(i-alpha)) in the vertical graph sum. It also spends coupling factors on box multiplicities. Do not assign that suppression to each propagator independently or assume all coupling factors remain available after a graph sum. The source rendering is HTML, not a byte-locked PDF.

C3-B/C supplies natural dimensionless moments and remainder estimates; this tranche identifies the separate cost of comparing the temporal second derivative to the isotropic normalization at scale i. It does not invalidate a natural-coordinate bound by itself. Nor does a full tensor projection automatically restore rotational symmetry in a single anisotropic slice.

## 2. Mixed mass mark: exact moment prices

Use the prior envelope with exponent q>5 (sufficient for spatial and temporal second moments):
$$
D_{i,\alpha}(x)=(1+M^\alpha |x_0|)^{-q}(1+M^i|\mathbf x|)^{-q},\qquad
\|C_{i,\alpha}(x,y)\|\le K_0 M^{i+\alpha}D_{i,\alpha}(x-y).
$$
For j=(i,alpha), k=(l,beta), let s=min(i,l), t=max(i,l), gamma=min(alpha,beta), and d=t-s. For a bounded multiplication mark h=M^(2s) delta_m, the mixed convolution lemma gives
$$
\|(C_j h C_k)(x,y)\|\le C|\delta_m| M^{-2d} M^{s+\gamma}D_{s,\gamma}(x-y).
$$
Here |delta_m| denotes its sup norm. For time/space moment orders u,v>=0 with q>max(u+1,v+3), integrate the RHS against |x_0-y_0|^u |x_sp-y_sp|^v. The change of variables X_0=M^gamma(x_0-y_0), X_sp=M^s(x_sp-y_sp) gives the bound
$$
C_{uv}|\delta_m|M^{-2d}M^{-2s}M^{-u\gamma-vs}.
$$
The unmarked unit physical mass derivative instead has an additional M^(-2s), since h=1. Thus relative to the natural spatial scale s, the normalized temporal moment of order u costs M^(u n), n=s-gamma, while the spatial moment does not. The inequality is on the marked kernel, not an entire 1PI activity; multiplying by a moment of an external separation requires a graph path estimate.

Sharpness of the price under envelope-only hypotheses: choose scalar positive rectangular kernels constant on |x_0|<=M^-alpha, each |x_a|<=M^-i, zero outside, with amplitude a fixed sufficiently small multiple of M^(i+alpha). They obey the same envelope. At i=l and with a constant positive mark the convolution normalized by its total mass has second time moment (M^(-2alpha)+M^(-2beta))/3; its second moment in any one spatial coordinate is 2M^(-2i)/3, by addition of variances of independent centered uniform distributions. The ratio lies between M^(2n)/2 and M^(2n). This proves no uniformly better temporal/space ratio follows from the rectangular bounds alone, even for a mixed mass mark. Positive scalar rectangles are not MRS Fourier propagators or a lower bound on a signed gauge graph.


## 3. One vertical reserve, finite window, and the coupling cost

Assume the actual marked local contribution can be majorized by the earlier coarse-normalized pair bound with one retained graph factor M^(-n) (on the coarsest temporal leg), and no other scale/box multiplicity beyond that accounted for in the mixed-label lemma. For a fixed s,d,n the number of ordered pairs is at most 2(2n+d+1) in the convention alpha<=i,beta<=l. Allowing upper label i+1 only increases the count by a fixed additive constant, and n<0 is bounded below by -1 and harmless. Sum d>=0 using M^(-2d). The total weight for a normalized time moment of order u is bounded by
$$
C_M\sum_{n=0}^{N}(n+1)M^{(u-1)n}.
$$
In particular, u=0 gives a bounded geometric sum; u=1 grows as (N+1)^2; u=2 is bounded above by C_M(N+1)M^N. The u=2 majorant is not bounded as N grows without restriction. A single retained reserve cannot establish a coupling-independent second-moment estimate. With total vertical exponent beta, u=2 would instead be uniformly summable for beta>2; beta=2 leaves polynomial multiplicity. Two powers are not sufficient for an infinite label sum.

Use the actual finite-window form of II.B. For fixed output s, the lower temporal label might come from either the coarse or fine spatial slice; a uniform bound on their two window parameters, or a comparison retaining the M^(-2d) sum, is required. In the simple same-spatial-index case N<=ceil(log_M(1/ell_s)), and in a mixed-index pair with comparable ell_l and ell_s the same bound holds up to an additive constant. More generally, if ell_l^(-1)<=K ell_s^(-1)(1+d)^p, then the moment sum for each d has bound C ell_s^(-1)(1+log(1/ell_s)+log(1+d))(1+d)^(p+1); the M^(-2d) sum absorbs these polynomial/logarithmic factors, so the same ell_s^(-1)(1+log(1/ell_s)) bound follows. To see this, the fine index l>=s implies s-beta <= l-beta <= ceil(log_M(1/ell_l)), hence n<=max of the two widths. No comparison of a bare coupling to the actual local one is asserted. The source's moving width must not be replaced by a fixed constant uniform in coupling.

For the actual dimensionless local two-point activity, suppose the unweighted marked local mass-to-marginal increment (per unit dimensionless mass) has the reference coupling factor O(g_s^2) and admits the normalized pair/graph moment majorant above, including the external separation in the Taylor projection. This is a missing graph estimate, not implied by the single-kernel L1 calculation. Then the time-quadratic derivative is bounded by
$$
C g_s^2\,\ell_s^{-1}(1+|\log\ell_s|).
$$
The spatial second moment retains O(g_s^2). For ell_s comparable to g_s this becomes O(g_s(1+|\log g_s|)), weaker than the symmetric O(g_s^2) target, but still tending to zero. For ell_s comparable to g_s^p the bound has order g_s^(2-p)(1+|\log g_s|). Quartic and cubic channels must retain their own bounds (a single derivative costs at most a squared-log width in this restricted moment model); the total reverse weighted column is not proved by this two-point computation. Full Taylor projection and fixed bounded extraction of coefficients are additional hypotheses. If further factors are charged for the mark or if scale mixing loses coarse normalization, the displayed order need not hold.

## 4. Exact free-slice recombination

On a full unrestricted ordinary small-field shell with fixed cutoff partition sum_alpha chi_(i,alpha)(p)=chi_i(p), write G_(i,alpha)(p)=chi_(i,alpha)(p) Q(p)^(-1). At fixed Q_t=Q+tK and fixed multipliers, sum_alpha partial_t G_(i,alpha) = -chi_i Q^(-1)KQ^(-1). Alternatively if the mass is introduced in the inverse of the supported block covariance G_i, its derivative at zero is -G_i K G_i = -sum_(alpha,beta) G_(i,alpha) K G_(i,beta). The two formulas represent different cutoff conventions and must not be equated unless justified. In either convention the complete label sums collapse to isotropic shell multipliers if chi_i and Q are isotropic in the appropriate tensor sense. For any fixed finite free graph, independent full label sums commute with multiplication, integration and local Taylor differentiation under smooth compact support. All derivatives of the artificial temporal partitions cancel in the recombined sum; the ordinary smooth-shell estimate of PR 1425 then applies. For an explicit mark in the block inverse, diagonal-only alpha=beta misses cross terms when the cutoffs overlap: (sum chi)^2 differs from sum chi^2. This is exact and does not use an absolute-value sum over labels.

Source V.D says the low-leg renormalization objects are decoupled terms of the vertical Taylor interpolation; however, that fact is not by itself proof that all temporal labels have a common unrestricted domain, weights and background. Translated cutoffs, ancestor-dependent domains, hard-core constraints before Mayer, variable Gaussian reference, determinant factors and forest marks can obstruct the recombination. Do not differentiate a changing partition as if it were fixed. The exact next source-specific check is whether the local two-point coefficient admits such recombination after the actual vertical/Mayer operations, or whether a residual term still carries the ancestor localization. For the latter, a separately available large-field factor exp(-c ell^(-delta)), c,delta>0, would pay a fixed polynomial/logarithmic loss: ell^(-a)(1+|log ell|)^b exp(-c ell^(-delta)/2) has finite sup over 0<ell<=1, leaving exp(-c ell^(-delta)/2). This is only a conditional budget allocation, not evidence of a spare factor on every marked local activity. A single mark may be charged once to its designated ancestor, not repeatedly spent on all links.


## 5. Asymmetric transport: the weaker estimate can suffice

The previous transport theorem used one weight for both off-diagonal blocks. The invariant-slope proof works with different weights. Along a given finite admissible path assume a scalar mass block A_i>=lambda>1, a marginal block ||D_i||<=d, a forward row ||B_i||<=b epsilon_i and reverse column ||C_i||<=c eta_i, where epsilon_i,eta_i>0. Here the row maps marginal variation to mass variation. Use eta_i/eta_(i+1)<=R, eta_i<=eta_*, epsilon_i<=epsilon_*, and H=sup_i epsilon_i eta_i. Suppose

$$
\lambda_*=\lambda-bLH>1,\qquad R(c+dL)\le L\lambda_*,\qquad bLH/\lambda\le 1/2
$$

for some L>0. Sufficient choices are available for small H when Rd<lambda, as in PR 1426. Starting r_0=0, define h_i=A_i+B_i r_i and r_(i+1)=(C_i+D_i r_i)/h_i. Induction gives h_i>=lambda_* and ||r_i||<=L eta_i. Hence

$$
\left|h_i/A_i-1\right|\le (bL/\lambda)\epsilon_i\eta_i.
$$

Let S_N=sum_(i<N) epsilon_i eta_i. For initial x_0=1,y_0=0 the normalized mass derivative satisfies

$$
\exp(-2bLS_N/\lambda)\le
\frac{x_N}{\prod_{i<N}A_i}
\le\exp(2bLS_N/\lambda).
$$

Proof: x_N=product h_i by exact invariant-direction recursion, and |log(1+v)|<=2|v| for |v|<=1/2. Thus square summability of one common weight is not necessary: summability of their product suffices. In the triangular coordinates w_i=y_i-r_i x_i the marginal block E_i=D_i-r_(i+1)B_i differs from D_i by at most b(c+dL)epsilon_i eta_i/lambda_* (use the numerator estimate with eta_i directly). If the D reference products are uniformly bounded by K>=1, variation of constants and the same discrete Gronwall argument as PR 1426 give a uniform E product bound K exp(K b(c+dL) S_N/lambda_*). The mixed-boundary inverse and nonlinear root interface of PR 1426 then apply with eta_* in the slope bound and epsilon_* in the backward mass sum. The nonlinear interval and path-independent normalization remain independent prerequisites.

In particular, if the forward weighted row retains O(g_i^2), and all reverse components satisfy the weakened O(g_i(1+|log g_i|)) estimate, take epsilon_i=g_i^2 and eta_i=g_i(1+|log g_i|) for small positive g_i. The feedback is O(g_i^3(1+|log g_i|)), not necessarily O(g_i^4). If g_i<=C/(i+i0)^(1/2), this is summable uniformly in terminal depth (for small g the function g^3(1+|log g|) is increasing, so substitute the upper bound and use integral comparison). The sum tends to zero as i0 grows at fixed C. For eta_i/eta_(i+1), assume a bounded sufficiently slow adjacent coupling ratio in the actual scale orientation; the asymptotic upper bound alone does not imply it. More generally for ell_i comparable to g_i^p with 0<=p<2 the bound g_i^(4-p)(1+|log g_i|) is summable for the same running-coupling upper bound. At p=2 this majorant no longer yields summability and the reverse weight need not be small. These are sufficient orders, not lower bounds on actual response. No physical mass positivity or zero-mass bracket follows.

This relaxes the earlier target: the single vertical reserve and the finite window need not be improved to recover O(g^4) feedback if an asymmetric block estimate with a summable product can actually be proved. It does not dispose of anisotropic graph counting, other derivative marks or stability of the marginal reference products.

## 6. Trust quartet and debt register

D003 -> MRS-R002 -> MT1-A1 -> C4-MARK (anisotropic moment price) -> C4-FLOW (asymmetric transport). Consumes C2 vertical reserve, C3 natural moments, mixed-kernel estimate and PR 1426. Does not change the C3 controller or promote C4.

**Proved:** conditional mixed-kernel moment scaling and sharp envelope ratio; finite-window sums, exact unrestricted free partition recombination, asymmetric invariant slope/product theorem. **Checked:** 498 exact label/moment checks, 480 asymmetric slope/product steps and 215 partition identities. **Open:** actual graph marked moments, source running-window comparison, coupling-factor allocation, source marginal stability, exact nonlinear interval and Section VI compatibility. **External verification:** independent analytic scrutiny and primary-source normalization before promotion.

| Debt class | Node | Completion criterion |
|---|---|---|
| ANALYTIC_ESTIMATE | C4-MARK | Identify all marked graph paths to external legs and charge the temporal moment once with retained vertical/ancestor reserve or actual recombination; preserve coupling powers after box sums |
| SEMANTIC_CORRESPONDENCE | C4-MARK/FLOW | Confirm II.21 running window parameter, cutoff convention, mixed-scale coupling comparison, full tensor projection and actual dimensionless coordinates |
| MISSING_LEMMA | C4-FLOW | Establish actual forward row and reverse column estimates, adjacent eta ratio, diagonal normalization and bounded reference marginal evolution |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | Actual root interval/bracket, bare parameter map, background determinant and counterterm stability |
| FOUNDATIONAL_PROFILE_GAP | C4-BRIDGE | Justify differentiation of actual constructive expansion and source chart |
| EXTERNAL_SOURCE | C4-MARK | Independent inspection of source equations and exact scope |

Reader example: let M=2, i-alpha=3. A temporal box is eight times longer than its isotropic counterpart; the temporal second moment costs 64 while one vertical factor pays only 1/8. The residual cost is eight. If a coupling window limits the elongation to order 1/g, two directional factors of g need not both be g^2: one may be of order g (up to logs) and the other g^2, yielding a summable g^3 feedback. The model explains the target but is not itself a Yang–Mills graph.

Replay: CONTROL capture e863ba05c8eb4abfbcaec243b2583b0d, output SHA256 c9dfee0ab3ac55eaf23e990bad0e5c7f5a976da94828507a2740224ff9aed39b. Fraction arithmetic for three M values, finite windows, uniform rectangular variance formula, positive asymmetric systems in both coupling orientations, and rational partition weights. These are exact finite identities and regression checks, not actual MRS amplitude replay or independent certification. Resource budget: bounded CPU arithmetic, no GPU.

First executable step: trace the local two-point contribution through V.D/E at the decoupled vertical interpolation term and identify the actual surviving ancestor restrictions and temporal label sums, including the mass insertion and all subtraction marks. For any residual graph with anisotropic ancestor, exhibit a normalized rooted majorant that retains a designated ancestor factor after the mark and temporal moment charge. Completion test: actual source-admitted weighted off-diagonal estimate with summable epsilon_i eta_i, or a specific graph/forest constructor where the budget fails. Do not claim the full MRS flow from the free partition identity or the conditional transport theorem.
