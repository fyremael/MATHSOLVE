# WP49 — Average weighted capacity and singleton coordination

## Exact average-case statement

Fix a native polynomial witness verifier V and finite challenge sets E_n.
Define Cheap_p(x) by the existence of a scoped program c with an actual
accepted witness run of cost t and 2^esize(c)*(t+1)<=p(esize(x)).
A sequence of events P_n is called small if for every integer k>=0
there is N such that for n>=N,

    |{x in E_n : P_n(x)}| * (n+1)^k <= |E_n|.

On nonempty finite sets under the uniform measure this is precisely
negligible probability (up to equivalent conventions for inverse
polynomials). No probability oracle or uncharged preprocessing is used.

For each fixed polynomial p, the actual native universal selector WP45
succeeds on EVERY x in Cheap_p, whether or not it succeeds elsewhere.
Conversely every successful run of a fixed native polynomial algorithm S
is in Cheap_q for q=2^esize(S.code)*(S.timeBound+1). These inclusions imply

    all fixed polynomial witness solvers have negligible success
      iff
    every fixed polynomial weighted budget succeeds on a negligible
    fraction of the challenges.

No uniform bound over all polynomials at once, no shared exceptional
set, and no distributional efficiency of sampling arbitrary E_n is
asserted. The algorithm is total on all inputs. The two-sided pointwise
budget conversion of WP48 also transfers this average-case criterion
in both directions between V and its two-region compatibility verifier.

## A conditional family, with an exact easy control

Let F be a fixed native polynomial program on bit strings, globally
injective. E_n is the set of its images of all n-bit strings. The image
has exactly 2^n distinct outputs, so the uniform image distribution is
the pushforward of uniform n-bit strings. For length-preserving F these
are n-bit outputs, and the encoding size is between n and 4n+1. The
native inversion verifier uses actual upstream bit-string equality,
testing F(w)=y.

Assume every fixed total native polynomial algorithm inverts on a
negligible fraction of E_n. This is an explicit deterministic
average-case one-way assumption, not an existence claim. A standard
uniform probabilistic one-way permutation assumption implies the
deterministic condition given the relevant model concordance; no such
concordance is proved in this tranche.

Apply WP48. The graph region checks b=[F(w)=y], the accepting region
checks b=true. Both have unconditional total polynomial local
witness constructors on every input. The common accepted interface for
y=F(w) is exactly true::w. By the average-case theorem, for every fixed
polynomial p and every k, eventually the fraction of challenges with
weighted compatible-witness budget <=p(esize(y)) is <=(n+1)^(-k).
Thus almost every challenge lies beyond each specified polynomial
weighted budget, conditionally. It is not an unconditional lower bound.

## What the algebra forgets

The function ring on the singleton common-witness set is isomorphic
as a ring to the coefficient ring via evaluation at its unique point;
the inverse sends scalars to constant functions. Lean constructs this
abstract isomorphism over any commutative coefficient ring. Over F2
it is the Boolean coordinate ring. For fixed length n, this is also
the quotient of the Boolean polynomial ring on n+1 interface bits by
the vanishing ideal of the unique point, by the Boolean evaluation
identification recorded in WP41_BOOLEAN_IDEAL_CANDIDATE.md. The latter
identification is the mathematical interpretation, not a new Lean
polynomial-ideal quotient bridge.

The identity program F(w)=w gives an exact easy-inversion control:
the same singleton coordinate ring for every challenge, but a total
polynomial inverter succeeds everywhere, and the weighted-budget
smallness property fails. Consequently under the stated one-way
assumption, abstract solution-coordinate-ring isomorphism type alone
cannot distinguish this hard family from its easy counterpart. The
algebra does not provide a uniform computation of the coordinates.
Marked generators, the succinct presentation, and the cost of
obtaining an evaluation homomorphism are different data.

No algebraic syzygy lower bound, proof of one-way functions, SAT
separation, or novelty claim is made. The conditional result localizes
the missing computational demand; it does not derive that demand from
static quotient invariants. A concrete unconditional resource lower
bound remains open.

## Verification boundary

Exact locked native source and managed SSD replay, rebuilding protected
WP45–48 predecessors. Existing upstream compiled dependencies are
reused, not independently rebuilt. Internal Lean verification is
not independent public certification.

Exact replay launch candidate cf4470252b8d6dbc9631c7a2260f70af864cda63;
subsequent documentation-only candidate d11aa90. All 16 theorem
declarations and standard-axiom audit passed, after correcting two
local elaboration failures in the initial candidate. Six protected
predecessor modules freshly rebuilt. Eight stages took 85.218 seconds
total, 10 major page faults, 984 filesystem input blocks. WP49 module
and audit took 13.223 seconds. Raw receipts retained in WP49_RECEIPTS;
protected admission remains a separate gate. No HDD compilation.
