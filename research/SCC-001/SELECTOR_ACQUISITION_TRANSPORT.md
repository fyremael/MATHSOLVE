# SCC-001: synchronized continuation acquisition versus selector revelation

Status: author-derived exploratory mathematics and exact finite regression,
not independent adjudication, Lean certification or literature novelty
assessment. Protected base 6916c7ed3edf7dbfddfe8ca3e815896df7dab08c.
Continues JOINT_INTERPOLATION_CAPACITY.md, ACQUISITION_QUOTIENT_CAPACITY.md
and COLLECTIVE_CORRELATION_DEMAND.md. Free affine operations, charged ANDs,
arbitrary reuse, one output on a split input (x,y). This tranche tests the
transfer of the universal joint interpolation demand to single-output
computations by contextual restrictions. It does not assume that a
circuit separately evaluates all such restrictions.

## 1. Exact joint transport under a changing selector

Let X=F2^n, Y=F2^m and B=F2^X. For the actual gate history
g_1(x,y),...,g_t(x,y), define the selector-revealed span

    U_j=span{1,x_1,...,x_n,g_i(-,y): i<=j, y in Y} in B.

This is not the available feature span on X times Y: coefficients
can be chosen after the selector has been changed. In particular
dim U_0=n+1. At the next gate g=ab both residual operands a_y,b_y
belong to U=U_j, because the original operands are affine in inputs
and previous gates. Put E=U/<1>. Pointwise Boolean multiplication
induces a linear map

    mu_U: exterior^2 E -> B/U, [u] wedge [v] |-> uv+U.

Indeed changing representatives by constants changes the product by
an element of U; multiplication is bilinear and u*u=u in U, so
the pairing is alternating even in characteristic two. Define the
actual paired operand space

    W_g=span{[a_y] wedge [b_y]: y in Y}.

Then, exactly, U_(j+1)/U_j = mu_U(W_g) as subspaces of B/U.
For any fixed linear observation T:B->Z, the induced map
bar T:B/U -> T(B)/T(U) therefore gives

    dim T(U_(j+1))-dim T(U_j) = dim bar T(mu_U(W_g)).

The statement applies to the direct sum of any finite collection
of fixed observations, including nested tests, derivative maps
and linear quotients. It preserves their joint dependence: summing
ranks of separate images is not justified as independent acquisition.
The result is also valid if the selector is restricted to any
nonempty subset of Y, using the residual spans for that subset.

Let A=span{[a_y]}, C=span{[b_y]}, a0=dim A, c0=dim C, s=dim(A intersect C).
Using a basis of the intersection extended separately in A and C,
the wedge space A wedge C has dimension

    a0*c0 - s*(s+1)/2.

The contributions are choose(s,2), s(c0-s), (a0-s)s, and
(a0-s)(c0-s), on disjoint wedge basis coordinates. Thus the actual
new response rank at every observation is bounded by

    rank W_g <= min(|Y|, a0*c0-s*(s+1)/2, choose(dim U-1,2)).

This is a simultaneous capacity law with an exact multiplication
quotient, not a unit-charge bound: W_g may have very large rank even
though g is one AND. The true cost of acquiring a feature in the
full (x,y) space remains one gate. If universal k-point interpolation
is demanded of the revealed span U_t, the previous syndrome-count
bound L(n,k) gives the cumulative necessary inequality

    sum_j rank W_(g_j) >= max(0,L(n,k)-n-1).

That quantity charges revealed paired directions, not physical gates.
It cannot be equated with t without a separate bound on their ranks.

## 2. A sharp one-gate revelation event in a short actual history

Split x=(x_A,x_B), y=(y_A,y_B) into independent k-bit blocks, k>=2.
Acquire the two equality flags e_A=[x_A=y_A], e_B=[x_B=y_B],
each by k-1 ANDs of affine equality bits. Use precisely these
two independent chains, with no mixed products. For any fixed
selector their intermediates depend on x_A or x_B alone. Varying
selectors, the flags themselves are all point indicators on their
respective cubes. Thus just before the final product

    U = B_A+B_B, dim U=2^(k+1)-1,

where B_A,B_B are all functions of their respective blocks, lifted
to X, and their intersection is the constants. Now ONE further
AND g=e_A e_B exposes every point indicator on the full 2k-bit
cube, so U'=B and dim U'=2^(2k). The exact increase is

    dim U'-dim U=(2^k-1)^2.

In E=U/<1> the two operand spaces are complementary of
dimension 2^k-1; the selector ranges independently over the
blocks. Their paired wedge span is their entire tensor product,
and mu_U is injective on that product: B is the tensor product
of the two block algebras, and quotienting by B_A+B_B leaves
exactly the product of the two quotient spaces. Hence the
capacity a0*c0 in section 1 is attained, including the common
dependence across all selectors. This is an actual prefix of
2k-1 charged gates, not an artificially supplied large span.
The last gate is independent of the earlier full-domain
features: fixing selectors to all zero, the earlier residuals
have no cross-block monomials, whereas the new residual does.

Even log2(dim U) increases by more than k-1 at that last gate.
Thus no universal bounded one-gate increment exists even for
that logarithmic potential on revealed ranks. The same event can be made strictly preterminal: add one extra
selector bit z and take the final target z*g. All previous gates
ignore z and their free affine span has constant z-difference,
whereas the target has z-difference g, a nonconstant function.
Thus the target is not already available at the revelation event.
This does not
contradict the previous conserved rank law for the full
synchronized feature span, which grows by at most one.

## 3. Conserved input-projection capacity and its ceiling

At each actual gate extract the x-linear parts of its two raw
affine operands (the coefficients of the original x inputs,
not coefficients of previous gates). Let L_j be the span of
all these parts through gate j, r_j=dim L_j. It increases by
at most two per gate, and r_j<=n. For fixed y every g_i(-,y),
i<=j, is constant on fibres of the common projection defined
by L_j, by induction on the gates. The space of all functions
factoring through this projection has dimension 2^r_j. Its
intersection with the original affine x space has dimension
r_j+1, since an affine form constant on the kernel must be in
L_j up to its constant. Therefore

    dim U_j <= 2^r_j + n-r_j,    r_j<=min(n,2j).

This is a necessary cumulative capacity for selector-revealed
rank, without charging a repeated revelation as new input
acquisition. It imposes a target-only inequality for any desired
rank R of the revealed span: j>=ceil(r_min/2), where r_min is
the least r with 2^r+n-r>=R. It also handles joint observation
ranks by taking R as a required image dimension. But it can
never force more than ceil(n/2) gates. The example in section 2
has r_j=2k before its final product, so the huge rank increase
does not acquire a single new raw x direction.

This does not imply that a circuit is determined by a small
linear projection in its full input space, or that an arbitrary
target can be computed in O(n) gates. It bounds only the
capacity of this relaxation of contextual response acquisition.

## 4. Universal selector saturation preserves the underlying difficulty

For any single-output f:X->F2 define the padded single-output
target on 2n+1 inputs

    G_f(x,y,z) = f(x) + z [x=y],

where y is an n-bit selector and z one additional bit. For each
y, the difference of the z=0 and z=1 residuals is the point
indicator at y. Thus

    span{G_f(-,y,z): y in X, z in F2} = B

for EVERY f. In particular all fixed linear observations T of
this residual span attain their maximal ranks dim T(B), all
point restriction coalitions are surjective, and the entire
universal interpolation hierarchy is saturated. The coefficients
in a linear combination of these residuals can use different
selector settings; the original circuit does not necessarily
materialize them together.

If C_times counts charged ANDs and affine operations are free,

    C_times(f) <= C_times(G_f) <= C_times(f)+n.

The first inequality follows by restricting z=0 and fixing y.
For the second use n-1 products to multiply n affine equality
bits, one AND to mask by z, and free XOR with f. This is valid
also for n=1. Thus the padding changes the charged complexity
by at most n, without changing any terminal residual-span rank
test (the rank data are maximal for all f).

For EVERY actual circuit computing G_f, the final output's
residuals belong to U_t, hence U_t=B. The exact quotient law
therefore gives a target-forced cumulative condition

    sum_j dim mu_(U_(j-1))(W_(g_j)) = 2^n-n-1.

In particular if all paired wedge ranks are <=R, with R>0,
then t>=ceil((2^n-n-1)/R). This is a genuine superlinear or
exponential gate bound under that additional restriction, NOT
an unrestricted bound. Conversely, in every short circuit
with t>0 some gate reveals at least (2^n-n-1)/t independent
directions, even if its synchronized acquisition is only one.
The cheap G_0 construction shows exactly why a uniform
constant or polynomial paired-rank ceiling cannot be assumed.

In particular G_0 costs at most n ANDs, so a target-only lower
bound factoring solely through ANY collection of fixed linear
observation ranks of this terminal residual span, including all
k-point universal interpolation obligations jointly, cannot
exceed n on G_f. The statement concerns target dependence
through those rank data alone, not an arbitrary observation
of the indexed function G_f or its selector-conditioned slices.
The same is true for any invariant of the span itself.

There exist f of superpolynomial AND complexity, by elementary
counting: a t-gate description on n inputs has at most
2^(t^2+2nt+2t+n+1) possibilities (two affine operands at each
gate, final affine output, padding shorter circuits). For
t=2^floor(n/3), that count is strictly below 2^(2^n) for
sufficiently large n. Some f therefore has C_times(f)>t.
G_f retains that lower bound on 2n+1 bits, while G_0 with
identical terminal span/rank data costs at most n. This is an
unconditional separation of the information retained by the
relaxation, not an explicit hard target or a SAT result.

If instead a common linear combination must be chosen before
the selector is set, use the actual synchronized available
space V_j=span{1,x_i,y_i,g_1,...,g_j} on X times Y (include z
if present), and regard all restrictions together as a single
linear map into B^Y. Its image grows by at most one per gate.
But single-output completion only requires the indexed tuple
of target residuals to belong to that synchronized image. It
does not imply that every individual residual, embedded in
some other selector slot, is independently available. This is
the distinction between a common coefficient vector and
independent coefficient vectors chosen after restriction.

## 5. Consequence and next research boundary

There is a rigorous positive cumulative demand for universal
interpolation in the synchronized span of acquired features,
from JOINT_INTERPOLATION_CAPACITY.md. This tranche shows why
the direct transfer by selector variation fails: it replaces
one synchronized computational feature by an entire family
of context-dependent observations. The exact wedge quotient
transport identifies what was lost. Even superlinear or
exponential revealed rank is not proof of superlinear
independent gate acquisition.

The next admissible hierarchy must retain the selector index
and coupled coefficient/factorization constraints across all
continuations. A candidate is an indexed family of
multiplication-quotient obstructions in the FULL synchronized
space, with a target-specific terminal condition that cannot
be satisfied by span saturation alone. Any proposed cost must
be checked against the two-block equality event and the
saturation wrapper above. One cannot infer a lower bound
simply by summing ranks across cuts, observation maps or
selector assignments. This does not rule out all joint
continuation hierarchies; the missing theorem is still a
target-to-independent-demand implication that survives
nonlinear reuse and can exceed linear gate scale.

No independent mathematical adjudication, Lean certification,
priority claim, explicit superlinear single-output lower bound
or SAT separation. The counting hard target is nonconstructive.

## 6. Exact finite evidence

Run PYTHONDONTWRITEBYTECODE=1 python3
research/SCC-001/selector_acquisition_replay.py from repo root.
Exact GF(2) regression (seeds 202612062 and 202612063):
256 actual histories, 1,536 gate updates, 11,520 paired wedge
identities, 1,536 joint observation rank equalities and 1,536
operand wedge capacity tests; common raw x projection checked
on every residual of every acquired gate. Equality chains
check 1,360 selector pairs at four depths (2 through 5),
exact wedge rank through depth 4 and three arithmetic-only
controls through depth 1024. All 308 saturation wrappers
(all Boolean f through three bits, 32 at four bits), 924 fixed
observation maps and 89 integer circuit-count comparisons pass.
The general statements use the algebraic proofs, not finite
enumeration. PASS capture 9a53d97d30e646df99ba2620d1a97028;
script SHA-256 92fa8d3638d52efd16aa3b0bcfb33c8ef668100831a7fec0db90aa83cca95d8b.
One oversized command was rejected before execution and
recovered with split writes. No independent execution attested.

Boundary: EXACT_PAIRED_WEDGE_QUOTIENT_TRANSPORT__PRETERMINAL_QUADRATIC_REVELATION__CONSERVED_INPUT_PROJECTION_CEILING__UNIVERSAL_SELECTOR_SATURATION__RESTRICTED_PAIRED_RANK_DEMAND__SYNCHRONIZED_SINGLE_OUTPUT_TRANSFER_OPEN.
