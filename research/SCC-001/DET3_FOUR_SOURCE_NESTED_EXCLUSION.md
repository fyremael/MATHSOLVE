# SCC finite calibration: exclude four affine-source gates and two nested gates for det3

2026-12-10. Continuation of DET3_DEPTH_TWO_EXCLUSION.md, protected merge d81e2dbf0dc8e3b76fe50e3374dd47f2bf7e85fb; base 3c97daa94498d879ff0323712837f32befa95a58. Author-derived proof using exact finite lemmas; no independent adjudication, formal certification or novelty assertion. The unrestricted six-gate budget is not resolved. We exclude ALL <=6 gate histories with >=4 affine-operand gates, regardless of their ordering or terminal nonlinear dependencies. The prior depth-two theorem handles the nonnested case and >=5 source gates. Normalize by removing redundant gates, moving affine-operand products to the beginning, and absorbing affine corrections in all readouts. This is legitimate because affine functions of raw input are free.

## 1. Hyperplane obstruction and independent triple

Use H for the degree-three exterior symbol of det3; prior all-plane census proves that no two linear constraints kill H, and each two-plane extends to at most one cubic-killing 3-space. For every nonzero hyperplane normal a, denote its restricted cubic symbol by H_a, in the exterior algebra of the eight-dimensional quotient of the input dual by a. Affine offsets do not change H_a. The new exhaustive hyperplane replay checks these finite facts directly:
- Multiplication by H_a on exterior degree two has zero kernel if the normal matrix has rank two or three.
- At rank one its kernel has dimension two, spanned by volume forms of the two row/column compression planes modulo a. Their supports are disjoint two-planes in the quotient.
- H_a has zero contraction radical for all 511 normals (computed via the mixed trilinear derivative, restricting its arguments to the hyperplane direction space).

No affine hyperplane restriction of det3 can equal w+pq with w,p,q of degree <=2 on that hyperplane. Indeed fixing a nonempty fibre p=b, its indicator I is nonzero and has the same top symbol as p if p nonconstant. The identity f I=(w+bq)I forces H_a times this top symbol to vanish, by comparison of degrees. The same applies to q. Constants cannot give a cubic output; affine nonconstant operands are impossible since no second linear constraint kills H_a. Thus both must have degree two and symbols in the stated kernel. At ranks two and three that is impossible. At rank one, the quartic symbol pq must vanish. Independent elements in the kernel have nonzero wedge because the two basis two-planes are disjoint. Therefore the symbols are equal; use pq=p(p+q)+p to replace one operand by an affine function. Fixing its linear part kills the cubic with only two constraints in total, contradiction.

A second consequence of the previous census: H_a cannot be written as D+Q wedge l, where D is a decomposable cubic (including zero), Q is any two-vector and l is linear. If either summand is zero, one additional constraint kills the cubic. If l belongs to the support plane of nonzero D, the same is true. Otherwise, for EVERY nonzero direction t in the 3D support of D, the constraints a,l,t kill H. Taking lifts of l,t to the full dual, these are 3-spaces all containing the same 2-plane spanned by a and l. Uniqueness of its possible cubic-killing extension would force all t into one 2D space modulo a, impossible.

After four affine products h_i, write the two nested gate realization as

$$
f=P+uv+abc.
$$

Every function on the right belongs to the initial affine-plus-h bank V, so has degree <=2. This follows by writing g5=ab, g6=(u+alpha*g5)(v+beta*g5), using g5^2=g5 and absorbing the affine readout coefficient of g5 into c. We allow c arbitrary in V; the actual additional relation c=alpha*v+beta*u+constant is not needed. If the quadratic symbols of a,b,c are linearly dependent, an invertible linear change of their three equations a=b=c=1 preserves the Boolean product and makes one factor affine. Explicitly transform the vector of complements by any invertible 3-by-3 matrix and then complement back. A nonconstant affine factor can be fixed zero, contradicting the hyperplane obstruction. A constant factor reduces to the preceding depth-two exclusion (or single product). Thus the three symbols are independent.

## 2. Common unused directions force raw rank >=6

Let L be the span of the eight first-layer operand linear parts, with dimension r, and U=ann(L), of dimension 9-r. Each feature in V translates along U by a constant. For a,b,c let e(d) be their three translation constants for direction d in U, a linear map to F2^3.

The second Boolean difference of the triple along d,e in U is a linear combination of a,b,c plus a constant, whose three coefficients are the 2-by-2 minors of the matrix of their translation constants. Second differences of P and uv are constant. Since f has degree three, its second difference is affine. Independence of the three quadratic symbols forces all those minors to vanish. Therefore the image of the translation-constant map has rank <=1. For two directions with shifts in a one-dimensional binary space, either one shift is zero or the two shifts agree; the second difference of the triple is zero. Consequently all double contractions of H on U vanish.

The mixed-kernel classification in DET3_DEPTH_TWO_EXCLUSION.md proves such a space has dimension <=3 and, in dimension three, is a full row or column direction space. For clarity, at rank three of a nonzero matrix the mixed kernel has dimension one; at rank two it has dimension three and is not pairwise compatible; a compatible space of dimension >=3 can thus contain only rank-one nonzero matrices. Such a linear space must share a left or right factor, giving the bound. Hence r>=6.

## 3. Raw rank six: forced two cofactors and one nonlinear quadratic product

Use invertible row/column transformations (and transpose if needed) so U is the first-row direction space z, and the other two rows are y. The four first-layer products depend only on y, up to affine corrections. They span a four-dimensional bank W of quadratic symbols in exterior degree two on the six y bits; the four symbols are independent by normalization.

The rank-one translation conclusion above implies the triple has at most one independent dependence on z. If its translation map has rank zero, all three cofactors are in V restricted to z=0 by comparing f(z=e_i) with f(z=0): each difference of uv is an affine combination of its two operands at zero, and P contributes only affine terms. This contradicts the earlier exact five-AND cross-product theorem.

If the translation rank is one, transform the three factor equations preserving their product so just one factor depends on z. A column transformation makes that dependence the third row-coordinate bit z3; the other two factors b,c depend only on y. Their quadratic symbols remain independent. The first two row differences show the first two cofactors belong to the initial bank. The third difference gives the third cofactor as bc plus an initial-bank function. In particular bc has degree <=2, and its symbol is outside W, since otherwise all three cofactors would be available with four gates. This is an actual forced partial cofactor bank, not an assumption about arbitrary optimum circuits.

A lemma for any quadratic b,c whose product is quadratic and has new symbol: if the symbols of b,c are independent and the product symbol is outside their available bank, then all seven nonzero vectors in the span of the three symbols are decomposable. To prove it, consider the four Boolean cell indicators bc, b+bc, c+bc, 1+b+c+bc. All have degree <=2. None is identically zero, because that would express bc in span(1,b,c). A nonzero degree <=2 Boolean function has support fraction >=1/4, with equality only for the indicator of a codimension-two affine subspace. This follows from the elementary quadratic polar normal form: rank 2j has signed bias zero or +/-2^(-j), and rank zero is affine; weight 1/4 forces rank two with the nonbalanced choice of affine term and is the product of two independent affine literals. The four disjoint nonempty cells partition the cube, so each attains equality. Each of their four quadratic symbols is decomposable. Any two cells are disjoint affine codimension-two spaces; their two normal planes cannot be independent as that would make the two affine systems jointly solvable. Their symbols' sum is decomposable or zero, because the planes have a common line or coincide. The three pair-sums provide the remaining three nonzero vectors in the span. Independence assures none is zero. This proves the lemma.

Enumerate the resulting finite quadratic bank problem in exterior degree two on six inputs, dimension 15. There are 651 distinct nonzero decomposable symbols D, obtained from all independent pairs of raw forms. Let T2 be the span of the first two cross-product symbols and t3 the third. A candidate W of dimension four contains T2 and is generated by four members of D. Its quotient W/T2 must have a basis of two independent images of members of D. Enumerate all pairs of distinct nonzero images, using canonical binary elimination to deduplicate their quotient planes. There are exactly 169266 such planes. For each form W by adjoining T2, keep only if W intersect D spans W; exactly 420 survive. No W contains t3, consistent with the earlier cross-product theorem.

For every surviving W test each g in (t3+W) intersect D and every pair of independent a,b in W intersect D. The lemma requires all seven vectors in span(a,b,g) to belong to D. Equivalently a+g,b+g,a+b,a+b+g must also belong to D. None does. The replay uses A={a in W intersect D:a+g in D} and tests distinct a,b in A with a+b in A. This is an exhaustive necessary-symbol test, independent of affine terms. Thus r=6 is impossible. No efficient generalization of this finite enumeration is asserted.

## 4. Raw rank eight or seven: highest-degree cancellations

Represent the eight raw forms as four formal disjoint pairs, with formal quadratic products h_i. Changing bases within a pair changes its Boolean product by affine corrections only; these are free. The independent triple symbols form a 3D plane in the formal four-dimensional h coefficient space. Its exterior volume gives the coefficients of all four possible products of three distinct h_i in degree six. At r=8 these are independent degree-six monomials; hence degree six cannot vanish, impossible.

At r=7 there is one nonzero linear relation R among the eight formal raw coordinates. It meets at least two pair blocks. The degree-six monomials from three full pairs survive independently modulo R except those whose block set contains the support of R. Indeed an exterior word vanishes modulo R iff its wedge with R is zero. Any nonzero contribution wedging a three-pair monomial with R from the unused block has distinct block multidegree and cannot cancel with another monomial. The replay checks all 243 such relations, by support size two, three or four. Support four gives zero kernel and is impossible. The other cases follow.

### Relation meets three blocks

After normalization within each pair and relabeling, set h1=d*b1, h2=e*b2, h3=(d+e)*b3, h4=p*q, with seven independent raw coordinates. The only degree-six kernel is the volume of the first three h coordinates, so the triple symbol plane must equal their span. Transform its factor equations preserving the product, giving factors h1+l1,h2+l2,h3+l3 with affine l_i.

The pure h1*h2*h3 product is identically zero since d*e*(d+e)=0. In degree five the three terms h_i*h_j*l_k have distinct b_i*b_j factors and common d*e. Any coefficient of any l_k in a direction outside the five raw coordinates d,e,b1,b2,b3 would yield an uncancellable degree-five monomial. No contribution from P or uv has degree five. Thus all l_i depend only on those five coordinates, and the whole triple does too.

If the quadratic symbols of u,v do not involve h4, their second differences along the four-dimensional common annihilator of the five coordinates are constant, while the triple is invariant; this violates the earlier compatible-space dimension bound. If either uses h4, the degree-four terms involving both raw factors of h4 must cancel in uv alone. The other h_i are independent exterior two-vectors on the five coordinates, so their products with h4 are independent. The formal wedge of the u,v coefficients therefore has no h4 component; a nonzero h4 coefficient in either vector implies the two vectors are dependent. As in section 1, their product reduces to a quadratic correction plus a single quadratic function times an affine multiplier. Fix that multiplier's linear part on one hyperplane (any hyperplane if constant). The surviving cubic comes only from the triple and is supported on at most five linear forms in an eight-dimensional dual. It has nonzero contraction radical, contradicting section 1.

### Relation meets two blocks

Normalize to h1=d*b, h2=d*c, h3=p*q, h4=r*s with seven independent raw forms. The degree-six kernel is spanned by h1 h2 h3 and h1 h2 h4. A nonzero exterior volume in this span corresponds to a plane containing the first two formal h directions, with third direction Q a nonzero combination of h3,h4. Normalize the triple by its factor equations to (h1+l1)(h2+l2)(Q+l3), with affine l_i.

Since h1*h2=d*b*c as an exact Boolean function, the only degree-five terms come from h1*h2*Q, h1*l2*Q and h2*l1*Q. Their exterior coefficient equation is

$$
d\wedge(b\wedge c+b\wedge l_2+c\wedge l_1)\wedge Q=0.
$$

Here symbols of affine l_i mean their linear parts. Modulo d, project onto the complement of span(b,c) in the eight-dimensional quotient, containing the raw factors of h3,h4. By comparing the terms with exactly one of b,c, the parts of l1,l2 outside span(b,c) must wedge to zero with Q. If Q=h3+h4 is rank four, no nonzero linear form annihilates Q by wedge, as seen in its two disjoint pair supports. If Q equals one h_i, only its two raw factors annihilate it. This constrains the two affine forms on the hyperplane d=0.

On that hyperplane the triple becomes l1*l2*(Q+l3), and the quadratic symbols of u,v lie in span(h3,h4). Their possible quartic symbol is only a multiple of h3*h4.

If Q has rank four, l1,l2 use only b,c and constants. Independent linear parts would produce the nonzero quartic b*c*Q, which cannot cancel against h3*h4. Thus l1*l2 is affine, and the triple's cubic symbol is Q times a linear form in exterior algebra. There is no quartic contribution left, so the quadratic symbols of u,v are dependent and their cubic contribution is Q' times a linear form with Q' in span(h3,h4). Combining both contributions, H_d is a sum of h3 times a linear form and h4 times a linear form. Its support dimension is at most six, contradicting its zero radical in eight dimensions.

If Q has rank two, relabel Q=h3=p*q. The forms l1,l2 use only b,c,p,q and constants on d=0. Their projections onto span(b,c) must be dependent: otherwise the quartic b*c*h3 cannot cancel against h3*h4. Hence both l1,l2 lie in a common affine bank on at most three linear forms, containing p,q. The triple has no quartic contribution, and its cubic is decomposable. In detail, if the linear parts of l1,l2 are dependent their product is affine, so the cubic is h3 wedged with a linear form. Otherwise, let A,B be those independent parts; the cubic of h3*l1*l2 lies in the exterior degree-three space on those at most three directions. That space is either zero or spanned by a volume divisible by A wedge B. Adding the cubic of l1*l2*l3, namely A wedge B wedge l3, still gives a decomposable cubic (possibly zero). With no quartic term, u,v again have dependent quadratic parts and their cubic contribution is Q' wedged with an affine linear part. This writes H_d as D+Q' wedge l with D decomposable, prohibited by the second hyperplane consequence in section 1. Thus both rank-seven cases are impossible.

## 5. Result and remaining work

All raw ranks r are excluded for four affine-source gates and two genuinely dependent subsequent gates. Together with the previous depth-two and single-nonaffine-product exclusions, every <=6 gate history must use at most three affine-operand gates and at least three gates with nonaffine operands. The unrestricted determinant bound remains 6..8. The proof does not exclude three-source histories with three dependent gates, or histories with fewer sources. Next work must attack those cases; do not reopen the eliminated four-source class or assume cofactor materialization beyond what is forced here. No new framework or public exposition.

## 6. Exact evidence

Run from research/SCC-001:
    python3 det3_nested_hyperplane_replay.py
    python3 det3_rank6_bank_replay.py
The first verifies all 511 hyperplane normals, their precise quadratic annihilators and zero radicals, and all 243 rank-seven raw relation support cases. The second independently enumerates the 169266 quotient planes and 420 four-product banks and excludes every necessary new nonlinear product symbol configuration. Both PASS capture d7c2190a84bb486689bcafe728568988. Script SHA256 51c100959fec23a4a4a3218dbe8409adbedf1cbbde817c2b30e32a81c073b447 and 3d3df66c5d87d0a6daab88cc8030e5a30c4ac92be822f955937bd030556a15fe. Exact JSON outputs included. Prior finite lemmas and new finite tests support the symbolic case proof; these are author-side computations, not an independently attested proof or an exhaustive enumeration of all unrestricted circuits.

Boundary: DET3_FOUR_SOURCE_NESTED_EXCLUSION__HYPERPLANE_RIGIDITY__FORCED_PARTIAL_COFACTOR_BANK__EXACT_QUADRATIC_PRODUCT_SYMBOL_TEST__AT_MOST_THREE_SOURCES_AT_SIX_GATES__FULL_OPTIMUM_OPEN.
