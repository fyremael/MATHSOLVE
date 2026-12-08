# SCC M3: rank-one affinity and the failure of gate-wise Schur elimination

Continuation of CANONICAL_PROOF_SPINE.md (#1501), DETERMINANT_JOINT_DEMAND.md (#1506), and the direct restriction obligation in DETERMINANT_SYMMETRY_CEILING.md (#1517). Inspection base f48c0c071486a4ce99bdc1278dec924036391bcc. Author-derived exploratory mathematics, no independent certification or novelty claim. Fixed target binary determinant, arbitrary Boolean AND reuse, free affine operations, one output. This tranche tests a precise gate-elimination transfer, not a replacement benchmark.

## 1. Exact terminal rank-one affinity

Let F be a Boolean function on m-by-m matrices. Say it is two-sided rank-one affine if for every base A and fixed u, F(A+uv^T) is affine in v, and likewise affine in u for fixed v. Determinant satisfies this on the entire cube, not just invertible A, by the rank-one update identity. Every square minor satisfies the same property.

In fact these functions are exactly the linear span over F2 of all square minors, including the empty minor 1. Proof in the Boolean ANF: fixing u=e_i gives row affinity, so no ANF monomial uses two entries of one row. Fixing v=e_j gives column affinity, excluding repeated columns. Every remaining support is a partial matching. For two distinct rows i,j and columns a,b apply the vanishing second difference in directions (e_i+e_j)e_a^T and (e_i+e_j)e_b^T. Evaluate at bases with rows i,j zero. For any matching S avoiding these rows and columns, the coefficient of its monomial in the second difference is the sum of coefficients on S union {(i,a),(j,b)} and S union {(i,b),(j,a)}. This follows by expanding the partial-matching ANF; a monomial contributing this coefficient must use one entry from each of rows i,j, and the two new columns must be a,b. The sum vanishes. Swaps connect all bijections between a fixed row subset and column subset. Hence their coefficients coincide, giving precisely one scalar times the corresponding minor. Conversely each minor is two-sided rank-one affine: multilinearity of determinant in columns expands a rank-one update, and terms replacing two or more columns vanish by alternation. The ANF supports of distinct minors are disjoint, so the dimension is binomial(2m,m), by counting the pairs of equal-size row and column subsets.

In particular a homogeneous degree-m member with value one at I is determinant. Exact rank-one affinity together with all appropriate output data is a strong target condition. It does NOT follow that intermediate gate functions are rank-one affine. The following counterfamily tests the attempted transfer even on OPTIMAL circuits with all input directions essential.

## 2. A linear-cost rank-one-affine target

For even m define the single quadratic output

$$
Q_m(A)=\sum_{i,j=0}^{m/2-1}
(a_{2i,2j}a_{2i+1,2j+1}+a_{2i,2j+1}a_{2i+1,2j}).
$$

This is the sum of determinants of the disjoint 2-by-2 blocks in the fixed row and column pair partitions. It satisfies every two-sided rank-one affinity identity of section 1. Its polar form B, on the N=m^2 input entries, pairs each entry with the opposite entry of its block. Thus B is invertible, B=B^(-1), and equals J_m tensor J_m, where J_m exchanges each adjacent pair of coordinates. All N input directions are essential modulo affine functions.

The displayed construction costs N/2 ANDs and is optimal even with arbitrary nonlinear reuse. Indeed collect the linear input parts of the 2t actual operands of any t-gate circuit. On the kernel of this joint linear map all gate outputs are invariant under translation, by induction on the actual triangular circuit. The derivative of the output there is constant. For Q_m this forces the kernel to vanish, by nondegeneracy of B, so 2t>=N. This is the same unrestricted essential-dimension argument used in #1501. No restriction on intermediate degree is required for the lower bound.

## 3. High-rank operand planes exist in an optimal realization

A linear input form l_M(A)=sum_ij M_ij a_ij is represented by its m-by-m coefficient matrix M. Equip this coefficient space with the nondegenerate alternating dual form Omega(M,M')=M^T_flat B^(-1) M'_flat, where flat denotes the column vector of coefficients. For any symplectic basis of coefficient pairs (L_i,R_i), 1<=i<=N/2, the sum of products l_(L_i)l_(R_i) has polar B (write the basis rows as an invertible matrix S; S B^(-1) S^T=J_N implies S^T J_N S=B). It differs from Q_m only by an affine form. Consequently EVERY such choice gives an optimal N/2-gate depth-one realization with a free affine correction.

Set r=floor(m/4) and a=2r, for even m>=8. The number of matrices of rank at most a is at most

$$
{m\brack a}_2\,2^{ma}\le4\,2^{2ma-a^2}.
$$

Each column space is contained in an a-space, and each column has 2^a choices inside it. The Gaussian-binomial product bound follows from prod_(i=1)^a(1-2^(-i))>=1/4: separate the first factor 1/2 and bound the product of the remaining factors below by one minus their sum. Hence for a uniform nonzero matrix the probability of rank <=a is at most 4*2^(-(m-a)^2)/(1-2^(-N)).

Take a uniform ordered symplectic basis. The symplectic group acts transitively on nonzero coefficient vectors: extend any nonzero vector to a symplectic pair, then complete by nondegenerate orthogonal complement. Thus each L_i, R_i and L_i+R_i is individually uniform nonzero; independence of these events is not required. The union bound for the 3N/2 forms is less than one, since (m-a)^2>=m^2/4 and 6m^2*2^(-m^2/4)/(1-2^(-N))<1 for even m>=8. Therefore there is an optimal realization in which ALL three nonzero slopes of EVERY gate plane have coefficient rank >2r. This is an existence theorem on all matrix orders in the stated family, not an inference from sampled bases.

## 4. No individual gate becomes affine on any small Schur restriction

Fix 0<=k<=r and arbitrary invertible row/column changes. A Schur restriction of size k fixes an invertible k-by-k corner and both adjacent rectangular blocks, leaving an (m-k)-square block arbitrary. After basis changes its direction space is U tensor W for subspaces U,W of dimension m-k. We prove the stronger statement for ANY affine translate of ANY such tensor-product subspace. A slope l_M restricts to zero as a linear direction iff P^T M R=0, where P,R have columns spanning U,W. Removing k dimensions on the left and right lowers rank by at most 2k, by rank-nullity or by extending the bases to invertible matrices and deleting k rows and k columns. Thus vanishing requires rank M<=2k.

For the high-rank optimal circuit of section 3, none of L_i,R_i,L_i+R_i can vanish on such a restriction. The two restricted slopes are consequently independent over F2. The product of the corresponding two affine forms is nonaffine: the map to their two bits is onto, and the second difference in independent dual directions is one. This is true for EVERY individual gate, simultaneously on EVERY allowed cut, including ones chosen after examining the whole circuit. Affine offsets have no effect.

This disproves the implication that full rank-one affinity, essential input dimension, and optimality force some individual product to become affine on a small Schur cut. It is not a proof that no gates can be saved by RECOMBINING their outputs. In fact the restricted quadratic has polar (P^T J_m P) tensor (R^T J_m R); its exact cost is half the rank of this polar, by the same essential-direction argument and symplectic decomposition. The ranks of the two factors lie between m-2k and m-k (by rank loss under deletion), so the restricted optimum is at most (m-k)^2/2 and at least (m-2k)^2/2. Although no individual product is affine, a different factorization saves at least (m^2-(m-k)^2)/2 gates, with integer rounding understood. This makes the distinction between gate-wise survival and actual simplification explicit.

There is also a direct failure on rank-one fibres. For fixed u!=0, the three slope vectors of a gate in the variable v are M^T u for M=L_i,R_i,L_i+R_i. A gate becomes affine exactly when at least one is zero (two affine linear parts are then dependent). The set of nonzero u for which ANY gate is affine has size at most (3N/2)(2^(m-a-1)-1), because every matrix has rank >=a+1. Divide by 2^m-1 to bound the fraction. This tends exponentially to zero for the choice a=2 floor(m/4). For all other u, EVERY product is genuinely quadratic on A+uv^T for every A, yet the total output is affine in v. The corresponding statement holds on transposed fibres. All required quadratic defects cancel using the actual N/2 products, without further charged gates. In particular the number of rank-one directions demanding cancellation cannot by itself be charged as a number of new acquisitions.

## 5. Raw-plane masking works for the actual determinant too

The preceding counterexample deliberately has degree two, not determinant's degree m. It refutes the specified transfer from rank-one affinity, not a conjectured bound using determinant's complete output data. For the actual determinant (or any target) there is an additional representation barrier.

Given ANY triangular circuit, write a gate as uv, with affine forms in raw input and earlier gate outputs, and let alpha,beta be its raw linear coefficient matrices in that representation. For m>=8 choose raw linear masks a0,b0 with matrices A0,B0. Replace the gate by the four legal products

$$
uv=(u+a_0)(v+b_0)+(u+a_0)b_0+a_0(v+b_0)+a_0b_0.
$$

All later uses of the old output are replaced by the XOR of the four new outputs, which is free. For independently uniform A0,B0, each of the eight matrices A0,A0+alpha,B0,B0+beta,A0+B0 plus respectively 0,alpha,beta,alpha+beta is uniform on the full matrix space. The probability any has rank <=a is at most 32*2^(-(m-a)^2)<1. So all four replacement products have raw operand planes of minimum nonzero matrix rank >2r. Choose masks for each original gate in order. Remapping old gate coefficients does not change the raw coefficient part. The resulting actual circuit computes the identical target with at most four times the original gate budget; all formal raw planes survive every cut from section 4. In particular the first four products, which use only affine input forms, really are nonaffine on every such cut.

For later products the raw-plane property does NOT imply actual nonaffinity on the cut: earlier nonlinear features can cancel raw forms. Nor is the masked circuit asserted optimal. But a universal lower-bound proof on ALL size-O(N) histories cannot require a raw operand plane to lose rank on a small Schur cut merely because the terminal output is determinant. If a size-O(N) determinant circuit existed, its masked version would still have size O(N). No such determinant circuit is constructed or assumed to exist. A proof specifically about optimal circuits, or about actual algebraic dependencies after restriction, is not falsified by the masking identity. The independently optimal quadratic counterfamily additionally rules out deriving the individual-affinity claim from rank-one affinity and essential dimension even with optimality.

## 6. Disposition of the direct gate-wise route

Reject the proposed mechanism: use rank-one update affinity or small Schur cuts to force an individually affine product or a degenerate RAW operand plane in every eligible history. Sections 3-5 give a scalable counterfamily and an actual-target masking barrier. This is not the assertion that all gate-elimination methods fail. Neither the exact determinant data nor the cost of eliminating actual dependencies between several products has been bounded by this argument. In particular one must not identify the absence of individually affine gates with absence of savings: the optimal restricted cost in section 4 demonstrates otherwise.

The exact terminal classification in section 1 suggests the next specific obstruction: a single actual triangular history has to cancel all rank-one nonaffinities while retaining the top minor, and the cancellation can be highly nonlocal across its products. Investigate a target-conditioned bound on that shared cancellation, rather than a sum of separate fibre charges, a raw operand-rank test, or a requirement that intermediate gates be minors. Keep the fixed determinant benchmark, the established linear bound of #1506, and the parked spectral saturation disposition of #1517. No improved unrestricted determinant lower bound, no superlinear acquisition, no P/NP or independent certification claim.

Replay: PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/determinant_rank_one_cancellation_replay.py. Complete rank-one affinity linear constraints for orders 1..3, independent minor-basis checks; seeded symplectic-basis construction and exact polar verification, exact unions of exceptional rank-one directions, tensor-cut restriction checks; explicit Gaussian-elimination Boolean circuits at orders 8 and 10 transformed by the four-product masking construction and compared against independent determinant evaluation. Proofs, not sampling, establish the unbounded statements.

Boundary: TWO_SIDED_RANK_ONE_AFFINITY_EXACT_MINOR_SPAN__OPTIMAL_LINEAR_COST_ALL_PLANES_SURVIVE_SCHUR_CUTS__RANK_ONE_DEFECTS_CANCEL_WITHOUT_EXTRA_GATES__DETERMINANT_RAW_PLANE_MASKING_BARRIER__JOINT_CANCELLATION_COST_OPEN.
