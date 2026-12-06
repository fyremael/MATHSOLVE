# SCC-001: common-gauge residues and exact one-gate arithmetic transport

2026-12-06 UTC. Exploratory author-derived propositions and bounded exact regression, not independent adjudication, Lean certification, or novelty certification. Protected starting revision 25365ba246c84e73e71165210a307607d9156e9f. Extends FOURIER_FIBRE_CAPACITY.md, SPECTRAL_STRATA.md, COMMON_PACKET_INCIDENCE.md and COMMON_FEEDBACK_RANK.md; preserves COMMON_ISOTROPIC_CAPACITY.md as a multi-output side test only. The target throughout the lower-bound argument below is one Boolean output. Free affine operations, charged binary ANDs, unrestricted reuse.

## 1. Exact integer transport, including carries

Let V be the available binary linear function space after t charged gates, containing constants and input coordinates. For f in V use Z_f=2^t W_f, where W denotes the normalized Walsh transform of (-1)^f; the predecessor granularity theorem ensures integer entries. For a gate g=uv with u,v in V, the pointwise identity
    2(-1)^(uv)=1+(-1)^u+(-1)^v-(-1)^(u+v)
gives, simultaneously at every frequency,
    Z'_(f+g)=Z_f+Z_(f+u)+Z_(f+v)-Z_(f+u+v),
    Z'_f=2 Z_f.
The prime uses scale 2^(t+1). There is no truncation, independence assumption, or lost carry. In particular all related masks share the same u,v. When u,v are independent, group the old masks into cosets of their two-dimensional span. Each old quartet in order f,f+u,f+v,f+u+v is mapped to the corresponding new quartet with g added by the SAME symmetric integer matrix
    H = [[1,1,1,-1],[1,1,-1,1],[1,-1,1,1],[-1,1,1,1]].
If g is already available or u,v are dependent, the scalar recurrence remains valid, but one must not count duplicate masks as independent orbits.

We have H^2=4 I. Its Smith invariant factors are 1,2,2,4: entries have gcd one, two-minors are all even with some of magnitude two, three-minors have magnitude four by the inverse/adjugate formula, and the determinant has absolute value sixteen. Thus an integer quartet y belongs to H Z^4 iff H y is divisible by four coordinatewise. Modulo 2^p, p>=2, the image occupies exactly 2^(4p-4) of the 2^(4p) possible quartets, with the same congruence test. Modulo two the image has dimension one. This is an exact local arithmetic capacity (four bits of congruence deficit per quartet for p>=2). It is not a lower bound for the number of gates: the old spectra are correlated across cosets/frequencies, the number of cosets may be exponential, and a single-output target does not specify the other masks. The local identity is elementary; no priority claim.

Appending a gate adds two columns and a zero last row to the common feedback matrix D. Its rank increases by at most two. At fixed surjective frequency-map rank r, the kernel dimension increases by two, and the image of the old kernel under D embeds into the new image (rank increase at most two). This accounts for actual shared linear dependency acquisition. It does not assert that a target-side quotient or a selected output mask must change by a constant amount.

## 2. A single quadratic gauge for all low-order planes

Use the exact common operand lift of the predecessors. There are t gate pairs in b=(p_i,q_i), a common surjective linear frequency projection M:F2^(2t)->F2^r, common affine active flags c+Db, and common quadratic Q(b). Affine output shifts and constant sign may be removed or absorbed in the frequency origin and phase. The lifted frequency survives iff its coordinates at every inactive pair vanish. In scaled units its contribution is
    (-1)^Q(b) 2^wt(I(b)),    I(b)=1+c+Db,
where I(b) is the binary inactive-label vector and wt is Hamming weight. Z_f(a) is the signed sum of these contributions over Mb=a. This follows from the exact reverse recursion; there is no independent packet fit. The assumption of surjectivity holds after reducing to the nonlinear input quotient, or whenever the target has full spectral support.

Write K=ker M, k=dim K=2t-r, U=im D, kappa=dim U, J=D(K), e=dim U/J. Choose a linear section B of M with DB valued in a fixed complement of J in U. Such a section exists: adjust an arbitrary linear section by a linear lift into K of its J component (D:K->J is onto). Then rank DB=e. A fixed section is used for every residue plane and every cutoff.

For integer j>=0, let I_j be the UNION of supports of all labels in the affine space 1+c+U having weight <=j. Include nonsurviving labels if necessary; this only weakens the estimate. If there are none, the union is empty and the truncated residue vanishes. Otherwise choose an affine basis from the low-weight labels themselves, of at most kappa+1 elements. The union of their supports contains every such label since every low-weight label is an affine sum of the basis. Therefore
    |I_j| <= min(t,j(kappa+1)).
Define T_j to be the space of translations h in F2^r such that
    DBh=0,
    (Bh)_(pair i)=0 for i in I_j,
    B_Q(Bh,z)=0 for every z in K,
where B_Q(x,y)=Q(x+y)+Q(x)+Q(y)+Q(0) is the alternating polar form. These are simultaneous linear constraints and give
    codim T_j <= e+2|I_j|+k <= e+k+2 min(t,j(kappa+1)).
The T_j are nested decreasing with j. The quadratic phase Q_0(a)=Q(Ba) is common to all j.

**Theorem (common-gauge residue factorization).** For every a and every h in T_j,
    (-1)^Q_0(a+h) Z_f(a+h) = (-1)^Q_0(a) Z_f(a) mod 2^(j+1).
In particular the entire vector of the lowest j+1 numerator bits after one common quadratic gauge factors through a single linear quotient of dimension at most the displayed codimension (and trivially at most r).

Proof: write each preimage uniquely as Ba+z with z in K. Pair it with B(a+h)+z. The flags are identical since DBh=0. If the common inactive label has weight >j, both contributions vanish modulo 2^(j+1), including negative values. Otherwise its support lies in I_j; the actual inactive pair coordinates are unchanged, so validity is unchanged. After removal of Q(Ba), the sign of a surviving term is
    (-1)^(Q(z)+Q(0)+B_Q(Ba,z)).
The last linear-polar constraint makes it unchanged as a varies by h. The contribution's weight is the same. Sum over all z. This is equality in one residue ring, not an assertion about each plane with independently selected transformations. It retains cancellation and every carry below the cutoff automatically. Affine output shifts transport T_j without changing dimension and alter the phase by a quadratic/affine adjustment. Q_0 is not independently chosen for each plane or each frequency.

For a target and declared budget t one may define intrinsic joint demand as r minus the maximum dimension of a period space of the entire gauged residue, optimized over all quadratic gauges. This definition is independent of a circuit, but evaluating it for a general succinct target may be difficult. The theorem supplies necessary capacity, not a sufficient criterion for realizability.

## 3. Eliminate all hidden ranks on bent targets

Let the target be bent on r=2m bits: its normalized Walsh spectrum equals 2^(-m) (-1)^Fstar(a) everywhere. Fstar is the uniquely defined dual sign function. These standard definitions and related derivative invariants have established cryptographic literature; e.g. "On Second-Order Derivatives of Boolean Functions and Cubic APN Permutations in Even Dimension", https://doi.org/10.1007/s00009-024-02660-x, and "On cubic-like bent Boolean functions", https://doi.org/10.1007/s10801-025-01415-5. The argument here is self-contained; bibliographic comparison is not a novelty audit.

Every t-gate representation has t>=m. Put s=t-m, so k=2s. Since Z_f(a)=+/-2^s is not zero mod 2^(s+1) anywhere, every frequency must receive a surviving contribution with inactive weight <=s. There are at most B(kappa,s)=sum_(i=0)^min(kappa,s) binomial(kappa,i) such labels: an information set of kappa coordinates of U injectively determines each affine label, and projects weight <=s to weight <=s. Each has at most 2^(2t-kappa) lifted points by the common D equations. Thus the prior rank-density estimate, directly recovered here, gives
    2^kappa <= 4^s B(kappa,s).
Let K(s) be the largest nonnegative integer kappa satisfying this inequality. It is well-defined: the binomial tail 2^(-kappa) B(kappa,s) is nonincreasing in kappa by Pascal's identity and tends to zero for fixed s. K(0)=0. For s>=1, B(kappa,s)<=2^s (3/2)^kappa (weighted binomial sum at 1/2), hence 1<=8^s (3/4)^kappa and K(s)<=8s.

Define the target-intrinsic nonquadratic dimension
    d3(Fstar)=r-dim {h: Delta_h Fstar is affine}.
The displayed set is linear by the translation-derivative identity; adding a quadratic does not change it. At cutoff j=s+1 the complete residue distinguishes the two signs +/-2^s. The common-gauge theorem therefore says that Fstar+Q_0 is invariant on T_(s+1); consequently every derivative of Fstar on T_(s+1) is affine. Using e<=kappa and the union bound proves
    d3(Fstar) <= min(r, (2s+3) K(s)+4s+2),    s>=1.
In particular d3(Fstar)<=16s^2+28s+2. At s=0, kappa=k=e=0 and the full-support condition forces the single label all-active, so I_1 is empty, T_1 is the full space and d3=0. All variables on the right have been eliminated except the declared gate slack and target dimension. The low-order magnitude planes on a bent function are constant; its next sign plane cannot be assigned independently of the common lift.

## 4. Explicit cubic single-output family

For m>=3, with disjoint blocks of three coordinates in y, let
    h(y)=sum_(i=0)^floor(m/3)-1 y_(3i+1)y_(3i+2)y_(3i+3),
    f_m(x,y)=x dot y+h(y).
Summation over x gives the exact bent dual Fstar(a,b)=a dot b+h(a). The quadratic terms contribute affine derivatives. For a cubic block, the quadratic leading derivative in direction (u,v,w) is u yz+v xz+w xy; its three coefficient coordinates are independent. Across disjoint blocks these coefficients cannot cancel. Hence
    d3(Fstar)=3 floor(m/3).
Combining with section 3 excludes every s below the smallest integer satisfying the demand inequality. In particular
    C_times(f_m) >= m+Omega(sqrt(m)).
The dimension, granularity, degree and scalar signed-digit tests alone give the baseline m (degree is three and every normalized Walsh magnitude is 2^(-m)); no claim is made that every prior SCC or literature method is weaker. Examples from exact integer K(s) computation: m=30,90,300,3000,30000 require s>=2,3,5,16,51, respectively. The function is explicitly cheap: at most m+2 floor(m/3) ANDs. This is a growing additive improvement over the scalar tests, not a superlinear lower bound in input length. The theorem does not rely on an independently computed auxiliary output, high algebraic degree, or a hypothesized approximation theorem.

## 5. Direct reuse obstruction to a constant one-gate bound

The target-only d3 is not an amortized state potential. Even the maximum of d3 over bent functions available in a state can jump linearly in input count in one gate.

Take m=4k and two disjoint 2k-coordinate blocks A,B in y. Let u(y_A),v(y_B) be nondegenerate homogeneous quadratic forms (each the sum of k disjoint pair products). Start by computing the m products for x dot y and the 2k products for u,v. The available space contains only quadratics (or lower); every bent quadratic has quadratic dual. This standard fact also follows by completing the square with its invertible polar matrix. Thus the maximum d3 over its bent outputs is zero. The next single gate computes uv, and the new available bent output f=x dot y+uv has dual a dot b+u(a_A)v(a_B). The cubic leading derivative along a direction in A,B is
    (Delta u)_linear v_2 + u_2 (Delta v)_linear.
The two terms have distinct block bidegrees (1,2) and (2,1); nondegeneracy forces each to be nonzero whenever its block direction is nonzero. Hence d3=m. One legitimate reuse step raises the maximum from zero to at least m. This does not contradict the budget theorem, since those quadratic factors were acquired earlier. It precludes a dimension-independent one-step ceiling on this raw state measure; its total range is at most r, so no rescaling of raw dimension can provide a superpolynomial lower bound by a sharp uniform one-gate capacity comparison. In particular the theorem in section 3 is a BUDGET-RELATIVE necessary inequality, not a telescoping conservation law on arbitrary states.

## 6. Replay and boundary

Run python3 research/SCC-001/common_gauge_residue_replay.py. Exact-head script at a1b623ba21275449682550601e251e2d028ecca3, SHA-256 4f3839af8b503d12f145e8835739201db6ecc50dac071e73c924a50e785131b4. CHAD capture aa4e9922d3a541c6af3ac0bf556bea9e. PASS: 96 random circuits with budgets 1..4, 432 cutoffs, 84,226 simultaneous signed-residue comparisons, 130 nontrivial invariant-space cutoffs, seven detected bent cases, four complete cubic-family Walsh fixtures, three reuse fixtures (m=4,8,12), 192 actual gate transitions and 5,760 signed four-tuple coefficient checks. Exhaustive local residue-ring images modulo 2,4,8,16 have cardinalities 2,16,256,4096. These are exact bounded author-side regression, not an independent attestation or proof by enumeration.

The exact arithmetic transport and common-gauge quotient now retain the carries and common dependencies demanded by the Steward. The new invariant has only linear dimension range and the eliminated bound becomes vacuous for large slack. The next substantive direction is to use the common period quotient as a recursively certified object (including the induced residue functions, not just its dimension), and bound the NECESSARY acquisition cost of those induced functions under the actual common four-mask transport. One must account for previously stored quadratic factors; independently fitting each residue or charging an arbitrary auxiliary output is invalid. No universal target-completing amortized invariant, unrestricted superpolynomial bound, SAT transfer, or certification is claimed.

Boundary: COMMON_FOUR_MASK_INTEGER_TRANSPORT__NESTED_COMMON_GAUGE_RESIDUE_FACTORISATION__BENT_DUAL_DIMENSION_SQUARE_ROOT_SLACK__LINEAR_ONE_GATE_REUSE_JUMP__NECESSARY_ACQUISITION_OPEN.
