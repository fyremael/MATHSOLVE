# WP52 — Acquisition of reusable marked response structure

## Independent demand: rank, not number of consequences

Let a source presentation x determine a parameter a. Preprocessing
produces a persistent binary state S(a). A fixed online evaluator receives
S(a) and a query q, but not a or x. It must return the marked response
R(a,q) exactly for every permitted query. It may do unlimited computation,
and the acquisition procedure may use arbitrary nonlinear compression.

If there are 2^r parameters whose entire response profiles are pairwise
different, their states must be pairwise different. A variable-length
binary state of maximum length L has only 2^(L+1)-1 possibilities,
including the empty string. Hence r <= L, exactly, not just up to an
additive constant. The Lean argument constructs an injective sentinel
packing into the nonzero length-(L+1) strings. It does not assume a fixed
length, prefix-free representation, or a linear acquisition map.

If the state plus a whole additional d-bit transcript determines the
response profile, the same argument on their concatenation gives

    r <= L+d.

Here d bounds all extra source information in the specified interaction,
not the cost of an individual query. A transcript may be adaptive, but
the query schedule/decoder must not supply additional uncharged
parameter-dependent information. This theorem permits arbitrary
dependence of the transcript on a; it does not simulate all native
memory reads as single-bit operations.

## Algebraic instance: incremental linear response acquisition

Over F2 let a belong to F2^m, with query responses q dot a. Let U be the
span of all allowed query vectors and let r=dim U. The response map
a -> (q dot a)_(q in U) is linear, with kernel U^perp. The quotient
F2^m/U^perp has dimension r, hence 2^r distinct response profiles.
Choosing a linear section of this quotient gives a family indexed
by r independent bits to which acquisition_bits applies.

There is an exact matching storage upper bound: choose a basis
u_1,...,u_r of U and retain the r responses u_i dot a. Every allowed
query is a linear combination of the basis, so all responses can be
reconstructed from the acquired bits. This is true even if there
are 2^r queries and many more algebraic consequences. For fixed
basis, Gaussian elimination and binary dot products provide explicit
finite algorithms. The storage bound does not assert their optimal
execution time, and no uniform polynomial basis construction for
an arbitrary succinctly specified query set is assumed.

Now suppose previously available source information is exactly the
response to a subspace U0, and additional queries span U1 together
with U0. For any fixed realizable old response, the remaining
parameters form a translate of U0^perp. The new response differences
form the image of the map from U0^perp to U1*, with kernel U1^perp.
Its dimension is dim U1 - dim U0. Thus the old response held fixed
leaves 2^(dim U1-dim U0) distinct new profiles. The same injection
argument yields a tight incremental worst-case storage bound

    additional bits >= dim U1 - dim U0.

An extension of a basis of U0 to U1 achieves equality. The same bound
holds for any fixed previous response, if all compatible parameters
are allowed, and the retained old state contains no extra information
about them. For nested query spaces, these dimension increments
telescope. If earlier state contains hidden surplus information,
the incremental claim does not apply; the bound on the full joint
retained profile still does. This is a genuine amortization law for
the specified acquisition interface: acquire a basis response once,
reuse it arbitrarily without a second information charge. All actual
subsequent evaluation work is still charged separately.

These rank identifications are elementary linear algebra derivations;
the Lean source checks the general binary-family lower bound and
the native runtime consequence, not a separate matrix-rank quotient
formalization.

## Nonlinear closure: exponentially many independent functions are not
exponentially many independent response bits

Take a in F2^m, and the permitted queries indexed by subsets I of the
m coordinates, with response product_(i in I) a_i. The 2^m monomials
are linearly independent as Boolean functions: their evaluation matrix
on supports J has entries 1[I subset J], and is triangular with unit
diagonal in a subset-compatible order. Thus the linear span of response
functions has dimension 2^m, yet the profile family contains exactly
2^m distinct profiles (the singleton queries recover a), so its binary
information demand is only m. Retain a itself and evaluate each
monomial by multiplication. This is not a claim that outputting all
2^m entries costs only m; it concerns the retained shared object and
the ability to answer queries individually, on demand.

The relevant independence in the acquisition theorem is joint
variability of response coordinates, not linear independence of
functions on the source space. Outside linear response families the
two notions can differ exponentially. In particular a large rank
of a truth-function span or a large number of generated syzygies
cannot be substituted for the log-cardinality of jointly realizable
profiles without a separate argument.

## Native cost and the decisive ceiling

For the pinned native model, a run producing S(a) in t steps satisfies
length(S(a)) <= esize(S(a)) <= t. If every acquisition run has t<=B,
then B>=r. This is a native acquisition-time lower bound under the
stated retained-state interface, regardless of reuse or nonlinear
compression. It is not a lower bound for arbitrary computations
that continue to access the original source. The existing source
may already contain a basis description; no expensive acquisition
follows merely from the number of potential responses.

In fact the same separating-profile argument bounds r by n when
all deterministic source presentations are bit strings of length <=n.
Each source determines its profile; pairwise different profiles
require pairwise distinct sources. Therefore independent response
information alone cannot supply superpolynomial demand in the
source length. A single succinct target may yield exponentially
many distinct consequences without possessing exponentially many
independently variable response bits. That is the precise ceiling
on this proposed structural measure.

The desired next mechanism must lower-bound the *computation* needed
to obtain a basis or executable representation, even when its
information content is small, rather than the number of basis bits
or consequences. Such a bound must cover arbitrary acquisition
algorithms and not assume a particular elimination procedure.
No such unrestricted superpolynomial bound is established here.
No novelty claim or independent certification.

## Verification

Source-locked native Lean candidate with nine protected predecessor
modules rebuilt on managed SSD. Upstream compiled libraries retained.
Finite rank/response controls test the linear-algebraic interpretation,
not asymptotic hardness.

Exact replay candidate e6e2088ad0e2613122e3d2c8836043912b779427.
All ten theorem declarations and standard-axiom audit passed, after
correcting one local list-index proof on the initial attempt. Nine
protected predecessor modules freshly rebuilt. Eleven stages took
53.022 seconds, with 10 major page faults and 232 filesystem input blocks.
WP52 and audit took 9.106 seconds. Two harmless linter warnings remain.
Finite controls passed 512 rank-extension systems, 7010 conditional
fibres, 12 variable-length counts and eight nonlinear closure controls.
Author-side regression, not independent attestation. Raw receipts
retained. No HDD compilation. Protected admission is a separate gate.
