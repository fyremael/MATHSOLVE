# WP50 — Executable marked algebra and quantitative transport

## Object and admissible transformations

A witness presentation consists of an encoded input type and a fixed
native polynomial verifier V(x,w). Its fibre at x is the set of accepted
bit strings. For finite fibres the Boolean function ring is the usual
coordinate ring (WP41's evaluation identification); for arbitrary fibres
we use the full function ring, without asserting a finite polynomial
presentation. A marked equivalence carries fixed native polynomial maps
in both directions, preserving acceptance and mutually inverse on the
accepted fibres. The maps may depend on x. Pullback induces an abstract
ring isomorphism, with actual programs for transport of the point
coordinates. No polynomial-time algorithm on arbitrary ring elements
represented as full tables is asserted.

More generally a reduction V -> W supplies a native polynomial input
map A, recovery program L(x,w), acceptance-preserving recovery from
every accepted W(A(x),w), and existence preservation from V to W.
These reductions compose by the explicit program
A2(A1(x)), L1(x,L2(A1(x),w)). Ordinary uniform solver transfer is
a corollary. The pointwise bound below is stronger: the successful
program on the transformed instance can depend on that instance.

## Charged transport law

Suppose a scoped program c successfully produces w for W(A(x),w) in
cost t with weighted score <=B. Execute A, then c on A(x), then form
the pair (x,w) and execute L. This uses actual native let, cons and
variable primitives, with the old input retained. If r and s are the
actual costs of A and L, respectively, the program has encoded size
esize(A.code)+esize(c)+esize(L.code)+48 and execution cost
r+t+esize(x)+esize(w)+s+6. The output size of c is at most t, and
t+1<=B. Thus with m=B+esize(x), and P_A,P_L the certified time
polynomials, the joint weighted score is at most

    Q(m)=2^(esize(A.code)+esize(L.code)+48)
          * m * (P_A(m)+m+P_L(m+1)+8).

This is a fixed polynomial once the transformation programs are fixed.
Its coefficient accounts for their descriptions; their running times
and all relevant data copying are charged. There is no implicit use
of an uncharged inverse isomorphism. Consequently every executable
marked equivalence gives polynomial transport in both directions, on
the same input, and preserves polynomial affordability. The claim is
for each fixed transformation, not uniform across arbitrary large
transformation programs at unit cost.

## Boundary

This is an upper-bound transport law, not an independently estimated
lower-bound demand. In particular it shows why quotient invariants
must be paired with the cost of realising their marked coordinates,
not just a proof of an abstract isomorphism. It does not show that
a large minimal syzygy module or a complicated presentation forces
any computational lower bound. It does not establish an unrestricted
conservation inequality with positive superpolynomial demand, or
P versus NP separation. No novelty claim.

## Verification

Native Lean source and source-lock replay on managed CHAD SSD, with
all protected WP45–49 modules freshly rebuilt. Retained upstream
compiled libraries are reused; no independent certification claimed.

Exact candidate fa41ead0de2e8f7335b43f7e71a56ecd91617005.
All seven theorem declarations and the standard-axiom audit passed
on the first Lean attempt. Seven protected predecessor modules were
freshly rebuilt. Nine stages took 72.359 seconds, with 3645 major page
faults and 318720 filesystem input blocks. WP50 and audit took 14.569 seconds.
Raw receipts retained in WP50_RECEIPTS. No HDD compilation.
Protected admission remains a separate gate.
