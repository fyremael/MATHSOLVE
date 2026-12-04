# WP61 — Exact dynamical closure and charged observable acquisition

## The mathematical contract

For a state transition F and observable map phi, certify a global
identity phi(F(x))=K(phi(x)). The Lean closure_iterate theorem
transports every iterate. With per-step natural charge c(x) and
readout row satisfying c(x)=row(phi(x)), charged_closure transports
the augmented state (phi(x), accumulated charge) as well. These
theorems are general semiconjugacy statements. When K and row are
linear, augmentation is the block operator [K,0; row,1].
No approximation, fitted spectral model or convergence assumption.

If the chosen observables do not determine the requested output,
closure alone is insufficient for full state reconstruction.
The proof checker must also verify the required readouts. A law
valid only on a guarded domain must be used only while that domain
is respected. Resource costs belong to the actual represented
transition, not to the arithmetic cost of predicting it.

## Acquisition rather than template recognition

For an explicit rational polynomial map F, the pullback P sends
a polynomial g to g composed with F. Start with requested output
polynomials, reduce them by exact coefficient elimination, and
repeatedly append a nonzero residual of P(g) outside the current
span. Normalize the pivot. Continue until every basis row closes,
or a degree/rank resource limit is encountered. This is a Krylov
closure procedure in the polynomial function space, not fitting
a trajectory. The returned K has rows expressing each pullback
in the basis, and R expresses the requested readouts.

The exact coefficient checker verifies all identities
phi(F(x))=K phi(x), requested(x)=R phi(x), independently of the
acquisition reduction routine. It uses rational polynomial
arithmetic, no numerical tolerance. It shares SymPy's arithmetic
with acquisition and is not an independently implemented CAS or
formally verified polynomial checker.

Minimality: every inserted residual belongs to the linear span of
the pullback iterates of the seeds, by induction on insertion.
At successful termination the span is invariant and contains the
seeds. Conversely every invariant subspace containing the seeds
contains every iterate and thus their span (Lean orbit_span_le).
Consequently the acquired space is precisely the least invariant
linear space containing those polynomial seeds; pivot independence
follows from elimination. This is a mathematical argument for the
algorithm, not a Lean proof of the Python implementation. Minimality
is relative to exact linear polynomial observables and the required
readouts, not all possible representations or nonlinear encodings.

Rank and degree caps are implementation limits, not nonexistence
certificates. For the example x->x^2 with requested x, pullback
iterates are the distinct monomials x^(2^j), proving independently
that no finite-dimensional polynomial linear closure containing x
exists on the full rational state space. The program reports a
degree cap, not this proof. Other representations, finite domains,
or different observables may behave differently.

## Native state-transforming case

The native Prog loop operates on Data.cons(ofNat r)(ofNat a).
Each positive block moves one unary token from remaining r to
accumulator a; the zero branch returns the accumulator.
Lean block_exact proves for all natural r,a:

  Steps(stage(r+1,a), 16, stage(r,a+1), 2*r+2*a+14).

The native cost comes from the actual interpreter rules. The
positive stage with remaining R>0 has fee 2*(R+a)+12.
The exact accumulated charge for d blocks from (R,a), d<=R,
is d*(2*(R+a)+12). The guarded condition is essential: the
affine extension to negative remaining counts is not a claim
about the native loop beyond its exit. The zero branch takes
eight steps and costs 2*a+7. Initialization adds one step at
zero fee. whole_execution proves the actual native result
ofNat(a+R), 16*R+9 steps, and exact fee
R*(2*(R+a)+12)+2*(a+R)+7.

Native_operator and op_conserved verify the affine state law
and conservation of r+a and per-block charge. operator_range
proves the operator's repeated action for all admissible ranges.
The acquisition input is the explicit polynomial update extracted
from this proved block, not arbitrary native program syntax.
Including the running charge z, the requested readouts are r,a,z.
The algorithm independently adds the constant observable 1 and
discovers the four-dimensional operator on (r,a,z,1):

    [1 0 0 -1]
    [0 1 0  1]
    [2 2 1 12]
    [0 0 0  1]

This operator covers the changing native data and exact original
charge. It is not a constant-output consumer. It has a conserved
quantity r+a and polynomial-growth powers. The loop ends at
r=0; the terminal cost must be added separately.

## Nonlinear closure controls

Use triangular maps (x,y,z)->(x+y^p,y+b,z+x), with p=2..6,
b=1,2; z accumulates x as an abstract charge, not a cost of
an independently compiled native program. On nonnegative initial
x,y the charge is nonnegative. Exact acquisition from x,y,z
finds dimensions p+3 (5..9), adding the necessary polynomial
observables. The checker accepts every exact identity and rejects
each single-coefficient mutation of K and each readout mutation.
For p=2,b=1 and zero start, the independent closed form at n is
x=n(n-1)(2n-1)/6, y=n, z=n(n-1)^2(n-2)/12. Exact matrix
powering agrees even at n=2^1024.

Binary powering uses O(log n) matrix products/vector products,
not O(n) transitions. This is an arithmetic operation count,
not a general bit-runtime bound: coefficients, dimension, the
polynomial basis and output bit length can be large. For these
fixed unipotent examples powers have polynomial growth in n,
so entries have O(log n) bits, and ordinary exact arithmetic
has polynomial bit cost. The initial polynomial representation,
coefficient expansion and closure acquisition are separately
charged; no uniform polynomial bound is claimed for arbitrary
maps. The Python code is tested, not compiled into the native
cost model. No external independent attestation.

## Research boundary

The theorem gives an exact transfer from verified closure to
execution and charge. The experiment acquires genuinely new
basis observables from explicit transition polynomials; it is
not yet an automatic native program-to-polynomial extractor.
It covers a guarded native block family and an explicit nonlinear
abstract family, not every bounded universal-interpreter attempt.
The missing boundary is to acquire these polynomial or other
closed representations from general native source with
guard preservation, quantitative acquisition cost, and coverage.
An exact finite closure may not exist, and a small matrix does
not imply a small acquisition cost. No compact escape checker,
short-certificate existence theorem or unrestricted SAT lower
bound is proved. No novelty or certification claim.

## Verification

The native proofs use the exact pinned upstream machine and
cost definitions; fresh replay rebuilds eighteen protected
predecessors on managed SSD. The separate Python checker uses
SymPy 1.14.0. Initial checker falsely rejected equal polynomials
because internal representations compared unequal; corrected
to exact coefficient dictionaries, reran all controls. The
retained logs describe the final tests. All earlier mathematical
proofs are author-side, not independent certification.

Exact replay candidate b6778805d13e99894f1219b1db6c05a170b8efe6.
All ten theorem declarations and standard-axiom audit passed. Eighteen
protected predecessor modules freshly rebuilt; 20 stages took 109.221
seconds, 1230 major faults and 79760 filesystem input blocks. WP61 and audit
took 9.557 seconds. Two harmless linter warnings and a ring tactic
suggestion remain. Executable Lean controls: 2048 native range/fee
and operator comparisons and 256 compressed-clock success/timeout pairs.
Python: 2176 native arithmetic and 1080 nonlinear trajectory comparisons,
20 tampered certificates rejected, eight huge cases at exponents
128,256,512,1024, and degree-cap squaring control passed. Both huge
1024-exponent cases used 1025 matrix/vector products. No actual huge
trace execution. Raw logs and control hashes retained. Protected
admission is a separate gate; no independent certification.
