# YM-D003-MRS-R002-R2P1-C4 — mixed-slice marked propagator

Status: PROVISIONAL_NATIVE_LEMMA__MIXED_ENVELOPE_PROVED_CONDITIONALLY__C4_OPEN

Exact Solve base: a5f3ab906e4f7c4a3a624d98ef709187b1d6f0de. Prior C4 tranche: PR 1405, merge eaaaad525fe0e64830c3e4ab4e5191563094b261; same-slice continuation comment 7379595858. Forge source authorities: 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45.

Source check: Magnen–Rivasseau–Sénéor (MRS), Construction of YM_4 with an infrared cutoff, CMP 155 (1993), 325–383, DOI 10.1007/BF02097397, Section VII, Eq. VII.1 and following box power counting. The author-uploaded [HTML rendering](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff) was inspected again. It describes fixed-i vertical expansion in the p0 slice index alpha, uses a simplified small-field propagator for power counting, and supplies amplitude M^(i+alpha) and box volume M^(-3i-alpha). This is not an independently byte-locked primary PDF or a source theorem about the differentiated background covariance.

## 1. Unequal-scale convolution theorem

Assume M > 1 and q > 3. For d = 1 or 3 define f_a(x)=(1+a|x|)^(-q) on R^d. For 0 < a <= b,

$$
(f_a*f_b)(x)\le K_{d,q} b^{-d} f_a(x).
$$

Proof: set J = integral of f_1, finite since q>d. If a|x|<=1, the convolution is at most J b^(-d), and f_a(x)>=2^(-q). Otherwise split into |x-y|>=|x|/2 and its complement. On the first region f_a(x-y)<=2^q f_a(x), so integrate f_b. On the complement |y|>|x|/2 and

$$
f_b(y)\le 4^q(a/b)^q f_a(x).
$$

Indeed a|x|>1 implies 1+a|x|<=2a|x| and 1+b|y|>=b|x|/2. Integrate f_a(x-y) over this region, giving at most J a^(-d); since q>d, the result is at most 4^q J b^(-d) f_a(x). The constants are independent of both scales. The same proof applies to bounded vector/matrix kernels in a submultiplicative norm.

Use the rectangular envelope (not an assertion that all actual background propagators satisfy it):

$$
D_{i,\alpha}(x)=(1+M^\alpha|x_0|)^{-q}(1+M^i|\mathbf{x}|)^{-q},
$$

$$
\|C_{i,\alpha}(x,y)\|\le K_0 M^{i+\alpha}D_{i,\alpha}(x-y).
$$

For j=(i,alpha), k=(l,beta), set s=min(i,l), t=max(i,l), gamma=min(alpha,beta), delta=max(alpha,beta). Applying the convolution lemma separately in dimensions one and three yields

$$
D_{i,\alpha}*D_{l,\beta}
\le K M^{-3t-\delta}D_{s,\gamma}.
$$

For any bounded multiplication operator h, integrate the product of absolute envelopes:

$$
\|(C_j h C_k)(x,y)\|
\le K' \|h\|_\infty M^{s+\gamma-2t}D_{s,\gamma}(x-y).
$$

The exponent follows from i+l=s+t and alpha+beta=gamma+delta. This estimate covers all crossed orderings, not only pairs whose two coordinate scales are ordered together. If the kernels are periodizations of the stated envelopes on a fixed rectangular torus, the same inequality holds with periodized output, by Tonelli and unfolding the convolution; no arbitrary boundary conditions are covered.

For coarse-scale normalized mass mark h=M^(2s) delta_m, the bound becomes

$$
K'\|\delta_m\|_\infty M^{-2(t-s)}M^{s+\gamma}D_{s,\gamma}.
$$

For fine normalization h=M^(2t) delta_m, the factor M^(-2(t-s)) disappears. Thus the gain is conditional on the physical/running mass mark normalization, not a consequence of a bare quadratic insertion alone. The row sum of M^(-2|i-l|) over l is at most (1+M^(-2))/(1-M^(-2)), uniformly in depth.

## 2. No free anisotropic separation gain

Even at i=l, the estimate contains no M^(-|alpha-beta|). This is sharp at the envelope level: take scalar positive kernels equal to the envelopes and a positive constant h. At x=y integrate over |u0|<=M^(-delta) and |u_sp|<=M^(-i). Both envelopes are bounded below by scale-independent positive constants there, and the integration volume is proportional to M^(-3i-delta). For h=M^(2i) the resulting lower bound is c M^(i+gamma), with c independent of alpha,beta. A uniform additional decay factor in |alpha-beta| is therefore impossible from these hypotheses alone. This counterexample is an envelope model, not an actual MRS covariance with its Fourier support.

For fixed i and 0<=alpha,beta<=i, the number of ordered pairs with min(alpha,beta)=gamma is 2(i-gamma)+1. Counting the coarser label once in each order and subtracting the diagonal proves the identity. Without a weight the pair count is not uniformly bounded. Even with a fixed lower cutoff different from zero, the same count holds for gamma in the allowed integer range.


## 3. Conditional reserve transfer

Suppose the actual marked graph retains at least one original vertical weight on a leg whose anisotropic label equals gamma, i.e. the absolute pair coefficient has an additional factor bounded by M^(-(r-gamma)) for that leg's UV index r. Then r>=s and the available reserve is at least as strong as M^(-(s-gamma)). This is an explicit hypothesis: the MRS VII vertical suppression arises from graph power counting, not from every individual propagator.

At fixed i the normalized total pair weight at gamma is at most (2(i-gamma)+1)M^(-(i-gamma)). For n=i-gamma and any 0<theta<1, set x=M^(-(1-theta)). Then

$$
(2n+1)M^{-n}
\le \frac{1+x}{(1-x)^2} M^{-\theta n}.
$$

This follows by bounding the single nonnegative term (2n+1)x^n by the sum over n>=0. A positive geometric reserve survives the extra label multiplicity.

For mixed UV indices, group by s=min(i,l), d=t-s, and gamma=min(alpha,beta). The number of ordered label pairs at fixed s,d,gamma is at most 2(2(s-gamma)+d+1): for each UV ordering the union alpha=gamma or beta=gamma has 2(s-gamma)+d+1 pairs, and at d=0 the factor two overcounts harmlessly. With the coarse mass normalization and the stated vertical weight, summing over d>=0 bounds the normalized coefficient by

$$
2M^{-n}\left[\frac{2n+1}{1-y}+\frac{y}{(1-y)^2}\right],\qquad y=M^{-2},\quad n=s-\gamma.
$$

It is bounded by a constant times M^(-theta n) uniformly in terminal depth, using the preceding polynomial absorption. Here normalized means divided by the output envelope amplitude M^(s+gamma), with the mark magnitude bounded uniformly. The sum over gamma for fixed s is therefore finite. This proves a conditional pair-summability transfer, not a full rooted polymer estimate; any additional scale/box multiplicities in the actual grammar still need their own accounting.

## 4. Exact remaining source bridge

If an invertible finite-cutoff covariance C=Q^(-1) admits a finite slice decomposition C=sum_j C_j, then -C h C=-sum_(j,k) C_j h C_k follows by distributivity. Identifying the derivative of any particular sliced covariance requires differentiating its slicing rule, which can introduce other terms. In particular for C_j=chi_j C with fixed multiplier chi_j, the derivative is -chi_j C h C, not generally -C_j h C_j. A varying slice projector contributes (partial_b chi_j) C. When h is constant and all free Fourier multipliers commute, disjoint supports can kill cross terms, but this is not true for an arbitrary local mark or background.

C4-MARK remains open at the following exact source-specific obligation: derive the differentiated MRS finite-cutoff covariance/explicit counterterm-vertex expansion, with its actual normalization, and show that each mixed mark either has the coarse normalization and retained coarse-label graph reserve above or has a separately proved cancellation or substitute gain. Inspect determinant, normalization, forest and gauge-restoring marks after this. Do not infer a bound on the full marked graph from an envelope bound for an isolated propagator.

C4-FLOW and C4-BRIDGE remain open. No Schwinger convergence, infrared removal, OS reconstruction, mass gap or claim promotion follows. No Balaban input is used.

## Replay

CONTROL capture 11969d10a474479ea34366c63db2936f, output SHA-256 363d80c858a9862e16b9af6ef5f7bbfdab07e28cd1a4fb5315b2d2be010ebdab: exact rational checks of 23104 scale exponent cases, label counts, weighted sums and UV row bounds. First replay 9495c3606416472fb5a06dff0bfdd408 failed an arbitrary overly tight auxiliary bound; replaced it with the proved geometric-series majorant and reran. The replay checks arithmetic, not the analytic inequalities or source concordance.


<!-- Temporary CI routing negative control; no mathematical content or claim change. -->
