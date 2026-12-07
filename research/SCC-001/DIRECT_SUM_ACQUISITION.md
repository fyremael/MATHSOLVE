# SCC-001: direct-sum acquisition, packing and local selector rigidity

Status: author-derived exploratory mathematics and finite exact regression, not independent adjudication, Lean certification or novelty assessment. Research base b7ce137465d11647fed040b59cbe71791a75601e. Continues [indexed factorization rigidity](INDEXED_FACTORIZATION_RIGIDITY.md), [cross-field capacity](CROSS_FIELD_FACTORIZATION_CAPACITY.md), [synchronized depth](SYNCHRONIZED_DEPTH_CAPACITY.md) and [compositional certificates](COMPOSITIONAL_CERTIFICATES.md). Boolean arithmetic, free affine operations and arbitrary local truth functions, charge only ANDs whose output depends on both contexts. No imposed mixed depth unless explicitly indicated. Direct sum means the XOR of independently indexed single-output tables on pairwise disjoint input blocks on each side; the final output remains one bit. Do not confuse this with acquiring a materialized bank or multiple output bits.

## 1. Exact nonadditivity even for individually obstructed targets

A pair of separated products can be acquired in a single mixed multiplication: ab+cd=(a+d)(c+b)+ac+bd, with a,c local to x and b,d local to y. The last two products are local, hence uncharged here. This is an actual gate packing, not a change to the cost convention. The centered binary rank of a direct sum on independent blocks is the sum of the component ranks: after anchoring at the separate origins, the component row and column feature spaces form direct sums, and the centered pairing is block diagonal. Thus the exact depth-one cost of the sum is ceil(sum_i R_i/2) by the previous rank-pair construction, where R_i denotes each centered rank. One cannot sum ceil(R_i/2) without accounting for unused slots.

We strengthen this to a counterexample in the unrestricted-depth model, where each component has a genuine extra-gate obstruction. For k>=1 let x,y each contain 2k bits and define

$$
G_k(x,y)=x\cdot y+(x_1x_2)(y_1y_2).
$$

Its centered binary rank is 2k+1, since the raw linear coordinates and the one indicated quadratic are independent on each full cube and their dot-product pairing is nonsingular. Its real sign rank is 4^k (full). Indeed on the first two bits the sign matrix is the 4-by-4 Walsh-Hadamard matrix with the (11,11) entry changed from +1 to -1. If H is this unperturbed matrix, H'=H-2 e e^T at that index, then H'v=0 implies v=2H^(-1)e(e^T v) and hence e^T v=(1/2)e^T v, giving v=0. The sign matrix on the remaining coordinates is an invertible Walsh-Hadamard matrix. The tensor product is invertible. This argument also applies at k=1.

For any history with s mixed gates the prior cross-field theorem gives real sign rank <=4^s (5/8)^(kappa/2), where kappa is the rank of its actual strictly prior mixed feedback matrix. Hence s>=k, and s=k forces kappa=0. With no feedback the centered binary rank is <=2s=2k, contradicting the extra binary direction. Conversely pair the 2k linear terms and compute the remaining product with one more gate. Therefore the minimum mixed cost of G_k, even with unrestricted mixed depth, is exactly k+1. It is the extra gate above the full sign-rank floor that is obstructed, not an artificial materialization cost.

Take b>=1 independent copies, allowing different k_i>=1, and put T=sum_i k_i. Their XOR has full real sign rank 4^T by tensor multiplication, and centered binary rank 2T+b by the block pairing. The same argument excludes s<=T. The rank-pair construction gives

$$
T+1\le C_{\mathrm{mixed}}\left(\bigoplus_{i=1}^b G_{k_i}\right)\le T+\left\lceil\frac b2\right\rceil.
$$

In particular TWO independently obstructed components have joint exact cost T+1, not T+2: the two extra products share one AND with local corrections. For arbitrary b the joint cost saves at least floor(b/2) compared with the sum of individual optimal costs. This is a growing failure of universal direct-sum additivity, including additivity of the excess above the sign-rank floor. The construction does not need feedback; it permits unrestricted reuse and so refutes an unrestricted theorem. It does not claim all such sums attain the upper bound, that the savings must arise from feedback, or that two copies of the particular earlier even-rank obstructed table necessarily share a gate. All matching costs are in the free-local mixed model, not the ordinary total circuit model.

## 2. Unconditional zero-slack rigidity of the earlier equal-rank examples

Denote the 16-by-16 canonical and obstructed base tables of INDEXED_FACTORIZATION_RIGIDITY.md by T0,T1. Both have centered binary rank six, real sign rank ten, and all rows and columns distinct modulo sign. Their individual exact mixed costs are two and three. Consider an XOR of b=b0+b1 independent blocks, b0 copies of T0 and b1 copies of T1. The sign matrix is a tensor product; each side has N=16^b=4^(2b) points. Distinctness modulo sign is preserved by tensoring: fix all but one of the other side's coordinates in an equality of sign rows up to sign, and obtain equality up to sign in each component (and similarly columns). Hence at least 2b mixed gates are necessary from injectivity of the actual signature maps into 2s raw bits. At exactly s=2b these maps must be bijections, independent of the feedback rank. The actual representation A(x)+B(y)+H(L(x)+R(y)) is consequently equivalent by signed row and column permutations to the full translation kernel H(x+y). No assumption of the earlier one-feedback saturation bound is made.

For a full translation kernel the multiset of absolute row inner products is identical for every row: the inner product of rows a,a+h depends only on h, by translation of the full column index set. In particular the number of nonzero inner products of each row with all rows, including itself, is constant. This count is preserved under signed row and column permutations and multiplies under sign-matrix tensor products. The exact base counts follow from the previous row geometry. For T0 each row has seven nonzero inner products (itself and six displacements). For T1 twelve rows have five and four rows have four; in the delta=0 K_(3,3) group every edge has four neighbors, in the delta=1 group the six unsigned edges initially have three neighbors, three gain the negative-edge neighbor, and the negative edge has three. Add the diagonal. Thus a row of the tensor sum with j of its b1 obstructed coordinates taken from the five-count rows has

$$
7^{b_0}5^j4^{b_1-j}
$$

nonzero inner products. Every j=0..b1 occurs. If b1>0 the counts differ and the full translation-kernel requirement is impossible. Consequently

$$
2b+1\le C_{\mathrm{mixed}}(T0^{\oplus b_0}\oplus T1^{\oplus b_1})\le 2b+b_1\qquad(b_1>0).
$$

For b1=0 the exact cost is 2b, and for b1=1 it is 2b+1. For b1>=2 this only excludes zero slack, even if all b1 components are individually obstructed. It is not an additive proof. The obstruction is nevertheless on actual indexed maps with arbitrary feedback, not a rank-counting argument. At positive slack the signature maps can be proper embeddings, and the full-translation row regularity need not survive restriction to their images.

## 3. Product localization: which acquired relationships can coexist?

Let X be a Cartesian product of independent blocks X_i, each with an anchor. Let V_i be any bank of centered functions on X_i (zero at its anchor), and V=span(1)+direct sum_i V_i on X. Suppose u,q,uq belong to V and u,q are independent modulo constants. Then u,q, up to their constant terms, depend on the SAME single block. To prove this, subtract their values at the anchor; the centered product is still in V because its difference from uq is affine in 1,u,q. Write u=sum u_i and q=sum q_i. For each distinct i,j, the mixed component of uq in the tensor of centered truth spaces is u_i tensor q_j+q_i tensor u_j. It must vanish (equivalently apply the rectangular second difference at the two anchors). If q has a nonzero component on two blocks, a tensor equality on those blocks implies that the corresponding u components are the same scalar multiple of the q components (including zero); comparing with these blocks forces this scalar on every block and forces zero where q_i=0. This contradicts independence. If q is supported on one block, the same equality forces u to be supported there too. This proves localization. No assumption of closure of V_i under multiplication is made; locality is necessary, not sufficient, for the product to stay in V.

For an indexed table of centered binary rank R, define its row-feature bank to be the span of its centered columns, as functions of x. (Column-feature bank is the analogous span of centered rows, as functions of y.) A separated expansion B_F=sum_(i=1)^R a_i(x)b_i(y) with R slots is rank-tight if it has the full target rank R. Then both evaluated lists are independent and span their respective banks, because the product of the two evaluation matrices has rank R. This is why identities involving individual factor functions cannot be discarded at rank tightness. In particular, if a rank-tight expansion contains a group of five independent centered functions of the form u,v,q,uq,vq (center all five), the product-localization theorem forces all five to the same block for a target whose bank is a direct sum of independent block banks. Arbitrary constant offsets of the original functions do not affect the conclusion: center u,v,q, and the centered products differ from the products of the centered functions by linear combinations of those first three, an invertible change of the five listed features.

The obstructed T1 row bank has a stronger property than the unequal row-incidence histogram. It admits NO group of five independent functions of that form. We give a small exact certificate, with the finite verification domain explicit. Its row-feature bank is the six-dimensional space of linear evaluations on the 16-point set A from INDEXED_FACTORIZATION_RIGIDITY.md (including the zero point); its paired column-feature bank is defined on B, also spanning all six bits. Write centered functions as coefficient vectors in F2^6. For each of the 63 nonzero q, let U_q={u in V_A:uq in V_A}, and P_q:U_q->U_q be u->uq (the products are ordinary pointwise Boolean products). P_q is an idempotent linear map; its image contains q. There exist u,v making q,u,v,uq,vq independent iff dim ker P_q>=2 and dim im P_q>=3. Necessity: after subtracting the image components from u,v their two kernel parts must be independent, and q,uq,vq must be independent in the image. Sufficiency: take two independent kernel vectors and two image vectors independent modulo q and add them pairwise.

The complete profile, verified by enumerating the 64 evaluations for each q, is:

| kernel dimension | image dimension | number of q |
|---:|---:|---:|
|0|2|21|
|0|3|4|
|1|1|21|
|1|2|9|
|2|1|5|
|2|2|1|
|3|1|1|
|5|1|1|

The counts sum to 63; none satisfy both thresholds. This is a complete finite certificate for this fixed 16-point base, not an empirical inference for larger b. It can be reproduced by representing each evaluation as a 16-bit mask, multiplying by bitwise AND, and performing binary elimination on coefficient vectors whose product mask lies in the lookup table of all evaluations. The replay also enumerates triples independently: zero ordered triples in the T1 row bank, 144 in its column bank, and 144 on each side of T0 (576 compatible ordered pairs of triples under the base pairing with raw factors anchored at zero). The finite one-sided obstruction combined with the general localization argument suffices below; no assumption about general algorithms for finding such triples.

## 4. An exact conditional direct-sum law with unrestricted local maps

Specify a family of common formal kernels on disjoint raw coordinate groups:

$$
H=\sum_{j=1}^{h}\left[\left(p_j+\sum_{i=1}^{r_j}u_{ji}v_{ji}\right)q_j+\sum_{i=1}^{r_j}c_{ji}u_{ji}v_{ji}\right]+\sum_{\ell=1}^{a}w_\ell z_\ell,
$$

where r_j>=1, c_ji in F2, and all displayed raw coordinate groups are mutually disjoint. Each common selector q_j may reuse the sum of r_j source products. Its cost is r_j+1 formal products; the a remaining products are independent. Let s=sum_j(r_j+1)+a, r=sum_j r_j. Grant arbitrary actual local maps L,R into these 2s raw coordinates and local output corrections A(x),B(y). No injectivity, affine, blockwise or surjectivity condition on the local maps is imposed. The restriction is the common kernel form and, separately, the rank-tightness condition below. This class includes the single-feedback normal form (even several source gates feeding one common direction) when every gate outside that support appears in the output: by the predecessor rank-one expansion and symplectic reduction of the outside quadratic sum, put its nonconstant affine feedback coefficient into one q coordinate; all source products can retain their separate output coefficients. Minimal rank-one histories have every gate outside the support in the output, since a gate neither consumed nor output could be deleted. Affine output differences are local after substitution. The general displayed kernel also permits several independent such selector groups, but it is NOT a normal form for arbitrary feedback matrices.

For one selector group of size r_j, expand in the separate x and y raw coordinates. After removing local terms, the row list consists of 4r_j+2 functions: u_i,v_i,u_i q,v_i q for each i, q, and p+sum_i u_i v_i. The corresponding column list has v_i(q+c_i),u_i(q+c_i),v_i,u_i (here each symbol denotes the column raw function), p+sum_i u_i v_i, and q in the paired order. Center the lists. Their separated products give exactly the centered expansion, by distributing the Boolean cubic terms. The remaining a pairs contribute two separated terms each. On the full formal raw cube both lists are independent: distinct linear and quadratic monomials have independent coefficients, the p coordinate distinguishes the summed-quadratic entry, and adding c_i times a linear coordinate changes no independence. Thus the number of slots is the exact formal centered rank

$$
R_{\mathrm{formal}}=4r+2h+2a=2s+2r.
$$

Actual local evaluations may collapse rank. Assume R_actual=R_formal, a genuine rank-tight factorization contract. Then every row-list feature belongs to the target row bank, and all are jointly independent. For the XOR of b0 copies of T0 and b1 copies of T1, that bank is a direct sum of b six-dimensional banks, b=b0+b1. For each selector group the centered functions q,u_i,v_i,u_i q,v_i q must localize to one common block by section 3. In particular all 4r_j+1 of these features are independent in that same six-dimensional block, forcing r_j=1. By the explicit T1 bank certificate the block cannot be a T1 block. And two selector groups cannot occupy the same T0 block: their two sets of five features would be independent in a six-dimensional space. Hence h<=b0, and r=h. Rank tightness gives 6b=2s+2h, so

$$
s\ge 3b-b_0=2b_0+3b_1.
$$

The bound is attained inside this class: use the two-product canonical kernel for each T0 and three rank-pair products for each T1, with their actual separate local maps. The combined separated expansion has full rank 6b. We therefore obtain an EXACT additive resource theorem under this specified rank-tight kernel contract, including arbitrary local mixing of the component signatures. Neither reuse of a source sum within a group nor non-blockwise preprocessing is prohibited; the theorem proves they cannot bypass the five-feature obstruction at rank tightness. The per-block charges are independently justified by the algebra of the actual factors. For two T1 blocks the unrestricted bound from section 2 is still five to six gates; this theorem excludes five gates only when the realization satisfies the stated kernel and rank-tightness hypotheses. In particular a five-gate common rank-one kernel with more than one source product has formal rank above twelve, so rank loss is a genuine remaining possibility. No general direct-sum theorem is inferred from this conditional one.

## 5. Evidence, non-vacuity and next obligation

Run python3 research/SCC-001/direct_sum_acquisition_replay.py (standard library, fixed seeds 202612073, 202612074). The script reconstructs both exact 16-point base tables, calculates their two ranks and row Gram histograms, exhausts the 63 nonzero selector profiles in the obstructed row bank, enumerates independent ordered triples and verifies the compatible canonical pairs. It checks three odd-rank full-real-rank bases, 12 joint packing cases and 2,400 point evaluations, 10 independent-block local algebra fixtures with 75,904 exhaustive product checks (504 independent localized pairs), 12,000 additional actual-bank product checks and four complete two-block tensor-incidence fixtures. PASS capture e552c6037509407792fa671f7716cf4a, SHA-256 5c059df9484923f8a723977b7206ecfbee002b4d53a8a9b5d55d61710561252a. These are exact finite tests, including a complete finite certificate for the fixed base bank, not independent mathematical attestation. A replay initially conflated vanishing cross-block components with membership in a bank not closed under local products. Corrected the implication and added full local truth-bank positive fixtures; the general theorem uses only the necessary implication. A large staging write was rejected and split without altering mathematical scope.

The unrestricted acquisition cost is subadditive, not additive, even on independent targets with a genuine per-component excess over a spectral floor. The conditional theorem gives a precise mechanism for additivity: if the actual factors are independent in the target bank, nonlocal changes of signature coordinates cannot move the required simultaneous multiplication relations across independent components. The five-feature obstruction then accumulates. The remaining task is to control the cost of rank-loss embeddings and interacting feedback groups: a factor expansion with more slots than target rank need not expose any individual slot in the target bank. It is not valid to charge each missing or hidden factor separately, since one hidden direction may participate in many products. Seek an independently provable relation between this defect, the budget and the simultaneous obstructions, or an explicit five-gate construction for two T1 blocks. No general direct-sum theorem, superlinear unrestricted lower bound, SAT separation, Lean certification, novelty assessment or independent adjudication is claimed.

Boundary: UNRESTRICTED_DIRECT_SUM_NONADDITIVITY__ODD_RANK_OBSTRUCTION_PACKING__ZERO_SLACK_TENSOR_RIGIDITY__LOCALIZED_SELECTOR_RELATIONS__RANK_TIGHT_CONDITIONAL_ADDITIVITY__RANK_LOSS_AND_INTERACTING_FEEDBACK_OPEN.
