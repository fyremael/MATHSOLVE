# SCC-001: collective correlation demand and growing-block capacity

Status: author-derived exploratory theorems, not independently adjudicated,
Lean certified, or novelty assessed. Base 25365ba246c84e73e71165210a307607d9156e9f.
Continues JOINT_SUPPORT_CAPACITY.md, PREFIX_FIBRE_ANNIHILATOR.md and
ORDERED_FEEDBACK_CAPACITY.md. One Boolean output, free affine operations,
charged binary ANDs, arbitrary nonlinear reuse. The actual common feedback
rank is kappa, not the rank of an independently selected representation.

## 1. A target-only correlation demand for shared continuations

Let f be any Boolean target on F2^n, d>=3, and define

    eta_d(f) = max_{deg Q<d} |E_x (-1)^(f(x)+Q(x))|.

Use the established common triangular quadratic representation of an
arbitrary circuit F with feedback rank kappa. Take
l=max(0,kappa+3-d); then 0<=l<=kappa and q=kappa-l+2<d.
The actual prefix fibres I_a, a in F2^l, partition the cube, and on
each F=P_a(x) with deg P_a<=q. For fixed labels a the indicator has
the exact REAL character expansion

    I_a(x) = 2^(-l) prod_i (1+(-1)^(H_i(x,a_<i)+a_i)).

All the exponents in its expansion are sums of quadratics in x.
Multiplying by (-1)^(f+P_a) yields 2^l terms with lower-degree
corrections to f, each of absolute expectation <=eta_d(f).
Hence |E I_a (-1)^(f+P_a)| <= eta_d(f), even for overlapping
formal controls, empty cells and cancellation. Summing over the actual
partition, if E=Pr[f!=F] then

    |1-2E| <= min(1, N_nonempty * eta_d(f))
            <= min(1, 2^l * eta_d(f)).

This is a simultaneous continuation constraint: no assumptions of
independence of feedback bits, intermediate quadratics, or gate reuse.
In particular if eta<1, exact implementation requires l>0 and
kappa >= d-3+ceil(log2(1/eta)). For E<1/2 and
1-2E>eta, the analogous bound is
kappa >= d-3+ceil(log2((1-2E)/eta)).
The general estimator eta is not claimed efficiently computable.
A target-only upper bound on eta suffices. This is a demand on the
actual common feedback space that also enters the ordered spectral
capacity inequality. The circuit does not have to compute the
individual continuation polynomials as outputs.

## 2. A self-contained exponential correlation certificate

Let f have highest ANF symbol equal to the sum of b disjoint degree-d
block volumes, with arbitrary lower-degree terms and spectator bits.
Write p_d=prod_{j=1}^d (1-2^(-j)) and beta_d=1-2*p_d. For d>=3,
0<beta_d<1. We show

    eta_d(f) <= beta_d^(b/2^d).

For any degree<d correction Q put g=(-1)^(f+Q). For j>=0, let A_j
be the average over x,h_1,...,h_j of the product of g at the 2^j
vertices x+sum_{i in S} h_i of the additive cube. (A_0=E g.)
For fixed first j directions the average over x and a fresh h of
the two translates of that cube product equals the square of its
x average: x and x+h are independent uniform. Jensen gives
A_(j+1)>=A_j^2. Iteration gives |E g|^(2^d)<=A_d.
This is the elementary repeated-difference/Gowers norm estimate,
not a new inequality or a polynomial inverse theorem.

Every d-fold additive derivative of a degree<d polynomial is zero.
For a single d-variable volume monomial its d-fold derivative is
the determinant in F2 of the d-by-d matrix of the d direction
vectors restricted to that block. Indeed in the expansion of the
iterated difference, precisely terms using each of the d directions
survive; they use one distinct direction per coordinate, producing
the permanent, which equals determinant in characteristic two.
This is independent of base point x. A uniform such matrix has
nonzero determinant with probability p_d, by counting successively
independent columns. Independent disjoint blocks give independent
determinants, so the sign expectation is exactly beta_d^b.
Lower-degree terms and spectators do not affect the derivative.

Thus define c_d=log2(1/beta_d)/2^d. For every F as in section 1,

    |1-2E| <= min(1, 2^(max(0,kappa+3-d)-c_d*b)).

For exact computation b>=1 gives
kappa >= d-3+ceil(c_d*b).
For fixed E<1/2 with 1-2E>beta_d^(b/2^d), the robust version is
kappa >= d-3+ceil(c_d*b+log2(1-2E)).
For E<=1/4 and c_d*b>1 this loses at most one rank unit from the
exact bound. This extends the earlier degree-only demand: at fixed
d it grows linearly with b, without requiring b>=2d. For b>=2d
one may combine it with max(2d-3, the new bound). It is not a
superlinear bound in n and the coefficient decays with d.
It certifies rank via a closed expression for explicit targets,
not by enumerating circuits, truth tables, or all low-degree Q.

## 3. Concrete growing gate-budget exclusion

Take the established bent family on 2m bits,
f(x,y)=x dot y + sum_{j=1}^b y_{3j-2} y_{3j-1} y_{3j},
m>=3b>=3. Its normalized Walsh magnitudes are 2^(-m), so at t=m+s
the bit-s density is one for exact computation. The ordered spectral
capacity (B/C in ORDERED_FEEDBACK_CAPACITY.md) at X=1/2 bounds
that same density by 8^s (sqrt(27)/8)^kappa. Here the rank comes
from the actual shared gate histories used in section 1.

For d=3, p_3=21/64 and beta_3=11/32. The rational comparisons
(32/11)^2>8 and 64^4>27^5 imply
c_3>3/16 and log2(8/sqrt(27))>3/5. Exact computation therefore
requires

    3s >= kappa*log2(8/sqrt(27)) > 9b/80.

At s=floor(3b/80) this is impossible. Padding smaller circuits by
zero products (which preserves the feedback-rank model and output)
excludes all budgets <=m+s, giving

    C_times(f) >= m+floor(3b/80)+1.

For m=3b this is m+floor(m/80)+1, a linear additive improvement
over the bent spectral floor m, on an explicit fixed-degree family.
The prior degree-only feedback bound supplies only constant slack
exclusions at fixed degree. No claim of optimality or comparison to
all known lower bounds; direct construction uses m+2b gates.

For a robust budget t=m+s with s=floor(b/32), b>=86, suppose
E<=1/(8*4^s). In particular E<=1/4, so kappa>3b/16-1.
The established residue transport bound (COMMON_FEEDBACK_RANK.md)
gives rho_F>=1-4E*4^s>=1/2. But ordered capacity gives

    rho_F <= 8^s (sqrt(27)/8)^kappa
          < 2^(-3b/160+3/5) <= 1/2,

contradiction. Thus these growing gate budgets require error greater
than 1/(8*4^s). The feedback demand itself tolerates constant error,
but the gate corollary still suffers the residue transport's
exponential slack loss; no constant-error gate separation claimed.

## 4. Complementary tight-cut exclusion

This is a second, independent refinement of the joint support proof.
Assume b>=2d and kappa=2d-3. At cut l=d the common continuation
has degree <=d-1. Fix the first d-1 labels at a nonempty parent
I, a product of d-1 degree<=2 factors. Write the continuation

    F|_I = P0(x)+h(x)D(x),

where h=H_d(x,a_<d) is quadratic, deg P0<=d-1 and
deg D<=d-2 (D is the coefficient of the final label). For each
w in {h,D,h+D}, partition I by w=0,1. On each part hD is
one of 0,h,D, so the continuation has degree<d. The corresponding
indicator is a product of d factors of degree<d. If F=f exactly,
JOINT_SUPPORT_CAPACITY's joint product theorem requires every
nonempty part to have degree>=2d. Neither part can be empty:
otherwise the other equals I of degree<=2d-2. In particular
none of h,D,h+D is affine. For d=4 the parent has degree 6;
all three products have degree 8, hence its top symbol wedged
with either quadratic top form or their sum is nonzero. These
two wedged symbols are linearly independent; for b>8 they both
belong to H wedge A_4 by the established block homology theorem.
This is a necessary compatibility condition, not a proof that
both directions are separate acquired gate features.

For d=3 the coefficient D is affine, immediately excluding the
tight rank 3: kappa>=4. There is also a two-sided uniform robust
version. With kappa=3 partition each nonempty parent I by D=0,1.
Each nonempty part J has degree<=deg I+1<=5, and the continuation
on it is quadratic. The joint product theorem ensures that both
J(f+F) and J(1+f+F) are nonzero, since f plus any quadratic
still has the prescribed cubic top form. Each has degree at
most 3+deg J, so each contributes at least 2^(-3-deg J)
to disagreement or agreement respectively, using the predecessor
minimum weight estimate. If one part is empty the other is I.
If both parts are nonempty, adding the two lower bounds gives
at least 2^(-3-deg I). Each nonempty parent thus contributes
at least 2^-7 to both sides. The earlier bound covers kappa<=2.
Hence for b>=6 and d=3, every circuit with kappa<=3 satisfies
min(E,1-E)>=1/128. In particular for the bent cubic target and
t=m+1, rho_F>=1-16E; if E<1/128 this exceeds 7/8, whereas
the ordered truncated coefficient bound at s=1,kappa=4 is 7/8
and decreases thereafter. Thus E>=1/128 at that gate budget,
and exact complexity is at least m+2. This improves the
small-block boundary independently of the growing-block estimate.

## 5. Replay, limitations, and successor

Run PYTHONDONTWRITEBYTECODE=1 python3
research/SCC-001/collective_correlation_replay.py from repo root.
Exact finite tests: 66,064 determinant matrices (d=2,3,4), 480
block derivative identities, 828 low-degree correction correlations,
360 actual shared-feedback circuit histories (817 nonempty fibres,
230 nonvacuous global bounds, 52 exact real character expansions),
16 cubic tight-cut histories, 1,000 exact and 915 robust rational
spectral inequalities, and 16 block-product controls through 10,000
blocks without full input expansion. The actual-history tests
exercise fixed-degree block targets and small circuits, not a
performance or hardness benchmark. The mathematical arguments
above are not proofs by finite enumeration.

The new correlation certificate supplies a target-only demand
that survives arbitrary nonlinear reuse in this particular gate
model and grows at fixed degree. It is bounded by linear scale
on these explicit families; no representation-independent
superlinear bound, SAT separation, independent mathematical
adjudication, Lean certification, or literature-based novelty
claim. The Gowers inequality is standard. The contribution
here is its combination with the actual common feedback
partition and existing ordered spectral capacity. General
eta estimation, stronger block correlation estimates, and
avoiding the exponential error loss in gate-budget transfer
remain open. The next substantive target is to derive a
target-conditioned correlation or partition-capacity law that
remains informative at genuinely superlinear resource budgets,
rather than refine the symbolic interpreter.
