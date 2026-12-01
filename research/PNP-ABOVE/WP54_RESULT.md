# WP54 — Necessary acquisition: restriction closure, not a single run

## Default-witness obstruction

Fix any native polynomial verifier V. The optional verifier W accepts
every false-headed string (including the empty string with default
head false), and a true-headed string precisely when V accepts its
tail. A fixed constant empty-string solver has polynomial weighted
budget on EVERY input, irrespective of the difficulty of V.

The marked row of W is its head bit on accepted strings and zero on
rejected strings. This is WP53's verifierRow for WP48.compatible V.
The default witness has row zero. The full marked span is nonzero
iff V has a witness. On every such input the default witness fails
the complete-span contract. A complete evaluated sample must contain
an accepted true-headed string; native strip recovers a V witness.

universal_extractor_boundary proves: if ANY native polynomial solver
of W can be used to obtain a native polynomial complete-sample
acquisition program (even correct only on original YES inputs),
apply it to the constant solver to get a polynomial solver of V.
For a universal SAT verifier the usual complexity implication needs
the relevant model bridge. This does not prove no source-aware
polynomial extractor can exist: such an extractor must solve the
hidden problem itself. The unconditional obstruction is to completeness
of the default output, and extraction from identical default responses
alone. No P != NP inference.

## Positive necessity theorem

Let f map realizations into a finite-dimensional vector space M over
K. Maintain a list xs of sampled realizations. An exact query finds w
with f(w) outside the span of the sampled rows, or returns none iff
no such realization exists. The algorithm acquire with fuel k is
complete whenever

    dim(fullSpan) <= dim(sampledSpan) + k.

Each successful query strictly increases dimension; a negative answer
establishes completeness. At most k calls are made. In particular
fuel dim(M) suffices from the empty list, regardless of which outside
row a solver returns. This works for arbitrary fields and even an
infinite realization domain, with no implicit bound on query costs.

solverNext_exact constructs this oracle from a native polynomial
witness solver S for the restriction verifier R, given a context
map param(xs) with the exact outside-span equivalence. Recheck
R(param(xs),S(param(xs))); a NO result cannot pass the recheck.
restriction_solver_acquires proves completeness and at most dim(M)
calls. The context map and repeated adaptive loop are not separately
compiled as native Lean programs.

## Charged Boolean circuit specialization

Given explicit Boolean circuits with m outputs, n witness bits and
a validity predicate, take f(w) to be the output vector on accepted
witnesses and zero on rejected ones. Gaussian elimination supplies
a residual linear map with kernel the sampled span. A query circuit
combines validity, outputs, and the nonzero residual test, adding
O(m^2) Boolean gates. The at most m retained points occupy O(mn)
bits. Evaluation, rechecking and echelon updates are polynomial.
Each query has a polynomial Tseitin encoding (as in WP53).

Let N be the original encoded circuit size, including declared
inputs and outputs. For fixed encodings and the above construction
there exist fixed polynomials h,p such that query sizes are <=h(N)
and total non-solver work <=p(N). For a uniform total correct
witness-search solver of runtime <=T (nondecreasing), acquisition
takes at most

    p(N) + m*T(h(N)).

A decision solver needs ordinary witness self-reduction: at most
n+1 calls per restriction with polynomial encoding growth. Then
the factor is m*(n+1), with adjusted h,p. These are ordinary
circuit-model resource estimates, not a native compiled adaptive
algorithm. An independent lower bound on acquisition would transfer
to a uniform solver of the restriction-closed family, not necessarily
to its runtime on the unmodified input.

## Meaning and limits

Single successful solver outputs need not contain marked structure.
Uniform correctness over a restriction-closed family supplies the
capability to acquire it as a black-box subroutine with charged
polynomial overhead in the explicit circuit setting. This is
reduction-based necessity, not a claim that an actual run visits
specific states, constructs a basis, or uses a particular algorithm.
Rank growth bounds the number of discoveries, not the work needed
to make them. A noncircular independent computational demand bound
remains missing. No superpolynomial lower bound or novelty claim.

The parallel SCC compositional condensation and lossy spectral
transport results address different gate-level certificates. WP54
does not assume their measures computable or force a solver to
realize a given gate representation. Next: find an independently
certifiable demand for restricted realizations, with a justified
capacity ceiling under native computation, not merely a restatement
of SAT witness search.

## Verification

Exhaustive finite controls cover every subset of the eight three-bit
rows and all possible outside-row choices through memoized reachable
span/fuel/call states. Also all 256 truth tables on three witness bits.
Author-side checks, not independent attestation or proof by enumeration.
The exact managed SSD replay rebuilds WP45–53 protected modules;
pinned upstream compiled libraries are retained.

Exact replay candidate 18af0705abceba63196e79dc467225862fa81d46.
15 theorem declarations and standard-axiom audit passed. Eleven
protected predecessor modules freshly rebuilt. Thirteen stages
took 71.899 seconds, 333 major page faults and 29768 filesystem input
blocks. WP54 and audit took 10.110 seconds. The development tool
call timed out; its abandoned import link was removed after checking
no active process remained. The fresh exact replay passed without
source changes. Two harmless linter warnings remain. Finite checks:
256 row sets, 2232 reachable states, 5376 pivot choices, 256 optional
truth tables (255 witness-bearing). No HDD compilation or independent
certification. Protected admission is a separate gate.
