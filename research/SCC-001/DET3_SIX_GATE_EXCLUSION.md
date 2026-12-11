# SCC finite calibration: exclude the remaining six-AND determinant feedback sector

2026-12-11 UTC. Continuation of DET3_FEEDBACK_RANK_EXCLUSION.md (protected inspection base 773d472743d584eb4a458b28857c5839b5decd97), DET3_FOUR_SOURCE_NESTED_EXCLUSION.md (#1575), DET3_DEPTH_TWO_EXCLUSION.md (#1570) and DET3_EXACT_CALIBRATION.md (#1569). Author-derived proof with exact finite lemmas, not independently adjudicated or formally certified; novelty unassessed. Model: exact Boolean 3-by-3 determinant, unrestricted triangular XOR-AND computation, free affine operations.

**Theorem (author proof).** No six-AND circuit computes the binary determinant of order three. In conjunction with the previous unrestricted lower bound six and verified eight-AND witness, this improves the interval to 7<=C_times(det3)<=8. The seven-gate case is not resolved. We use the protected predecessor theorems as lemmas, not an inference from SAT timeouts or independent certification.

## 1. Actual common lift and arithmetic

By DET3_FEEDBACK_RANK_EXCLUSION.md every hypothetical six-gate history has feedback rank three, at least one feedback pair of rank two, and at most three affine-operand gates. Let M:F2^12->F2^9 be the common frequency projection of rank nine, D the strictly triangular rank-three feedback map, K=ker M, U=im D, K0=K intersect ker D, and J=D(K). Put d=dim K0, so dim K=3 and dim J=3-d. The last gate has output coefficient one (minimality), so the inactive label I never includes position six. The eligible labels form an affine 3-flat A+U in the first five label coordinates; the exact equations for a formal frequency z are Dz=A+I and z_i=0 for inactive pairs i in I. A is the first-five-coordinate part of 1+c for the output mask c. For a fixed frequency, a valid lift with inactive label I contributes

$$
2^{|I|}(-1)^{Q(z)}
$$

to the scaled numerator Z=2^6 W_det. The common phase Q has polar equal to the direct sum of six standard alternating pair forms (the quadratic terms are the products of the two bits in each pair; affine terms permitted). This is the exact signed common active-set lift from the predecessor, not separate fits. The output affine frequency translation and constant sign can be removed: the target bit-two cubic symbol is unchanged by translation or sign.

For the target, the scaled spectrum is everywhere 2 modulo 4 and bit two (position two, starting at zero) is 1+det3(B), by the exact target spectrum in DET3_FEEDBACK_RANK_EXCLUSION.md. The syndrome partition by Dz modulo J has 2^d cells, affine codimension d in frequency space. On each cell fix one reference flag and an affine section z(w)=z0+B w, with image direction complementary to K0 inside ker D (dimension 9-d). Every other flag label on the same cell has an affine reference section z(w)+h for one fixed h in K; all lifts on that flag are z(w)+h+k, k in K0. This uses a single common section, so sign changes and carries can be compared.

Write delta_i=3-rank(D with pair i deleted). The coordinate pair forms restricted to ker D span a subspace E_i of its dual of dimension b_i=2-delta_i (the arbitrary value on pair i extends iff D_i of that value lies in the span of the other pairs). More generally for any set I of positions let b_I=dim sum_(i in I) E_i, and p_I be the rank of their coordinate restrictions on K0. The valid lifts for label I, if nonempty, project to an affine subspace in its cell of codimension b_I-p_I. Every frequency on this support has 2^(d-p_I) valid lifts, forming an affine translate of the kernel of those restrictions in K0. This follows by linear elimination in the one flag space. In particular if p_I=d the packet has unique lift on its support and its sign is a quadratic function there. Every affine support indicator of codimension b has degree <=b, with leading symbol the decomposable volume of its independent normals. All labels with weight >=3 contribute zero modulo eight.

We use the predecessor exact cubic restriction lemmas: no two independent affine constraints suppress the cubic determinant; on EVERY affine hyperplane its cubic symbol H_a has zero contraction radical, and cannot have the form D3+Q2 wedge l with D3 decomposable cubic (possibly zero), Q2 a two-vector and l a linear form. The latter follows from the uniqueness of cubic-killing 3-space extension of each 2-plane (#1575 section 1). Affine offsets do not change cubic symbols. These lemmas are essential, not assertions about arbitrary cubic functions.

## 2. Exclude nontransverse kernels: d=3 and d=2

If d=3, there are eight syndrome cells. Only weight-zero and weight-one labels can contribute to bit one, and there are at most six such labels (one empty and five singletons), each in one cell. Full bit-one support is impossible.

For d=2 there are four cells of codimension two. On each cell we prove bit two is quadratic, contradiction. Work throughout with integer signed sums modulo eight, and denote the bit positions by zero, one, two. For the all-active packet there are four lifts with signs from a quadratic function on the two-dimensional K0. If its polar is nondegenerate, the sign sum is always +/-2, with sign quadratic in w: in a basis of K0, the function on it is xy plus two affine-in-w coefficients times x,y and a common quadratic constant; summing signs gives twice a sign of the constant plus the product of the two coefficients. Thus bit one is constant one and bit two quadratic. If the polar is zero, the sign sum is zero or +/-4 according as its two affine-in-w linear coefficients fail or both vanish. Bit one is zero and bit two is the indicator of these two affine constraints, of degree <=2.

For a singleton I, consider p=p_I in {0,1,2} and b=b_I<=2. If p=2, b=2, its support is the whole cell, there is one lift, contribution +/-2 with quadratic sign. If p=1, support has codimension b-1<=1; the two signs agree exactly when an affine condition holds, and the scaled sum contributes bit two equal to the support indicator times this agreement indicator (degree <=2), bit one zero. If p=0, support has codimension b<=2, with four lifts. Bit two of twice their signed sum is the parity of the number of negative signs. This parity is constant on the support, the quadratic polar coefficient of the common phase on K0. Hence bit two again has degree <=2 and bit one zero. Every weight-two packet contributes bit two only if the number of lifts is odd, that is p_I=2; its support codimension b_I-2<=2. Otherwise its contribution is zero mod eight.

All contributions are even, and their bit-one values are constant on the cell. Therefore the carries from adding bit-one values into bit two are constant, not new cubic terms. The total bit two is quadratic on every cell, contradicting the cubic restriction lemma.

## 3. Exclude d=1: one common polar and a finite label census

There are now two hyperplane cells. Let k be the nonzero generator of K0. In a cell use the common quadratic sign gauge (-1)^Q(z(w)), so bit two of the total changes by Q(z(w)) because Z=2 modulo 4. This cannot change its cubic symbol. Write L for the linear part in w of the polar B_Q(z(w),k). In the gauged representation, the sign exponent for a lift z(w)+h+lambda*k is

$$
Q(z(w)+h)+Q(z(w))+
\lambda (Q(k)+Q(0)+B_Q(z(w)+h,k)).
$$

The first difference is affine in w; the second parenthesis has the SAME linear part L for every label.

For the all-active packet, bit one is the affine sign-agreement indicator of the two lifts, and gauged bit two is its product with an affine sign, of degree <=2. For a singleton with p_I=1 its support indicator has degree <=1, the unique valid lift uses lambda affine on that support (extend affinely to the cell), and its contribution to bit one is the support indicator. The cubic part of gauged bit two is a multiple of L in the exterior algebra, from the product of the support indicator and lambda*L. For a singleton with p_I=0, bit one is zero, and bit two is the support indicator of degree <=2 times the agreement indicator with linear part L, so again its cubic part is divisible by L. The bit-two carries from adding all bit-one values have degree <=2 since bit-one values are affine: for a sum of bits the carry into the next bit is their elementary symmetric polynomial of degree two. No bit-zero carry occurs. A weight-two label contributes only its support indicator to bit two if p_I=1, with codimension b_I-1<=3; otherwise it is zero. Its cubic part is decomposable or zero. The common sign gauge does not alter bit two of a multiple of four.

Thus on either cell the cubic part must have the form L wedge Q2 plus a sum of at most as many decomposable cubics as there are eligible weight-two labels in that cell. In particular any cell with at most one such label contradicts the predecessor hyperplane lemma.

The remaining finite combinatorial possibility is narrow. For each 3-space U of F2^5 (155), each of its four affine cosets, and each 2-space J in U (seven), partition that coset into its two J-cosets. There are exactly 4340 partitions. Both cells must contain a label of weight at most one for full bit-one support; 1365 pass this test. If neither cell has at most one weight-two label, the ONLY profile is exactly one low label and two weight-two labels in EACH cell. There are 120 such partitions. This assertion is an exhaustive exact small census, implemented using canonical binary elimination and set enumeration in the replay. No symmetry reduction or sampling.

In that exceptional profile each cell has just one low label; its packet must supply bit one identically one there. For a singleton that means p_I=1 and full support, thus +/-2 with quadratic sign (even without gauge). For all-active it means the two signs always agree, also +/-2 with quadratic sign. No other packet supplies bit one. Therefore the entire cubic part on that hyperplane is a sum of at most two decomposable cubics, supported on at most six linear forms in an eight-dimensional dual. Its contraction radical is nonzero, contradiction. All d=1 cases excluded.

## 4. Transverse d=0: an exact three-case classification

It remains K intersect ker D=0, equivalently D restricted to K is an isomorphism onto U. There is just one syndrome cell. Every flag space projects bijectively to frequency space, so every viable packet has one lift at each supported frequency. The all-active label must be absent, since its presence would give odd bit zero. The singleton packets supply bit one as the XOR of their support indicators. For any eligible singleton with delta_i=0 its two coordinate conditions are independent on ker D, so it is necessarily viable. A viable singleton with delta=0,1,2 occupies respectively a quarter, half, or all frequencies.

We first strengthen the loss sum bound. The predecessor establishes sum_i delta_i<=3, with equality implying U is the direct sum of the individual pair images, each of rank delta_i. If equality holds, the only partitions into nonzero losses (each <=2) are 1+1+1, all feedback pairs of rank <=1, or 2+1, at most two nonzero feedback pairs. Both are excluded by the predecessor: at least one rank-two pair, and at most three affine-source gates (if D_i=0 both operands affine). Hence sum_i delta_i<=2.

The six E_i span (ker D)^* of dimension nine. Their common relation defect, dimension of the kernel of the map from their external direct sum to their sum, is

$$
\sum_i b_i-9=3-\sum_i\delta_i.
$$

Any subcollection has defect at most this. Let q,p,z count viable singleton packets of delta 0,1,2 respectively. The bit-one identity implies the sum of the q decomposable quadratic leading symbols of the quarter indicators is zero. If q>0, the formal sum on 2q independent variables has polar rank 2q. Restriction to the image of the actual forms loses at most twice the relation defect (restrict a bilinear form to a codimension-c subspace; its rank falls by at most 2c). Thus q<=3-sum delta. Also q cannot be one, since a single quarter indicator has nonzero quadratic leading symbol. Full coverage implies q+2p+4z>=4 by adding support sizes, even if they overlap. If z>0 then sum delta=2 and necessarily q=p=0 and z=1. There can be no other eligible singleton, all remaining losses zero and all eligible delta-zero viable. If z=0 and p=0, coverage q>=4 contradicts q<=3. If p=1, q>=2 and q<=2, so q=2 and sum delta=1. If p>=2 then p=2, sum delta=2, and q<=1 implies q=0. In either non-full case all losses are used by viable packets, so every other eligible singleton (delta zero) would be viable; there are none. This is the complete list:
- A: one eligible singleton, delta two, full support.
- B: two eligible singletons, each delta one, complementary halfspaces.
- C: three eligible singletons, two delta zero and one delta one, partition into two quarters and a half.

All share the same actual coordinate spaces E_i and same signed phase; no independent signature fits. The replay also enumerates all loss profiles with the necessary conditions above, yielding 45 index-labelled surviving profiles before the final contradictions.

## 5. Exclude all three transverse cases

As before apply the common quadratic sign gauge from a reference section. Here any label's lift is z(w)+h, so every gauged singleton sign is affine in w. Weight-two packets contribute their affine support indicators to bit two, zero if empty, independently of sign. Higher weights irrelevant. Carry terms from singleton bit-one indicators are their pairwise products.

### Case A: one full singleton

Its coordinate space E_i is zero and every other pair has two independent coordinate forms. The five other pairs have exactly one common linear relation R among their ten forms. This relation meets at least two pair blocks, since each pair is independent. The full singleton has affine gauged bit two, no carry. A double-label packet involving i has degree <=2. For double labels among the five full-rank pairs, a rank-four support indicator has quartic symbol the exterior volume of its two pairs. In the formal ten-dimensional space, the ten two-pair volumes are independent. In the quotient by R a sum of them vanishes iff its wedge with R vanishes. For a selected volume and a block outside its pair set meeting R, the wedge has block multidegree (2,2,1) at the selected pair blocks and outside block. No other selected volume can cancel it. Thus the kernel is exactly the span of volumes whose two blocks contain the whole support of R. There is at most one such pair; it is individually zero in the quotient and its actual normal rank is three. The replay verifies this kernel for all 1008 nonzero relations meeting at least two of the five blocks.

As the target has degree three, every rank-four term must be absent: distinct surviving quartic symbols are independent. Thus at most one double-label packet can supply a cubic term, and that cubic is decomposable (an affine codimension-three indicator). The other terms have degree <=2. A nonzero decomposable cubic is killed by one linear constraint, impossible for H. Case A excluded.

### Case B: two complementary halfspaces

The two rank-one E_i must have the same nonzero linear normal L, because their indicators XOR to one. This duplicate exhausts the one-dimensional global relation defect. The four other E_j are independent two-planes, independent also of the shared line. The singleton gauged bit-two terms are products of affine functions, and their carry is quadratic (indeed their supports are disjoint). For doubles involving one of the halfspace positions, the only possible cubic symbol is divisible by L; involving both, degree <=1. The remaining double labels have independent quartic volumes of pairs in the direct sum of the four two-planes. The required absence of quartics excludes all such contributions. Hence the entire target cubic is divisible by L, so fixing one affine constraint suppresses it, contradiction.

### Case C: two quarters and a half

The two quarter leading symbols must be equal and nonzero, so their two-dimensional normal spaces coincide, say E. This equality exhausts the global relation defect two. Total support measures sum to one; since the XOR is one everywhere, the three supports are a disjoint partition. The quarter indicators are distinct affine cosets determined by the two normals in E. The half indicator is their complement and therefore depends only on the same two normals; its nonzero linear normal lies in E. The subcollection of the two quarter normal spaces and half normal space would consequently have relation defect (2+2+1)-2=3, exceeding the global defect two. Contradiction. This excludes Case C at bit one alone.

All possible d=0 cases are now excluded. Combining sections 2-5 with the protected exact rank-three necessity gives the claimed unrestricted lower bound seven. It uses the target's actual spectral arithmetic at bits one and two and its exact cubic restriction geometry in the SAME common lift. The phase gauge only removes a quadratic, carries are explicitly accounted for, and no efficient evaluation of Walsh spectra is assumed.

## 6. Exact evidence and disposition

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/det3_transverse_kernel_replay.py (standard library only). Exact PASS capture 1bb12867d2904e71b01820728ffd43a0; script SHA256 f9e23d2ee0cc0c9ae00a4b9611350660e641b73da8074c26ae2793a0e172c7a0. Full 4340 affine label partitions, 1365 passing both-low test, 120 exceptional profiles; 45 index-labelled transverse loss profiles, all 1008 five-block one-relation exterior kernels; 128 sampled actual triangular rank-three D and frequency kernels with d=1,2, 384 syndrome cells, 106 d1 common-polar checks, 158 d1 double-packet checks, 236 d2 packet-degree checks, plus cell-wise carry identities. The label census is exhaustive and used as a finite lemma. The sampled signed-packet replays are regression, not proof by sampling; the packet and transverse exclusions have the symbolic proofs above. Predecessor geometric and feedback-rank lemmas are prerequisites; protected merger and author-side replay are not independent adjudication.

Result: unrestricted det3 interval improves from [6,8] to [7,8]. No claim of exact optimum, novelty, independent certification, superlinear general determinant bound or P/NP separation. The seven-gate problem is the next mathematical target, after independent scrutiny of the six-gate exclusion. It has spectral slack two rather than one, so the present two-plane arithmetic argument must not be applied unchanged. No new general framework or public exposition.

Boundary: DET3_ALL_SIX_GATE_FEEDBACK_RANK_THREE_EXCLUDED__COMMON_POLAR_AND_TRANSVERSE_RELATION_DEFECT__UNRESTRICTED_LOWER_SEVEN_AUTHOR_PROOF__SEVEN_OR_EIGHT_OPEN.
