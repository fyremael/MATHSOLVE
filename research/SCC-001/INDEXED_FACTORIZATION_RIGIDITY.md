# SCC-001: indexed factorization rigidity at one-feedback saturation

Status: author-derived exploratory mathematics and exact finite regression, not independent adjudication, Lean certification or novelty assessment. Research base 3dfae4d7f40355f35d404e9847bf5c36ee5009c6. Continues [cross-field factorization capacity](CROSS_FIELD_FACTORIZATION_CAPACITY.md), [contextual acquisition tradeoff](CONTEXTUAL_ACQUISITION_TRADEOFF.md), [compositional certificates](COMPOSITIONAL_CERTIFICATES.md) and the actual shared-history requirement of [affine refinement compatibility](AFFINE_REFINEMENT_COMPATIBILITY.md). Boolean functions, free affine operations, charged AND, arbitrary reuse. The cost here is semantically mixed gates across a fixed split, with all local functions granted free, regardless of how expensive they would be in an ordinary circuit. We prove a complete tight-budget indexed-kernel characterization and an explicit same-dimensions/same-ranks but different exact mixed-cost family, for arbitrarily many inputs. This is not a superlinear lower bound.

## 1. Tight rank forces a particular common feedback history

Let s>=2, N=4^s, and let F be a Boolean table with N rows and N columns. Its real sign matrix is S_F, and its centered binary matrix is B_F, as in CROSS_FIELD_FACTORIZATION_CAPACITY.md. Two sign rows (or columns) are equivalent modulo sign if they agree or are negatives. Assume all N rows, and all N columns, are distinct modulo sign. Assume also

$$
\mathrm{rank}_{\mathbb R} S_F\ge 5N/8,\qquad \mathrm{rank}_{\mathbb F_2}B_F>2s.
$$

Suppose an actual circuit with at most s semantically mixed gates computes F. As in CONTEXTUAL_ACQUISITION_TRADEOFF.md, retain the actual mixed gates in order and grant all pure functions for free, including pure gates obtained late. Collect each raw operand into an x-local function plus a y-local function and fixed prior-mixed-output coefficients. This gives one common factorization

$$
F(x,y)=A(x)+B(y)+H(L(x)+R(y)),
$$

where H is the same formal mixed circuit on two raw bits per mixed gate and L,R are the actual indexed local signature maps. Fewer than s gates are impossible: the lifted Walsh expansion would have at most 4^(s-1) terms, so real rank <=N/4. Thus there are exactly s gates. The maps L,R into F2^(2s) are injective: identical signatures at two rows give identical sign rows up to the local sign A, and likewise for columns. Since the domains have size N, both are bijections. This is a statement about the actual maps, not just the rank of their images.

Let D be the mixed feedback matrix and kappa its rank. The prior cross-field counting theorem bounds the number of nonzero Walsh terms of H by N (5/8)^(kappa/2); rank_R S_F is at most this count. If kappa>=3 this is <5N/8. We sharpen the kappa=2 case using chronology. Choose row information set R0 of largest-index echelon pivots p1<p2 of im D, and any selected column basis. Every column belonging to pair p1 is supported strictly before p1, hence zero (no nonzero vector of im D has largest index below p1); among pair p2 at most one independent column can be selected, since those columns lie in the one-dimensional intersection of im D with the coordinates before p2. Write n_j for the selected column count at pair j. The ordered support count, at all weights, gives

$$
|\mathrm{supp}\,\widehat H|\le 2^{2s-2}\prod_{j\in R_0}(1+2^{n_j-2})\le15N/32<5N/8.
$$

Thus kappa<=1. If kappa=0, every formal gate is a product of two independent raw coordinates without feedback. On replacing each raw coordinate by its split sum L_i(x)+R_i(y), its centered contribution is the sum of two rank-one binary products. Hence rank_2 B_F<=2s, contradiction. Therefore kappa=1.

Write v for the unique nonzero direction of im D, J for its support, and r=|J|>=1. Every nonzero column equals v, and hence belongs to a gate strictly after max J. In the reverse exact lift there are only two possible active flag vectors c,c+v, where c is the output mask. They differ on J and agree on its complement. Let a be the number of inactive flags inside J in the first label and l the number of inactive flags outside J (the same for both labels). The other label has r-a inactive flags inside J. A surviving lifted point has both raw frequency bits zero on every inactive pair. Dropping the label equations bounds the total support by

$$
N4^{-l}(4^{-a}+4^{-(r-a)}).
$$

If l>=1 this is at most (5/16)N (the maximum for fixed r is at an endpoint, and r>=1). Thus l=0 is necessary. In that case all the nonzero columns of D are on active pairs outside J. The remaining label equation has rank one for BOTH labels, so their surviving counts are exactly half their respective unconstrained counts. Therefore support size is N(4^(-a)+4^(-(r-a)))/2. If r>=2, this is at most 17N/32<5N/8. We conclude r=1, l=0, and exact support size 5N/8. Every actual low-budget realization has a single source gate for its entire nonzero feedback rank and all other gates in the output mask. No restriction on the number of later consumers of that source was assumed. The argument uses the same D, c and strict prior support throughout.

## 2. Exact canonical indexed kernel

The one source gate is h=uv on its two raw bits; it has no feedback by chronology. The other s-1 gates use only their respective raw pairs plus optionally h in either operand. Expand their products using h^2=h. Since every other gate appears in the output, the formal H on raw inputs (u,v,z), z in F2^(2s-2), has the form

$$
H(u,v,z)=Q(z)+uv\,\ell(z),\qquad Q(z)=\sum_{i=1}^{s-1} z_{2i-1}z_{2i},
$$

where ell is affine. It has nonzero linear part: at least one nonzero column of D occurs, and the corresponding opposite raw coordinate in that product is distinct from those of every other product. The source's output coefficient and the products of the feedback coefficients contribute only to ell's constant. The polar form of Q is nondegenerate alternating. Choose symplectic coordinates p,q,z' on the complement of the source pair so that the linear part of ell is q; choose a dual partner p and a symplectic basis of their orthogonal complement. In those coordinates Q is pq plus the sum of the remaining disjoint pair products, up to an affine function (quadratics with identical polar form differ by affine terms). Translate q by ell's constant, changing Q only by an affine term. It follows that H is affinely equivalent, up to adding an affine function, to

$$
K_s(u,v,p,q,z')=(uv+p)q+\sum_{i=1}^{s-2}z'_{2i-1}z'_{2i}.
$$

These transformations preserve the actual indexed factorization: apply the same invertible linear coordinate change to L and R, absorb the translation in one of the two maps, and absorb the affine output difference into the free local A,B. Their bijectivity is preserved. Hence F is precisely the table K_s(x+y) up to independent permutations of rows and columns and independent addition of a row-only and a column-only Boolean function. Equivalently its sign matrix is equivalent by signed row and column permutations to the one canonical matrix. Conversely, any such equivalence implements F using at most s mixed gates with arbitrary local functions free: acquire uv, then (uv+p)q, and the other s-2 pair products, using the transformed split sums as inputs. Under the rank hypothesis fewer are impossible. We have proved a COMPLETE criterion at this budget for the stated table class, not a claim that arbitrary factorization equivalence is efficiently decidable. It retains the indexed maps and the composition of their common nonlinear kernel. The proof uses no imposed mixed depth and no independent materialization of any residual row.

## 3. Two explicit base tables with the same aggregate ranks

Let T0(x,y)=K_2(x+y) on four-bit x,y. Its real sign rank is ten: the sign expansion of (uv+p)q has two terms from 1+(-1)^q and eight from (-1)^(uv+p)(1-(-1)^q), with disjoint Fourier supports. Translation on the whole four-bit cube diagonalizes the sign table by Walsh characters. Its centered binary rank is six. Indeed on either side use the six functions u,v,q,uv+p,uq,vq, independent modulo constants. Expanding K_2(x+y) and subtracting its local terms yields three complementary pairs of cross products: u with vq, v with uq, q with uv+p, in both directions. This coefficient matrix is invertible, so the rank is six. Both rows and columns are distinct modulo sign: for a nonzero displacement, a q displacement introduces a nonconstant linear p term in the derivative, a nonzero (u,v) displacement with q fixed gives a nonconstant quadratic term, and a p-only displacement gives q. The absolute inner product between two distinct sign rows is eight if their displacement has q component zero, (u,v) component nonzero, and arbitrary p component; in all other cases it is zero. The six such displacements produce 16*6/2=48 unordered pairs with absolute inner product eight, and 72 with zero.

Construct a second 16-by-16 table T1 using six-bit local feature maps into F2^6. Use two-bit i,j,w and one-bit delta,gamma,q,r. Define

    a(i,j,delta,gamma)=(i,gamma,delta,i+j),
    b(w,q,r)=(w,q,r,qw).

Take the column set B to consist of all 16 b(w,q,r). For the row set A, take the following 16 a values (numbers 0,1,2 denote two-bit vectors):
- delta=gamma=0, i,j independently in {0,1,2}: nine rows;
- delta=1,gamma=0, i in {0,1}, j in {0,1,2}: six rows;
- delta=gamma=1, i=j=0: one row.

Both sets contain zero and span F2^6. For A the first group spans the independent i,j coordinates, the second adds delta and the final row adds gamma. For B the q=0 rows supply w,r, the q=1 rows supply q and the two remaining coordinates. Define T1(a,b)=a dot b. This gives a single Boolean output on four input bits per side, by indexing the sets in the displayed order (or any bijections). Center at zero: no local terms need subtracting, so binary rank is exactly six. Since each set spans and contains zero, all rows and columns are distinct even modulo sign.

To compute its real rank without numerical fitting, partition columns by q=0 or q=1. The sign row restricted to the first half is the Walsh character (i,delta) on (w,r); on the second it is the character (j,delta) with sign (-1)^gamma. Apply an invertible Walsh transform separately to the two halves. Up to a common nonzero scale, each row becomes the incidence vector of one edge between the two character-index sets, with sign on the second endpoint. Different delta groups have disjoint coordinates. For delta=0 the nine rows are the unsigned edges of K_(3,3), of rank five: a vector orthogonal to every edge has all left values equal and all right values equal to their negative, a one-dimensional orthogonal space. For delta=1 the six unsigned edges of K_(2,3) have rank four by the same argument. The additional edge with negative sign at j=0 is not in their span (its left sum differs from its right sum), raising that rank to five. Thus real rank of T1 is exactly ten, equal to T0.

But their indexed incidence differs. Distinct sign rows of T1 have absolute inner product eight precisely when their edge endpoints agree in exactly one coordinate, including delta. Rows sharing neither endpoint are orthogonal; the same endpoints with opposite sign are also orthogonal. The delta=0 group has 18 such pairs (three rows of three edges and three columns of three edges). The delta=1 unsigned group has nine (two rows of three and three columns of two), and its negative edge adds three more. Hence there are only 30 pairs of absolute inner product eight, and 90 of zero. This incidence histogram is invariant under arbitrary signed row and column permutations. The classification therefore excludes every two-mixed-gate computation of T1, despite the identical two ranks and distinctness properties of T0 and T1. A three-mixed-gate construction of T1 is immediate: pair its six binary dot-product terms into three pairs, each implemented by (a_1+b_2)(a_2+b_1) plus two free local corrections a_1 a_2 and b_1 b_2. This is the depth-one characterization of SYNCHRONIZED_DEPTH_CAPACITY.md. T0 needs exactly two mixed gates; T1 needs exactly three.

## 4. Scalable exact separation and what is charged

For every integer s>=2, extend each base table to inputs (x,X),(y,Y), where X,Y have 2(s-2) bits, by adding X dot Y to the output. Call the resulting functions F0_s,F1_s. Their domains on each side have N=4^s points. Their real sign matrices are tensor products of the base sign matrices with the full Walsh-Hadamard matrix on 2(s-2) bits, so real ranks are both 10*4^(s-2)=5N/8. Centered binary rank is additive, because the two centered tables use disjoint sets of local variables and their nonconstant row and column spaces have zero intersections (evaluate at the separate anchors). Hence both binary ranks are 6+2(s-2)=2s+2. The sign rows and columns are still distinct modulo sign: the base rows and the Hadamard rows are distinct modulo sign, and equality of two sign tensor products up to overall sign forces equality of each factor up to sign by fixing one entry of the other factor.

For pairs with differing X labels the inner product of sign rows vanishes. For equal X labels the base inner product is multiplied by 4^(s-2). Thus the number of pairs with absolute inner product N/2 is 48*4^(s-2) for F0_s and 30*4^(s-2) for F1_s. The theorem of sections 1-2 forces every at-most-s mixed-gate table with the specified hypotheses to be equivalent to F0_s (its quadratic remainder is equivalent to the indicated dot-product kernel, by a permutation of the second-side coordinates). Therefore F1_s cannot be computed with s mixed gates. The base constructions and paired dot products attain the upper bounds, giving exact costs

$$
\boxed{C_{\mathrm{mixed}}(F^0_s)=s,\qquad C_{\mathrm{mixed}}(F^1_s)=s+1.}
$$

These costs refer to the free-local relaxation, with a fixed split of 2s bits per side, no mixed-depth restriction, and all local functions permitted. The lower bounds also apply to actual mixed gates in ordinary circuits, but the matching upper bounds need not hold for TOTAL AND count. This is a necessary acquisition separation on the original mixed-gate expenditure, not the number of indexed factors exposed or materialized. It holds for arbitrarily large s, although the gap here is one gate, not a growing multiplicative or superlinear gap. Both input dimensions, both aggregate ranks and even distinct row and column counts match exactly. The canonical form retains the common composition and bijective factor maps; the incidence certificate is an efficiently specified obstruction on this family, not a general efficient equivalence test.

## 5. Exact evidence and next boundary

Run python3 research/SCC-001/indexed_factorization_replay.py, standard library, seeds 202612071..202612072. Exhaustive formal histories at s=1..3 and seeded histories at s=4,5: 886 total, 391 rank-two cases, 98 rank-one saturation cases. Compute Walsh transforms independently from evaluated gate truth tables, and check the exact rank-two exclusion and saturated derivative histogram. Construct 120 actual invertible affine normal-form changes for s=2..6, verifying 130,944 raw input evaluations and affine residuals. Verify the two exact base real ranks by rational elimination, binary ranks, row/column distinctness, incidence histograms, 256 depth-one upper construction evaluations, eight tensor family fixtures (s=2..5; direct exact real elimination for s=2,3) and eight random local-equivalence tests. PASS capture 7175afb15484434e894f8ce2db07aed9; script SHA-256 0c55a2fe17e0c4451425f9dc8d36de44748523645c17ba2c96a794f295da1e79. General results are deductive, not proof by finite enumeration or independent verification.

The next question is whether the forced canonical kernels at larger feedback ranks admit a compositional decomposition into intrinsically necessary nonlocal acquisitions. The first nontrivial saturation sector is now classified, and a concrete target with the same aggregate capacity data but incompatible indexed incidence is exhibited. Extending the result requires a budget-relative classification or obstruction for several simultaneously available feedback directions; it is not valid to multiply the one-gate gap across tensor factors without a direct-sum theorem. At larger slack the signature maps need not be bijections and the full-kernel equivalence argument ceases to apply. A successor must retain embeddings into a shared kernel, not assert uniqueness of arbitrary factors. No error-robust classification, general efficient equivalence algorithm, independent adjudication, Lean certification, novelty assessment, or unrestricted superlinear lower bound is claimed.

Boundary: ONE_FEEDBACK_SATURATION_CANONICAL_KERNEL__BIJECTIVE_INDEXED_FACTOR_MAPS__EXACT_SAME_RANK_MIXED_COST_SEPARATION__MULTI_FEEDBACK_EMBEDDING_AND_DIRECT_SUM_OPEN.
