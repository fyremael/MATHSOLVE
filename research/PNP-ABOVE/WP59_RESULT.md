# WP59 — Computational compression with verifiable compositionality

## Reusable execution law, not a recursively expanded trace

For a deterministic transition T define Summary(T,a,b,n) to mean
T^n(a)=b. Two adjacent summaries compose with their lengths added.
If a single parameterized theorem establishes T^q(s(j+1))=s(j)
for every j, then T^(d*q)(s(a+d))=s(a) for every a,d. This is a
Lean theorem by induction, checked once. Concrete reuse also works
for genuine cycles. A mere binary decomposition of a trace does
not in general compress its evidence: distinct endpoints may need
distinct proofs. A universally quantified block law is different.

## Actual native countdown with exact original costs

Use the actual native program loop(body), where body is
elim 0 (const (cons nil nil))
       (cons (const (cons nil nil)) (var 1)).
The input is the native unary Data.ofNat n, represented in WP58
as a binary run descriptor. At stage j, the machine is evaluating
body with environment [Data.ofNat j] and the corresponding loop
continuation. The positive case consumes one unary element and
returns the native continuation tag. The zero case stops.

The fixed local proof establishes, for EVERY n,

  Steps(stage(n+1), 7, stage(n), 2*n+8).

The seven machine transitions and their charges are checked
symbolically using the upstream machine definitions. In particular
the variable read charges the full native logical tree size.
The zero stage takes three steps and costs five. Loop initialization
takes one step at zero cost. Exact native cost of a range is

  Steps(stage(a+d), 7*d, stage(a), d*(2*a+d+7)).

The charged costs compose: the sum over adjacent ranges agrees
with this closed form. Full execution takes 7*n+4 machine steps
and costs total(n)=n*(n+7)+5, returning nil. A separate Eval
derivation establishes program.Runs at that exact cost.

The native evaluator is deterministic, so the bounded clock
succeeds exactly when k>=total(n), and returns the original
failure nil otherwise. WP58's Related simulation transfers the
result through its packed clock, retaining all exact guard,
cost and fuel behavior. The theorem packed_clock_summary
describes the terminal decoded result at the scheduled 3*k+2
ticks; it does not evaluate that many ticks to check the claim.

## Executable range certificate

checkRange(start,finish,d,m,c) checks only three binary-arithmetic
equalities: start=finish+d, m=7*d, c=d*(2*finish+d+7).
checkRange_sound and checkRange_complete are Lean proofs that
this checker certifies the corresponding native Steps relation.
For this fixed, known program, the proof schema is constant in
the repetition count; a certificate has five binary integers.
For endpoints of bit length L, the step/count fields have O(L)
bits and the fee O(L) bits. Binary addition/multiplication and
equality have polynomial bit cost (even elementary schoolbook
arithmetic suffices). This bit-complexity estimate is analytical,
not a formal native bit-cost compilation of the Lean checker.
The checker does not materialize the input tree, run the native
machine or unfold the theorem's induction d times. It applies to
the fixed verified program, not an arbitrary untrusted program
asserting the same summary. The full budget outcome can be
deduced by the fixed clock_result theorem and a comparison.

## Point-observation barrier

Consider the abstract transition on Option Nat sending some i
to some(i+1) and none to none. To justify the endpoint some N
from some 0 after N steps using only point evaluations, any
sufficient set Q of queried natural states must include every
i in [0,N). Otherwise modify the transition solely at an
unobserved j<N to send some j to the absorbing sink none.
All recorded observations remain unchanged, yet the endpoint
is none. Lean proves oracle_observations_necessary and
oracle_query_floor, namely N<=card(Q).
This is a deterministic exact oracle observation lower bound,
not a lower bound for white-box transition circuits, randomized
approximate verification, interactive arguments or unrestricted
native computation. A succinct rule for the chain makes its
endpoint easy to derive; the difference is access to a verified
structural law, not the number of states or trace depth.

## Next research boundary

The first native example combines compact data with compact,
exactly checkable temporal summaries, including the original
logical charges. This is constructive for a fixed countdown
program, not an automated discovery method for arbitrary loops.
The universal interpreter can contain irregular and nested
computations for which no succinct summary is known. A general
proof calculus needs checked parametric block contracts and
costed composition rules, plus a noncircular existence bound
for a cofinal family of actual WP55 exclusion instances.
A single-run certificate does not certify ALL attempted
programs. No uniform compact escape checker, polynomial proof
existence, SAT lower bound, novelty or independent certification
claimed. The point-observation theorem explains why a generic
recursive trace split alone cannot establish these goals.

## Verification

Exact source-locked replay rebuilds sixteen protected predecessor
modules on managed SSD with pinned upstream compiled libraries.
Executable checks use the actual Lean definitions, including
small native machine/packed-clock comparisons and huge-counter
arithmetic-only certificates; no enormous native trace is run.
Development fixed local composition/coercion proof steps before
the locked replay.

Exact replay candidate dc214875ce8c2b3305d7ca4687b6606b29c3e92c.
All 21 theorem declarations and standard-axiom audit passed. Sixteen
protected predecessor modules freshly rebuilt; 18 stages took 127.925
seconds, 283 major faults and 15416 filesystem input blocks. WP59 and audit
took 13.277 seconds. Local proof-composition errors were resolved; two
unnecessary-sequencing linter warnings remain. Exact executable controls:
32 pairs of packed-clock success and insufficient-budget tests, 256 native
range/charge comparisons with deliberately incorrect certificate checks,
four arithmetic-only huge ranges with exponents 128,256,512,1024, and
64 oracle chains of lengths 0 to 63 (2016
actual changed-edge cases, since sum of range lengths is 2016).
All passed. Raw check log retained. No independent certification or
full-run enumeration for huge counters. Protected admission separate.
