# SCC-001: compositional residue acquisition and the filtered integer lattice

2026-12-06 UTC. Exploratory author-derived results and bounded exact regression; not independently adjudicated, Lean-certified, or novelty-certified. Research base 6916c7ed3edf7dbfddfe8ca3e815896df7dab08c. Continues [common gauge residues](COMMON_GAUGE_RESIDUE.md), [ordered feedback capacity](ORDERED_FEEDBACK_CAPACITY.md), [spectral lattice capacity](SPECTRAL_LATTICE_CAPACITY.md), and [joint interpolation capacity](JOINT_INTERPOLATION_CAPACITY.md). Single Boolean output, free affine operations, charged binary ANDs, arbitrary nonlinear reuse.

## 1. One common computational bank for the induced residue functions

Use the actual common operand lift of a t-AND circuit on its reduced r-dimensional input, with surjective frequency projection M, common flag matrix D of rank kappa, common phase Q, K=ker M of dimension k=2t-r, J=D(K), and complement C to J inside im D. Put e=dim C. Choose the same linear section B as in COMMON_GAUGE_RESIDUE.md, with DB taking values in C and M B the identity. Write G(a)=(-1)^Q(Ba) 2^t W_f(a). Affine output shifts and constant signs can be absorbed by changing the frequency origin and phase; all stated bounds are invariant under those changes.

For each syndrome q in C and kernel element z in K define the fixed inactive label I(q,z)=1+c+q+Dz, of weight i. On the syndrome slice DBa=q, the admissibility condition is that all two coordinates of Ba+z at each inactive pair vanish. Let A_(q,z)(a) be the Boolean product of the syndrome selector 1_(DBa=q) and these 2i affine zero-coordinate literals. Let L_z(a)=Q(z)+Q(0)+B_Q(Ba,z), an affine Boolean function, and let B_(q,z)=A_(q,z) L_z. The exact integer sum is

$$
G(a)=\sum_{q\in C,z\in K}2^i(-1)^{L_z(a)} A_{q,z}(a).
$$

This is the common lift's sum, not a collection of independently fitted residue functions. Each summand has two's-complement bit at position i equal to A_(q,z), every higher bit equal to B_(q,z), and every lower bit zero. This includes negative terms and zero terms.

Let N_j count all pairs (q,z) with i<=j, even if their admissibility is identically false. The map (q,z)->1+c+q+Dz has rank kappa and every label occurs exactly 2^(e+k-kappa) times. Projecting the affine label space onto a coordinate information set of size kappa gives

$$
N_j\le 2^{e+k-\kappa}\sum_{i=0}^{\min(j,\kappa)}\binom{\kappa}{i},
\qquad N_j\le2^{e+k}.
$$

Construct all syndrome selectors once with at most S_e=max(0,2^e-2) multiplications: split a prefix indicator p into px and p+px, with the first bit's two literals free. Acquire each new validity/sign pair at its first nonzero plane i using at most 2i+1 gates, multiplying the selector by the 2i affine literals and then by L_z. Use one fixed ordering of all pairs and add their signed words in that order. A full adder on bits a,b,c has sum a+b+c and carry ab+(a+b)c, so at most two ANDs per column. Arrange the entire network in bit-major order: the carry from each addition at the preceding bit and the partial sum from the preceding addition at the current bit are already available. A term born at i has zero earlier bits and zero incoming carry before that position. Earlier output bits need never be recomputed, and earlier validity/sign pairs are reused.

Thus there is a single constructive joint evaluator for all residue bits 0..j with charged gate upper budget

$$
A_j=S_e+(2j+3)N_j.
$$

The incremental accounting for this particular construction, after the initial selector bank, is exactly the difference of the upper budgets:

$$
A_j-A_{j-1}=(2j+1)(N_j-N_{j-1})+2N_j,
$$

where N_(-1)=0 and A_(-1)=S_e. The first term acquires the new validity/sign features; the second extends the common arithmetic carries. Counts are upper bounds on constructed work, not claims of minimum acquisition, and are valid with arbitrary reuse in the original circuit. For each j all used affine control forms are invariant along T_j from COMMON_GAUGE_RESIDUE.md (DB, inactive coordinates and polar pairings with K), so this evaluator descends to the actual quotient F2^r/T_j. When the quotient refines at a later cutoff, the old functions pull back along the quotient map; no independent fit or charge for them is needed. The construction accounts for acquisition across residue levels, NOT an amortized bound for extending the original circuit by one gate.

## 2. A stronger coefficient lattice on the SAME syndrome slices

For any integer-valued function on binary coordinates write its unique square-free integer multilinear polynomial by integral Mobius inversion. For a coefficient at a monomial of degree d, an affine Boolean literal has 2-adic valuation at least max(0,d-1), while an affine sign character has valuation at least d (zero has infinite valuation). Indeed an affine sign is plus or minus a product of factors (1-2x_i), and the literal is half of one minus its sign.

Fix a syndrome q, parametrizing its affine slice using arbitrary binary coordinates w. Here each z has fixed inactive weight i. Its gauged summand is 2^i times a product of 2i affine literals times an affine sign. Expanding the integer polynomials and reducing w_i^2=w_i, a term contributing to monomial degree d has total pre-reduction factor degree at least d. It has valuation at least that total degree minus 2i, and also at least zero, before the factor 2^i. Therefore every coefficient of the summand is divisible by

$$
2^{\max(i,d-i)}.
$$

Summation preserves the weaker uniform bound: for every syndrome slice and every subset S of its coordinate indices,

$$
G(w)=\sum_S c_S w_S,\qquad 2^{\lceil |S|/2\rceil}\mid c_S.
$$

The coefficient lattice L of integer functions satisfying this condition is an additive subgroup and a subring. For multiplication, monomial supports unite and the sum of their two rounded half-degrees is at least the rounded half-degree of the union. It is invariant under affine coordinate substitution, since a product of d affine literals has coefficient valuation at least max(0,d'-d) at degree d', which together with ceil(d/2) is at least ceil(d'/2). More generally the integral classes L_s given by coefficient valuation >=max(0,ceil(d/2)-s) are nested and obey L_s L_v subset L_(s+v). These elementary 2-adic coefficient conditions are related in spirit to polynomial depth in higher-order Fourier analysis (T. Tao, https://terrytao.wordpress.com/2008/11/13/some-notes-on-non-classical-polynomials-in-finite-characteristic/); the specific circuit-lift derivation is self-contained and not a priority assertion.

On a slice of dimension h, modulo 2^p, the lattice has precisely

$$
2^{\sum_{d=0}^{\min(h,2(p-1))}\binom hd(p-\lceil d/2\rceil)}
$$

possible residue functions, since integral Mobius inversion is an invertible triangular coordinate change also over the residue ring. This is a count of the ambient necessary lattice, not the number of jointly realizable circuits or a resource lower bound.

Let gamma be actual Walsh granularity and s=t-gamma. Then G is pointwise divisible by 2^s. Integral Mobius inversion shows all its coefficients divisible by the same power. The normalized integer function Y=G/2^s belongs to L_s on every common syndrome slice. If its lower p bits are constant on a given slice, choose their common residue c in [0,2^p). Then (Y-c)/2^p is integer-valued, its nonconstant coefficients are divisible by 2^(max(0,ceil(d/2)-s-p)), and its reduction mod 2 is exactly bit p of Y (also for negative Y). Hence

$$
\deg_{\mathbb F_2}(\mathrm{bit}_p(Y)|_{\text{slice}})\le 2(s+p).
$$

This is a simultaneous carry constraint after genuine global divisibility, not an independent degree estimate on every plane. When lower bits vary the conclusion does not automatically hold.

## 3. A necessary single-output bound from the dual's degree

Let f be bent on 2m bits, with normalized Walsh spectrum W_f(a)=2^(-m)(-1)^Fstar(a). Put s=t-m>=0. Then Y=(-1)^(Fstar+Q(Ba)); its bit zero is the constant one. The previous theorem with p=1 shows on EVERY common syndrome slice

$$
\deg(F^\star+Q_0)|_{\text{slice}}\le2s+2.
$$

There is one common affine partition with codimension e. Extending the slice polynomials using coordinates adapted to DB, and multiplying by each e-bit syndrome selector, yields the global degree bound deg Fstar<=e+2s+2 (the gauge is quadratic). This is a target-side statement about the geometry of the dual itself, without assuming the original circuit computes the dual as an auxiliary output.

The ordered spectral density inequality of ORDERED_FEEDBACK_CAPACITY.md at X=1/2 applies to the actual D. At the first nonzero numerator plane s the density is one, so 1<=8^s(sqrt(27)/8)^kappa. Since log2(8/sqrt(27))>3/5 (64^4>27^5), positive s implies kappa<5s. Full support modulo 2^(s+1) also forces every syndrome q in C to have a low-weight inactive label: for any a with DBa=q some surviving lift of a has i<=s. Different q give different label classes modulo J and hence distinct labels. Therefore
    2^e <= sum_(i=0)^min(kappa,s) binomial(kappa,i) <= 2^s (3/2)^kappa.
As log2(3/2)<3/5 (3^5<2^8), positive s implies e<4s. At s=0 the density inequality forces kappa=e=0. Consequently:

$$
\boxed{\deg F^\star\le 2\quad(s=0),\qquad
\deg F^\star\le6s+1\quad(s\ge1).}
$$

In particular for a target of dual degree dstar>=3, C_times(f)>=m+ceil((dstar-1)/6).

The constructive evaluator also gives an actual compositional capacity for the dual modulo a quadratic: because bit s+1 of G equals Fstar+Q_0, for s>=1 there exists a quadratic Q_0 such that

$$
C_\times(F^\star+Q_0)\le S_e+(2s+5)N_{s+1}
\le (2s+6)2^{6s}.
$$

At zero slack the gauged dual is constant by COMMON_GAUGE_RESIDUE.md. The exponential budget is only a sufficient construction from the actual original circuit, not a claimed sharp ceiling. A target-intrinsic demand may be obtained from the dual's degree as above, or from a proved independent lower bound on its compositional complexity modulo quadratics; defining the latter minimum is not itself a proof of hardness.

## 4. Explicit cubic targets with growing dual degree

Let ell>=1, m=2ell+1, and split y into z_0,...,z_ell,w_1,...,w_ell. Define the triangular quadratic permutation pi by fixing the w coordinates and z_0, with pi(z)_i=z_i+w_i z_(i-1) for i>=1. Its inverse is recovered successively from output coordinates a_i by z_0=a_0 and z_i=a_i+w_i z_(i-1). Its last coordinate contains the distinct top monomial a_0 product_i w_i of degree ell+1 and no larger monomial. Define f(x,y)=x dot pi(y) on 2m bits. It has degree three, and summation over x proves bentness and dual Fstar(a,b)=b dot pi^(-1)(a). This is the standard Maiorana-McFarland dual formula, also discussed in "On cubic-like bent Boolean functions", https://doi.org/10.1007/s10801-025-01415-5. The top monomial with the corresponding distinct b-coordinate gives exact dual degree ell+2; other b-coordinates cannot cancel it.

The previous elementary scalar tests give baseline m (degree three, full nonlinear dimension 2m from full spectral support, flat magnitudes, granularity m, signed-digit demand one). The new bound gives

$$
m+\left\lceil\frac{\ell+1}{6}\right\rceil
\le C_\times(f)\le m+\ell .
$$

The upper bound first computes the ell nonlinear coordinate corrections then the m products in the inner product. Since ell=(m-1)/2, this is a growing linear additive exclusion obtained from the dual's degree rather than the original function's degree. The predecessor collective-correlation result on a different cubic family already gives linear additive improvement; no claim of stronger-than-all-known bounds, novel bent construction, or superlinear asymptotic complexity.

## 5. Replay and boundary

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/residue_acquisition_replay.py. Pinned script d779449fc2578fb9fe49ec6fc33b66cf0eeb7d12, SHA-256 7e0cc0cf9ba77888df80b9791da00b3d39156829ef167fd66b735d691e651e26, pinned common-gauge helper SHA-256 4f3839af8b503d12f145e8835739201db6ecc50dac071e73c924a50e785131b4. Capture 69f92fbb35c14bf881002aeeb6299d3d. Exact PASS: 100 circuits (t=1..5), 35,306 bit-major carry-plane checks, 5,372 direct signed sums and integer coefficient comparisons, 178 common syndrome slices, 389 constant-lower-plane degree checks, 500 incremental cost-accounting comparisons, 11 detected bent cases, and complete inverse-chain fixtures ell=1,2,3 (six, ten, fourteen inputs). The first fixture has exact multiplicative complexity four by matching upper/lower bounds. Finite regression does not prove the universal statements or certify novelty.

The quotient functions now possess a shared constructive circuit bound and a coordinate-independent coefficient filtration, not merely dimension constraints. But this does not yet supply a universal original-gate amortized potential: adjoining a gate changes the kernel and syndrome bank, and existing factors can produce many new observable terms at once. The original acquisition/revelation obstruction remains. The next concrete task is to find target-intrinsic simultaneous polynomial or compositional obligations on the induced residue functions that are not satisfiable by a cheap change of bank, then prove an amortized law for original computational histories. No unrestricted superpolynomial bound or SAT separation.

Boundary: SHARED_RESIDUE_BANK__EXACT_INCREMENTAL_CARRY_BUDGET__AFFINE_INVARIANT_INTEGER_COEFFICIENT_LATTICE__BENT_DUAL_DEGREE_LINEAR_SLACK__ORIGINAL_GATE_NECESSARY_ACQUISITION_OPEN.
