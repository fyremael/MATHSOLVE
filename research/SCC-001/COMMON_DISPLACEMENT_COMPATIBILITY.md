# SCC-001: common-displacement compatibility and affine matching rigidity

Status: author-derived propositions and complete finite certificates in the stated domains, not independent adjudication, Lean certification or novelty assessment. Base 865dbc5e753ec6f55fc629a4e8041acd74ad7c8a. Continues INDEXED_FIBRE_OBSTRUCTION.md, HIDDEN_PRODUCT_INCIDENCE.md and FIVE_GATE_INDEXED_RIGIDITY.md. All local functions are free; actual mixed ANDs are charged. The results here concern the common signature embeddings of ANY history, even with the common kernel relaxed to an arbitrary truth function. No restriction on feedback rank or depth. The unrestricted five-versus-six interval for two obstructed T1 blocks remains open.

## 1. Exact compatibility at a fixed indexed embedding

Let F be a binary table on finite row and column sets I,J. Fix injective signature maps x:I->G,y:J->G into one binary vector space G. Ask whether there exist local corrections P_i,Q_j and an arbitrary common kernel H with
    F_ij = P_i+Q_j+H(x_i+y_j).
The gate model requires this representation with H a particular circuit kernel, but we first relax H. Define E_X(h) to be all unordered row pairs with signature difference h!=0, and E_Y(h) the analogous column pairs. Each is a matching by injectivity. Let C be the set of h present on both sides. Choose orientations e=(i,i'), f=(j,j') independently.

There are three exact levels of consistency.

(1) For every h in C and e,f, the four-corner rectangle sum vanishes. This is necessary because each common-kernel argument occurs twice. It is the predecessor shared-displacement orthogonality condition.

(2) Put D_h(e,f)=F_ij+F_i'j'. By (1) this value is independent of reversing either pair. The two cells share a signature sum, so their local correction differences must satisfy
    P_i+P_i'+Q_j+Q_j'=D_h(e,f).
Consequently D_h must be an additive row-plus-column matrix: all its own four-corner sums vanish. With fixed references e0,f0, this is equivalent to
    D_h(e,f)=u_h(e)+v_h(f),
where u_h(e)=D_h(e,f0) and v_h(f)=D_h(e0,f)+D_h(e0,f0).
These are constraints between entire matched pairs, not just between their difference vectors.

(3) Every solution for the edge differences of the local corrections has the form
    P_i+P_i'=u_h(e)+t_h,
    Q_j+Q_j'=v_h(f)+t_h,
for a single bit t_h shared on both sides for each h. Form the two graphs with all matching edges labelled by h in C, including all disconnected components. An assignment of edge differences is a vertex coboundary iff its sum on every cycle is zero: choose a spanning forest, integrate along its paths, and check its fundamental cycles. For each fundamental cycle c, write l(c) for the parity vector of its edge labels in F2^C, and w(c) for the sum of its u or v offsets. The global condition is exactly
    l(c) dot t = w(c) for all row and column fundamental cycles.
Equivalently every linear relation among these cycle label vectors must also annihilate the corresponding offset bits. A violating relation is a finite inconsistency certificate. Gauge choices made for different h cannot be selected separately.

Necessity is proved above. Conversely solve the cycle system and integrate the two local corrections. By (1)-(2), the corrected table is constant on every collision x_i+y_j=x_i'+y_j': a distinct collision has i!=i',j!=j' and their common displacement is in C. Define H on each occupied sum by that common corrected value and extend arbitrarily to G. This proves the equivalence of the three levels and existence of the relaxed representation. If H is fixed, one must ALSO require its value at one representative of each occupied sum to agree with the corrected table, using the SAME local corrections. No sufficiency for a gate-limited kernel is claimed. Testing a specified embedding is linear algebra of size polynomial in the table dimensions; finding embeddings is a separate problem.

There is an equivalent exact linear obstruction space. In F2^(I x J), let D be the span of differences of coordinate unit vectors for all equal-sum cells, and let partial send each cell unit vector to its row unit vector plus its column unit vector. Write partial for this boundary map. The obstruction space is D intersect ker partial: the target table must pair to zero with every member. Indeed the collision equations ask that the restriction of F to D factor through partial, which holds iff it vanishes on that kernel; extend the resulting functional on partial(D) to all row and column coordinates. Each sum fibre contributes dimension its size minus one. Thus the exact number of independent linear tests is
    |I||J|-|x(I)+y(J)|-rank(partial restricted to D).
Since the image has even coordinate sum separately on each side, the number is at least |I||J|-|G|-|I|-|J|+2 (or zero if this is negative). At 256 by 256 and a ten-bit lift, this is 64002. These are independent constraints on tables FOR FIXED MAPS, not independent gate expenditures or a proof of hardness for a specified target.

## 2. Both strengthenings are strict on the existing obstructed table

Use the exact base T1 coefficient sets A,B from hidden_product_incidence_replay.py, table F_ij=parity(a_i & b_j). All following lists use the established integer encoding of binary vectors, zero-based indices. The signatures are distinct four-bit vectors. These are explicit restrictions of the existing target, not full-table candidate realizations.

Witness I:
    x=[4,6,7,9,11], y=[14,4,5,8,3]
    a=[57,24,32,16,40], b=[9,2,3,1,11].
Every ordinary shared-displacement rectangle passes. At h=13 the row pairs are (0,3),(1,4), the column pairs (0,4),(2,3). Their diagonal matrix is [[0,1],[0,0]]. Its parity is one, so (2) fails even with arbitrary H.

Witness II:
    x=[13,8,2,14,4], y=[12,8,15,5,14]
    a=[8,25,2,49,12], b=[63,11,2,55,29].
Shared labels are 3,6,9,10. Both (1) and (2) pass. With references the lexicographically first pairs, the row cycle 0-3-1-2-4-0 has labels 3,6,10,6,9 and offset sum one. The column cycle 0-2-3-0 has labels 3,10,9 and offset sum zero. Their label parity vectors coincide. Thus the SAME three t bits would need to sum to both one and zero. This excludes the embedding independently of the common kernel. A direct sum of the five equal-sum cell-pair equations on these edges also gives 0=1, with the h=6 column pair occurring twice. These witnesses show why independently admissible displacement tests cannot replace the globally consistent embedding problem.

## 3. Affine rigidity of a shared displacement

Suppose the centered target has a nondegenerate bilinear feature presentation a_i dot b_j on F2^r (allowing arbitrary local additions). Let I_h,J_h be all endpoints of the two h-matchings, and let tau,sigma exchange partners. Define E_h as the direction space of the affine hull of (a_i,a_tau(i)) for i in I_h, and L_h as the direction space of the affine hull of (b_j,b_sigma(j)) for j in J_h. Use the direct-sum pairing on F2^r x F2^r. If the two local consistency levels hold, the diagonal matrix is additive on ALL ordered matched pairs by orientation independence. Local additions have additive diagonal contributions. Its centered differences are exactly the pairings of the two direction spaces. Hence
    E_h orthogonal to L_h,    dim E_h+dim L_h<=2r.
The individual four-corner rectangle condition alone only pairs ordinary displacement differences and does not imply this condition (Witness I). The two projections of E_h onto F2^r both have dimension r_X(h), the affine dimension of the matched row feature endpoints. Analogously both projections of L_h have dimension r_Y(h). In particular their excess dimensions over r_X(h),r_Y(h) have sum at most 2r-r_X(h)-r_Y(h).

If both endpoint sets affinely span F2^r, both paired spaces have dimension at least r. Orthogonality forces each to have dimension exactly r. Their first projections are isomorphisms, so the paired affine hulls are graphs of affine maps
    a_tau(i)=M a_i+c,    b_sigma(j)=N b_j+d,
with M,N invertible by the second projections. Orthogonality gives M^T N=Id. Applying the involutions twice on their full-affine-span endpoint sets proves the maps themselves are affine involutions. For distinct target feature vectors the maps act without fixed points on the matched endpoint sets. Thus sufficiently rich matched subsets must admit mutually adjoint affine involutions, regardless of whether the unknown raw signature maps themselves are affine. This transfers the actual common-displacement constraint to a target-intrinsic finite geometry problem.

## 4. A quantitative partial-matching obstruction for T1

For the base sets A,B of T1 (16 distinct anchored spanning points each in F2^6), let d_A(h)=|A intersect (A+h)| and let s_A(a)=sum_(z in A) d_A(a+z). The latter is the number of ordered triples in A with sum a, preserved by every affine automorphism of A (three copies of an affine offset sum to that offset). Exact enumeration gives the score classes 136 (12 points), 94 (3 points), 46 (one point, coefficient 12). For b independent T1 blocks, scores on A^b factor multiplicatively; hence (12,...,12) is the unique minimum. An affine automorphism must fix it. Every nonzero shared displacement with a full row matching therefore has matched column features in a proper affine subspace, by section 3. The nonzero-character sums on B have absolute values zero (51 characters) and eight (12). They multiply across blocks, so every proper affine hyperplane of B^b contains at most 3*16^b/4 points. Thus
    full row matching implies |J_h|<=3*16^b/4.
Unlike the earlier no-common-period theorem, this bounds partial opposite matches too.

For b=2 we can even allow two omitted row endpoints. Write S=A^2 in F2^12 using low/high six-bit encoding. The nonzero-character sums on A have maximum absolute value 14, and product factorization implies at most 240 of the 256 points of S lie in any proper affine hyperplane. Therefore every 254-point subset T of S spans affinely. We show none admits a fixedpoint-free affine involution.

For every omitted unordered pair p,q, compute scores on T=S minus {p,q} by the exact inclusion-exclusion identity for retained a:
    s_T(a)=s_S(a)-3(d_S(a+p)+d_S(a+q))+6+6*1_(a+p+q in S).
Indeed fixing one removed entry of an ordered triple leaves d_S possible pairs; fixing two entries leaves one possible third, with two equal and two distinct ordered choices. The triple-removal term vanishes since a is retained. An affine involution acting freely must give even multiplicity to every invariant score class. Among all binom(256,2)=32640 omitted pairs, 32631 have an odd score class and are impossible. The nine remaining pairs each omit 780 (=12+64*12) and one of 130,162,178,2178,2210,2226,3202,3234,3250. The score test alone does not exclude them.

For these nine perform a complete finite search for a fixedpoint-free affine involution. Encode a point a as the augmented vector (a,1) in F2^13. Maintain the full table P of a partially specified injective linear map on the span of assigned augmented points, initially {0->0}. Choose a retained point outside the current domain. Every possible affine involution must map it to a retained point of the same invariant difference profile, not itself and outside the current image span. Here the difference profile at a is the histogram of d_T(a+z) over z in T. If the chosen point is already in the image, its preimage is forced by involutivity. Test its difference multiplicities with all already assigned retained points. For each surviving image b, extend the linear map by P(a+x)=b+P(x) for all old span vectors x. Require membership in T to agree in both directions for all newly mapped vectors, preserve profiles and forbid fixed points on T; require involutivity wherever a second application is defined. These are all necessary constraints on any extension, and every candidate image is tried. All T have full augmented span, so any surviving complete branch would be a verified affine involution. No branch survives. Exact search node counts for the nine pairs are at most eleven each. This is finite exhaustive search over affine involutions after incidence reduction, not a heuristic rejection of arbitrary signature maps.

Consequently, for ANY injective common-kernel embedding of T1 XOR T1, and ANY nonzero shared raw displacement h,
    |I_h|>=254  implies  |J_h|<=192.
If the contrary holds, both matched feature sets span affinely (the row maximum hyperplane size is 240 and the column maximum is 192), so section 3 would induce a forbidden affine involution on all 256 or on 254 row endpoints. The bound counts matched vertices, not pairs; 254 row vertices are 127 pairs. This excludes additional high-overlap candidate embeddings independently of the kernel's spectrum, rank loss or feedback. It does not exclude smaller overlaps, which can occur even in dense signature sets, and does not imply all five-gate descriptions fail.

## 5. Exact evidence

Replay with PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/common_displacement_replay.py. Exhaustive direct-versus-structured consistency checks on 8,192 tables, 1,200 seeded comparisons (including exact positive controls), two strict T1 witnesses, 85 small full-span even affine-involution cases compared with direct enumeration, base character spectra and additive scores, 20 independent direct recomputations of the deletion formula, all 32,640 omitted row pairs, and complete search of the nine residual exceptions. Seeds 2026120802/03. The complete finite certificates settle their enumerated domains; the proofs give the general deductions. They do not certify the mathematical claims independently.

## 6. Scope and successor

The complete global cycle test is an exact feasibility criterion for FIXED injective maps and an arbitrary kernel. The paired-affine test exposes intrinsic target geometry and produces an unconditional restriction on each high-overlap shared displacement. Neither asserts that a suitable embedding exists, or that an arbitrary relaxed kernel has small gate cost. The next task is to constrain the simultaneous partial matchings for the many lower-overlap displacements, using the common cycle equations together with actual gate-kernel values; do not treat independently chosen pair-span spaces as an embedding. The unrestricted five-versus-six interval remains open. No independent certification or superlinear complexity claim.

Boundary: EXACT_COMMON_DISPLACEMENT_CYCLE_COMPATIBILITY__STRICT_TARGET_RESTRICTION_WITNESSES__PAIRED_AFFINE_INVOLUTION_RIGIDITY__NEAR_FULL_MATCHING_EXCLUSION__GENERAL_INDEXED_EMBEDDING_OPEN.
