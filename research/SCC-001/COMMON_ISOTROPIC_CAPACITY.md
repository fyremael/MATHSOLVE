# SCC-001: common isotropic capacity and robust joint output demand

2026-12-05. Author-derived exploratory result and exact finite fixture. This is a deliberately restricted MULTI-OUTPUT side test of the transferable necessity/capacity architecture, not a replacement of SCC's one-output target or a SAT lower bound. Uses the same unrestricted binary AND reuse and free affine operations of SCC-001 #1309, with a shared vector-valued output interface. Related protected SCC evidence at a19816b298c28cc71aa1062f5f0eef1f4f8dc449 includes CONSTRAINT_POLAR_RANK.md (different polar forms on feature constraints), JOINT_COMPATIBILITY_DEFECT.md (joint linear admissibility), SPECTRAL_PARITY_GEOMETRY.md (one-output packet conditions) and COMMON_FEEDBACK_RANK.md (shared triangular coefficients). The present quantity is a target-side family of quadratic polar forms on the actual input space, not those feature-constraint forms. No priority or novelty claim for affine restrictions or multiplicative complexity methods.

## 1. Model and a necessary shared affine partition

Let E=F_2^n. A legal t-gate circuit computes arbitrary Boolean functions from inputs, constants, free affine combinations, and t charged products of two available functions. Gate values can be reused without limit; each of l outputs is any affine combination of all available features. Every such circuit admits a partition of E into nonempty affine subspaces of codimension at most t, on each of which ALL outputs are affine simultaneously.

Proof: start from the single cell E. Suppose all available functions are affine on each cell after j products. On each cell the next two operands are affine. If the first is constant, its product with the second is affine and the cell need not be split. Otherwise split the cell into the two affine level sets of the first operand, each of codimension one inside the cell. On each child the product is affine, and every old feature remains affine by restriction. Both nonempty children cover the parent disjointly. Thus after t products there are at most 2^t cells, each codimension at most t. Free affine combinations preserve this property. This proof does not assume the intermediate functions are quadratic, or charge separately for multiple consequences of one product.

For quadratic targets q_1,...,q_l define alternating forms

$$
B_i(u,v)=q_i(u+v)+q_i(u)+q_i(v)+q_i(0).
$$

These are bilinear over F_2. An affine translate of a linear subspace U supports an affine restriction of q_i if and only if B_i vanishes on U times U: the polar identity is independent of translation, and a function of degree at most two with zero polar is affine.

Define d_common to be the largest dimension of a linear U isotropic for ALL B_i, i.e. every B_i restricts to zero on U times U. If the circuit exactly computes all targets then every cell direction in its shared partition is such a U. Since the cells have dimension at least n-t,

$$
t\ge n-d_{\mathrm{common}}.
$$

This is a demand derived from the targets, independent of the circuit; each charged product spends at most one codimension on any path. Shared reuse is handled by the partition induction, not presumed absent. A collection of independently chosen maximal isotropic subspaces for different outputs does not provide the required common subspace.

## 2. Robust obstruction under approximation

For a quadratic q on a d-dimensional affine cell with polar rank r, its correlation with any affine function ell on that cell is at most 2^(-r/2) in absolute value. For completeness let S=E_u (-1)^(q(u)+ell(u)) in coordinates on the cell. Squaring and substituting h=v+u gives

$$
S^2=\mathbb E_h(-1)^{q(h)+q(0)+\ell(h)+\ell(0)}
      \mathbb E_u(-1)^{B(u,h)}.
$$

Here q and ell are pulled back along the cell parametrization. The inner average is one if h belongs to the radical of B and zero otherwise. Hence S^2<=2^(-r). This argument is valid for rank zero and for degenerate forms; no asymptotic or independence assumption is used.

For a declared budget t<n define

$$
r_t=\min_{\dim U\ge n-t}\max_i \mathrm{rank}(B_i|_{U\times U}).
$$

Every cell direction of every t-gate circuit obeys that condition. On each cell there is an output coordinate with rank at least r_t; its disagreement with the circuit's affine restriction is at least (1-2^(-r_t/2))/2. Joint disagreement (at least one incorrect output) is no smaller. Averaging over the actual cell masses, which sum to one, yields the uniform bound

$$
\Pr[F(x)\ne(q_1(x),\ldots,q_l(x))]
\ge \frac{1-2^{-r_t/2}}{2}.
$$

No accumulation penalty appears because the cells partition the input, and each bound concerns the same circuit, not an independently chosen representation. If t<n-d_common, then r_t>=2 by evenness of the rank of an alternating form. Thus EVERY such circuit makes joint error at least 1/4 under uniform inputs, not merely one error somewhere. The bound is on vector-output disagreement, not mean coordinate error (the latter is at least this bound divided by l). For t>=n the trivial r_t=0 bound is used. This robustness is a transfer of the architecture (independent demand, composition, quantitative gap), not a claim that RH arithmetic estimates imply a computational theorem.

## 3. Explicit six-input separation

Take three targets on coordinates x_0,...,x_5:

$$
\begin{aligned}
q_1&=x_0x_3+x_1x_4+x_4x_5,\\
q_2&=x_1x_3+x_1x_5+x_2x_4,\\
q_3&=x_0x_1+x_1x_5+x_2x_5.
\end{aligned}
$$

Their polar matrices have ranks 4,4,4 respectively. All seven nonzero linear combinations have ranks 4,4,6,4,6,4,6 in binary mask order 1,...,7. The quadratic coefficient masks are linearly independent, so the output-span lower bound is three, and the maximum scalar quadratic half-rank lower bound over ALL linear combinations is also three. These two tests do not exclude a common three-gate implementation.

There is a common two-dimensional isotropic subspace spanned by e_0,e_2. The exact finite replay establishes that none of the 1,395 three-dimensional subspaces is common isotropic. Here is the exhaustive certificate contract. Enumerate every ordered-by-integer independent triple a<b<c of nonzero six-bit vectors; discard a xor b=c. Its seven nonzero span elements identify the subspace uniquely. Deduplicate the sorted tuple. Every three-space has exactly seven nonzero elements, and every such subspace has independent triples; counting ordered bases gives (63*62*60)/(7*6*4)=1395. For each space choose two distinct nonzero elements a,b and the first c outside their span. Evaluate all nine pair tests B_i(a,b), B_i(a,c), B_i(b,c) exactly as binary sums of coordinate cross terms. At least one test equals one in every space. Bilinearity makes these basis tests necessary and sufficient. This is a finite exhaustive certificate, not a random scan; the count and every comparison are replayed by the accompanying script.

Consequently d_common=2: every larger common isotropic space would contain a common three-space. Thus any exact implementation requires at least four AND gates. Any circuit with at most three ANDs has joint disagreement at least 1/4. Six gates suffice by rewriting q_1=x_0x_3+x_4(x_1+x_5), q_2=x_1(x_3+x_5)+x_2x_4, q_3=x_0x_1+(x_1+x_2)x_5. The exact optimum is NOT established: 4<=C<=6. The upper bound is replayed on all 64 inputs. The new test beats both the scalar rank and output-span bounds on this fixture.

## 4. What has and has not transferred

For one quadratic output d_common is its ordinary maximal isotropic dimension n-rank/2; the new exact bound then reduces to the usual polar-rank argument. The joint theorem is nontrivial only when the target supplies multiple shared constraints on one circuit. It is not legitimate to split an arbitrary single output into convenient auxiliary outputs and charge the original circuit for computing those outputs.

A route towards the canonical SCC single-output problem would need to derive, from the target alone, a family of simultaneous restrictions or derivative obligations that is necessarily available in every actual circuit partition. The multi-output result does not provide that bridge. A second question is whether one can find explicit growing families with a lower common-isotropic dimension bound that beats scalar rank/output-span estimates and admits an efficient target-side certificate. Even the maximal possible codimension is at most n; this particular invariant cannot by itself prove a superlinear (let alone superpolynomial) lower bound in the number of input bits.

Replay: python3 research/SCC-001/common_isotropic_capacity_replay.py. Exact finite tests cover the full 1395-space certificate, seven scalar ranks, 64-input upper-bound witness and affine-correlation bound on all 3-space basis cosets for the three target quadratics. These are author-side finite verification, not Lean certification or independent-system adjudication. The proof of the unrestricted gate partition and correlation bound is mathematical and does not depend on the finite enumeration.

Boundary: SHARED_AFFINE_PARTITION__COMMON_ISOTROPIC_DEMAND__ROBUST_MULTI_OUTPUT_SEPARATION__SINGLE_OUTPUT_TRANSFER_OPEN.
