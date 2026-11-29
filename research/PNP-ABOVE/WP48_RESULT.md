# WP48: Compatibility can carry the entire witness-search problem

## Construction and quantifiers

Fix an encoded input type and any native polynomial witness verifier V.
Take a shared bit-string interface b::w (the empty interface has default
flag false). Define the graph region by equality b = V(x,w), and the
accepting region by b = true. Both are native polynomial verifiers.
Both possess total native polynomial witness constructors on every x,
even on original NO instances: the graph region returns V(x,[])::[],
and the accepting region returns [true]. Thus both have polynomial
weighted bounds uniformly, with no premise on the complexity of V's
witness search.

Their intersection is exactly the marked accepted witnesses: every
original accepted w produces true::w, and every common accepted
interface decodes to an original accepted witness by stripping its flag.
The empty interface cannot be accepted jointly.

## Pointwise quantitative transfer

For any fixed native polynomial postprocessor A on witness bit strings,
if accepted witnesses for V map to accepted witnesses for W, a scoped
successful run c of cost t and weighted budget B can be followed by A.
The output size of c is at most t, hence at most B. The composed source
is let c A.code, with exact encoded length esize(c)+esize(A.code)+11.
A's actual execution cost s is bounded by its time polynomial evaluated
at B. Composition has run cost t+s+1. Therefore

    new weighted score <=
       2^(esize(A.code)+11) * B * (A.timeBound(B)+2).

This is a pointwise polynomial budget transfer, not just a reduction
of uniform decision classes. Marking and stripping are fixed native
polynomial postprocessors. Accordingly there are fixed polynomials
p,q such that, for every x and every B,

    LocalCheap(V,B,x) => LocalCheap(compatible(V),p(B),x),
    LocalCheap(compatible(V),B,x) => LocalCheap(V,q(B),x).

There is a total native polynomial witness solver for the common
interface if and only if there is one for the original verifier.
Specializing to the protected SAT witness relation gives the same
statement for SAT. This specialization is a mathematical corollary,
not a separate importing SAT bridge.

## Implications and limits

This identifies a barrier to proving hardness from local complexity:
even two uniformly cheap regions can carry the entire complexity of
an arbitrary witness relation in their overlap. It is not a proof
that their joint problem is superpolynomial. The graph region
explicitly contains the original verifier; the construction is a
generic representation theorem, not a new lower-bound invariant.
Nor is this a bounded-width SAT splitter, a communication lower bound,
or a proof of algebraic irreducibility. All original candidate bits
are shared; only the additional flag has length one.

In particular a one-bit *extra* interface flag must not be confused
with a one-bit complete separator in WP47. The full shared payload
has not disappeared. WP47's lifting premise fails for arbitrary
independently chosen local solutions. The compatibility construction
makes this failure precise.

The next substantive question is to obtain a quantitative obstruction
to producing a compatible interface on a concrete family, invariant
under efficient changes of representation. Counting interface
assignments or merely restating arbitrary witness search does not
establish that obstruction.

## Verification

Exact Lean source lock and managed SSD replay rebuild the five
protected predecessor modules from WP45, WP46 and WP47. The upstream
pinned compiled cache is retained; no HDD compilation or independent
rebuild of that cache is claimed. Internal kernel checking is not
independent public certification.

Exact candidate 68599bc0835e46b31e0fa3c8175fee4c908ef040.
All eleven declarations and standard-axiom audit passed, after two
local elaboration corrections. Fresh managed replay rebuilt five
protected predecessor modules; seven compilation/audit stages took
45.888 seconds total, zero major faults, 440 filesystem input blocks.
WP48 module and audit took 12.698 seconds. Raw receipts retained in
WP48_RECEIPTS. Protected admission remains a separate gate.
