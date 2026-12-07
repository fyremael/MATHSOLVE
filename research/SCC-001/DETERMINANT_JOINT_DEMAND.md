# SCC-001 M3: determinant joint demand and a scalar-test ceiling

Steward-directed continuation of the fixed benchmark and N_det in CANONICAL_PROOF_SPINE.md (#1501, protected merge f49ea2a00c469d0c62c69fbe593c87f97cea09e4). Exact protected base 3e87b9adb8717842977a6d54c1c463545add98fd. Author-derived exploratory mathematics, no independent adjudication, Lean certification, novelty claim or P/NP separation. One Boolean output, arbitrary AND reuse, free affine operations. This applies existing SCC capacity results to the target, not a new model.

## 1. Exact target-side necessity: exterior annihilator degree m

Let E have basis e_ij indexed by entries of an m-by-m binary matrix, and let H=sum_P wedge_{(i,j) in P} e_ij be the degree-m exterior symbol of its determinant f, with P ranging over permutation matchings. Full row-additivity and correctness on row-sparse matrices fix this homogeneous symbol, not just a projected symbol of an arbitrary high-degree output.

Claim: multiplication by H is injective in exterior degree j<m, and its first nonzero annihilator degree a(H) is exactly m. Proof: take any j-edge support S, j<m. We construct a permutation P disjoint from S whose union S+P contains exactly one perfect matching. Order nonempty rows of S first, then empty rows. At step z (0-based), if a nonempty row remains, at least z edges of S have been removed in earlier nonempty rows. The columns used by edges in remaining rows number at most j-z < m-z. Thus at least z+1 columns are absent from remaining S, of which at most z are already used by P. Assign the current row an unused absent column. After all nonempty rows have been assigned, assign the empty rows any unused columns. For each edge of S, its column is assigned by P to a strictly later row: earlier or same-row assignments were forbidden by the presence of that edge in the remaining rows. Hence the directed graph relative to P of extra edges is strictly forward in this order. An alternative perfect matching would differ from P by an alternating cycle, impossible. This proves the claim about P.

For any nonzero homogeneous Z in degree j<m, choose a support S of nonzero coefficient. In H wedge Z the coefficient on S union P is exactly one, since P is the unique perfect matching in the union and its complement is S. Thus H wedge Z !=0. H wedge H=0 in the characteristic-two exterior algebra (squares of nonconstant monomials vanish and cross terms cancel), giving a(H)=m. Consequently every nonzero Boolean r of degree <m has deg(fr)=m+deg(r), and the same holds for 1+f. In particular neither determinant fibre supports a nonzero Boolean polynomial of degree <m. Degree m is attained by f or 1+f, so this fibre immunity statement is exact. No intermediate multilinearity assumption is made.

## 2. Transfer to the actual common feedback rank

Use the exact common triangular feedback representation of COMMON_FEEDBACK_RANK.md and the prefix-fibre bound of PREFIX_FIBRE_ANNIHILATOR.md, both present at the protected base. For t ANDs the matrix D of affine gate-output coefficients in all operands has actual rank kappa. Its ordered echelon basis gives feedback features h_i with formal quadratic triangular definitions and a quadratic output in input/feedback variables. In particular kappa>=m-2 by reverse substitution.

For completeness the prefix-fibre implication is as follows. Eliminate suffix feedback variables, retaining l=kappa+3-m between 1 and kappa for m>=3. On a fixed prefix label a, the output is a Boolean polynomial P_a in x of degree <=kappa-l+2=m-1. Its indicator I_a is the product of l quadratic-or-lower equations asserting the actual triangular prefix, hence has degree e<=2l. Choose any nonempty fibre. The identity f I_a=P_a I_a forces H wedge [I_a]_e=0 in exterior degree m+e (including if beyond ambient dimension). Since a(H)=m, e>=m and 2l>=m. Equivalently the actual common rank must obey

$$
\kappa\ge K_m=m-2+\left\lfloor\frac{m-1}{2}\right\rfloor.
$$

This is a target-derived joint constraint on all successful histories, not a lower bound on the number of separately revealed minors. It uses the exact homogeneous determinant output. It partially discharges N_det's nonvacuous necessity requirement, not the desired cumulative superlinear cancellation cost.

## 3. Exact rank-stratified Walsh identity

Use unnormalized Fourier sum S(B)=sum_{A invertible} (-1)^{<B,A>} with entrywise binary pairing, r=rank B and k=m-r. Let M=m(m-1)/2. The indicator of trivial kernel equals sum_{U<=ker A} mu(U), mu(U)=(-1)^d 2^{d(d-1)/2} for d=dim U. Indeed the sum over subspaces of a d-space is the finite Gaussian-binomial product prod_{i=0}^{d-1}(1-2^i), equal to zero for d>0 and one for d=0. The Gaussian-binomial identity follows by induction using the subspace-count recurrence (classify subspaces by intersection with a fixed hyperplane). For fixed U, the matrices A annihilating U have all rows in U^perp, so the Fourier sum over them is 2^{m(m-d)} if rowspace B<=U and zero otherwise. Hence

$$
S(B)=\sum_{d=r}^{m}{m-r\brack d-r}_2(-1)^d2^{d(d-1)/2+m(m-d)}
=(-1)^r2^M\prod_{i=1}^{k}(2^i-1).
$$

For the second equality set d=r+j, factor (-1)^r2^{r(r-1)/2+m(m-r)}, and apply the same Gaussian-binomial product with z=-2^{r-m}. The remaining factors are prod_{i=1}^k(1-2^{-i}), yielding the displayed expression. In particular v_2(S(B))=M at EVERY frequency. This also follows without the product evaluation because the d=m summand uniquely has least valuation M, while all others have exponent M+(m-d)(m-d+1)/2.

The normalized sign Walsh W_f(B)=2^{-m^2}(2^{m^2}1_(B=0)-2S(B)). For m>=2 define gamma=m(m+1)/2-1. All coefficients 2^gamma W_f(B) are odd integers, so full odd-mask density is one. More precisely, writing Z(B)=2^gamma W_f(B),

$$
Z(B)=(-1)^{m+1}\prod_{i=1}^{k}(1-2^i)+2^\gamma 1_{B=0}.
$$

In particular bit 1 of Z (binary residue mod 4, valid also for negative integers) is f(B) XOR (m mod 2). The determinant itself is the first nontrivial spectral residue of its own sign function. For m>=3, gamma>m, so for any two nullities k<l the 2-adic valuation of the difference of their Z values is exactly k+1: the factors after k begin with 1-2^{k+1}, all later factors are 1 modulo 2^{k+2}, and the B=0 correction has strictly higher valuation. Thus successive residues distinguish every rank stratum. This is a precise target relationship; it is NOT a claim that calculating the Fourier residue is computationally cheap or must be explicitly performed by a circuit. No novelty claim for the finite-field matrix Fourier formula.

## 4. Joint unrestricted gate bound via existing ordered capacity

The general Fourier denominator bound is t>=gamma (each AND supplies at most one additional dyadic denominator bit; see COMMON_FEEDBACK_RANK.md and predecessors). For t=gamma+s, s>=0, bit s of 2^t W_f is one at every B. ORDERED_FEEDBACK_CAPACITY.md, section 3, proves on the actual shared triangular history, with the SAME rank kappa as in section 2, for any 0<x<=1,

$$
1\le 2^{2t-m^2}x^{-s}b(x)^\kappa,
\qquad b(x)=\frac{\sqrt{(1+x/4)(1+x)}}2.
$$

This uses the actual circuit's common input projection and feedback flags with arbitrary collisions and nonlinear feedback. It counts a superset of contributing lifted frequencies, not separate circuits. Substitute 2 gamma-m^2=m-2, b<1, and kappa>=K_m. At x=1/16 we have b^2=1105/4096 and b<2^(-15/16), since 1105^8<2^81. Also K_m>=3(m-2)/2. At s=floor((m-2)/15), the base-two log of the capacity upper bound is strictly less than

$$
m-2+6s-\frac{15}{16}\frac{3(m-2)}2
=6s-\frac{13}{32}(m-2)<0
$$

for m>=3, since 6/15<13/32. Thus this budget is impossible. Smaller budgets are excluded by padding with zero gates.

$$
\boxed{C_\times(\det_m)\ge\frac{m(m+1)}2+
\left\lfloor\frac{m-2}{15}\right\rfloor,\qquad m\ge3.}
$$

This is strictly stronger than the protected baseline ceil(m^2/2) and the Fourier denominator bound gamma. No assertion of novelty or superiority to all known bounds. The gain above gamma is of order m, hence sublinear relative to N=m^2. Even the predecessor ordered count cannot exclude all budgets t=O(m^2) using just this scalar rank demand: at s=m the constant term alone in the count is 1, and 2^(m-2+2m-K_m)>=1, so the scalar relaxed inequality admits kappa=K_m. These are necessary tests, not constructions.

## 5. Scalable falsifier: exact multilinearity plus coarse demand scales

For even m=2b>=4, partition rows and columns into pairs (consecutive blocks). Let D be the product of the b independent binary 2-by-2 block determinants. The off-block entries partition into m-2 disjoint permutation matchings P_{s,e}: row 2p+i maps to column 2((p+s) mod b)+(i XOR e), 1<=s<b, e in {0,1}. Define the total function F=D+sum_P prod_{a in P} a. It is computed with implementation cost (not claimed minimum)

$$
(m-2)(m-1)+(3b-1)=m^2-3m/2+1=O(N).
$$

The block product uses 2b local ANDs and b-1 combining ANDs; each off-block monomial uses m-1. F is separately linear in EVERY row and column, homogeneous of degree m, and all ANF monomials are permutations. It is not the determinant: it omits other permutations (e.g. swapping one row with one from another block while fixing the rest). It does not match the full determinant coefficient pair from #1501.

Write H_F for its exterior symbol. For any support S of j<m entries, if some off-block P is disjoint from S, S union P contains only that P among F's supported matchings: other off-block matchings are disjoint, and any block matching needs m entries from the block support, absent from P and too numerous for S. If all m-2 off-block matchings meet S, S contains at most one block entry. Choose a block matching P avoiding it; there is one because each block has two disjoint matching choices. A second block matching would require two additional block edges, impossible; an off-block matching cannot be contained since S has fewer than m entries. Thus the coefficient isolation proof of section 1 applies to H_F. Its exact first annihilator degree is m.

For a balanced row cut selecting one row from each pair, restrict each row's tensor coordinate to its two block columns. Off-block terms disappear; the block-product tensor flattens into a tensor product of b invertible two-by-two matrices over F2. Its rank is 2^b. The complete tensor has rank at least 2^b at this cut; no claim for every balanced cut or equality to determinant's binomial rank.

F's sign Walsh spectrum factors on disjoint variables (m-2 independent off-block monomials and the block product). For a monomial of m bits the unnormalized sign coefficient is 2^m-2 at zero and +/-2 elsewhere; every coefficient has valuation 1, giving gamma=m-1. For D, the Fourier sum of its indicator factors into b sums S for the 2x2 determinant, each of valuation 1 by section 3. Hence every sign coefficient of D has valuation b+1 (including zero since 4b>b+1), giving gamma_D=3b-1. The product of normalized spectra therefore has full odd-mask density and granularity gamma_F=(m-2)(m-1)+3b-1. This equals the implementation cost and exceeds determinant gamma by (m-2)^2/2. The Fourier denominator bound thus also proves optimality of this particular implementation.

This asymptotic counterexample satisfies exact row/column multilinearity, no constant derivative direction (its sign spectrum is everywhere nonzero), exact degree m, exact exterior annihilator degree m, exponential balanced coefficient rank at the specified cut, full odd spectral density, and even higher Fourier granularity than determinant. Nevertheless its AND complexity is O(N). Thus a universal superlinear demand based only on these coarse thresholds (degree, minimum annihilator degree, one balanced exponential rank, and at-least determinant granularity with full odd density), even WITH multilinearity, is false. This does not refute a statistic using exact determinant coefficient patterns, ALL cuts, or exact rank-dependent signed spectral residues.

## 6. Canonical disposition and successor

N_det is partially discharged: an exact target-forced rank condition, an independent common-history capacity bound, and a stronger unrestricted determinant lower bound are now available. Section 5 eliminates the coarse-threshold route to a superlinear conclusion. Quantitative full-output cancellation cost under arbitrary reuse remains open. Do not extend annihilator-degree or scalar spectrum summaries as if this were enough.

Next bounded obligation: test whether the EXACT signed common-fibre residue modulo 2^(s+2) at t=gamma+s forces additional shared gate structure for determinant. Its first nonconstant residue bit is determinant itself, and higher residues distinguish rank strata (section 3). Use the actual single triangular lift and signed sums including carries and collisions, not an efficient Fourier evaluator assumption or separately materialized minors. Prove a new budget-dependent obstruction beyond scalar rank/counting, or provide a legal family falsifying a specified stronger condition. A generic transport identity alone does not qualify. If the resulting obstruction has a proved O(N) ceiling, retire that route rather than producing refinements. No claim that residue revelation alone supplies capacity or avoids established circuit barriers.

Exact replay: python3 research/SCC-001/determinant_joint_demand_replay.py. Tests 2,948 unique matching isolations (all supports through order 4, sampled orders 5,6); 66,064 determinant Walsh frequencies through order 4 including every rank stratum and residue; 5,497 hybrid matching isolations (all supports at order 4, sampled orders 6,8,10), complete order-4 hybrid spectrum and explicit balanced tensor submatrix; 298 exact integer budget checks through order 300. Initial run caught a replay-only bug (popcount parity of a monomial count instead of its binary residue); corrected and entire replay passed capture e2a90dc665cc441ebdad941a4c638bb9. SHA256 7899da97216bbe047829e510b58926c62e4848cf8bbb5ac2e67cc451be61b27e. Symbolic proofs justify the unbounded families; finite regression is not independent certification.

Boundary: DETERMINANT_EXACT_ANNIHILATOR_DEGREE__JOINT_FEEDBACK_RANK_AND_FOURIER_CAPACITY__STRICT_UNRESTRICTED_LINEAR_GAIN__ASYMPTOTIC_COARSE_THRESHOLD_FALSIFIER__EXACT_RANK_STRATIFIED_RESIDUE_CAPACITY_OPEN.
