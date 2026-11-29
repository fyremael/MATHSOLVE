# WP53 — Computational acquisition of evaluated algebraic bases

## Object: a succinct evaluation matrix

Given m Boolean circuits f_j on n common input bits, let v(a) be their
joint evaluation row in F2^m, and U_* the linear span of all 2^n rows.
The explicit evaluation matrix is not materialized. An evaluated
basis consists of actual assignments producing independent rows that
span U_*. Its output consists of at most m assignments, requiring
O(mn) bits, plus O(m^2) bits if their rows are also retained.

The basis of functions as abstract vectors is a different object.
A symbolic basis can be evident without knowing any assignment on
which a basis function is nonzero. The acquisition contract studied
here requires actual evaluation points, not merely function names.

## Output-sensitive exact acquisition

Maintain an echelon basis for the span U of already obtained rows.
Gaussian elimination defines a linear residual map R_U with kernel U.
Compose R_U with the supplied circuit outputs and ask the SAT search
oracle whether any assignment a makes R_U(v(a)) nonzero. This uses at
most O(m^2) additional XOR/OR gates, or O(m^2) Tseitin CNF clauses,
plus the original circuit description. A returned assignment gives
an independent pivot. Recompute the echelon basis and repeat.
A negative answer proves U=U_*; it is not inferred from the number
of attempts, from failed random sampling, or from local independence.

Each successful iteration adds exactly one independent row; if the
rank is r there are r successful iterations and one final negative
query, or fewer queries if the ambient dimension is already reached.
Thus at most r+1 search-oracle calls, with polynomial-size queries
and polynomial work outside the oracle. A decision SAT oracle can
implement a search query by ordinary input-bit self-reduction with
at most n additional decision queries. The algorithm is in FP^NP;
no unconditional polynomial-time acquisition algorithm is claimed.

The Lean trace theorem proves strict dimension increase and the
ambient dimension bound for arbitrary choice of missing row. The
exact one-dimension increment follows also from the ordinary span
insertion identity. The general circuit-to-CNF and oracle-complexity
analysis is mathematical, not a separate native Lean compiler proof.
The Python implementation uses actual Tseitin CNF and SymPy 1.14.0
DPLL2, rechecking every returned assignment and residual pivot.
It does not independently certify the solver's UNSAT answers.
Finite small cases are checked against exhaustive rows, larger
guarded cases against their known rank and explicit spanning rows.

## Acquisition hardness with constant-sized basis

For one supplied Boolean circuit f, the evaluation space has rank
zero if f is identically zero and rank one otherwise. A rank-one
evaluated basis must include an assignment a with f(a)=1. Even
PROMISED rank one, knowing the dimension does not produce that
assignment. The basis needs one point, of length n, not an
exponentially long description.

More generally a threshold rank>=k is in NP for explicit Boolean
circuit presentations: give k assignments with independent rows,
verified by evaluating the circuits and Gaussian elimination.
SAT reduces to the k=1, m=1 case; hence the threshold problem is
NP-complete. Exact rank is in FP^NP with O(log(m+1)) adaptive
decision queries by binary search on the threshold. The zero-rank
test is coNP-complete. These are ordinary complexity classifications,
using standard SAT completeness and elementary matrix rank facts;
not claims of new complexity classes or a formalized Cook reduction.

The native Lean one-column result is stronger than a decision-only
analogy: for ANY fixed native polynomial verifier V(x,w), define
the one-coordinate row to be 1 on accepted witnesses and 0 elsewhere.
Its full span is zero iff there is no accepted witness. Any list
of actual evaluation points whose rows span the whole evaluation
space contains an accepted witness on a YES instance. The native
extractSample program checks the list and selects an accepted
witness. Therefore a total native polynomial acquisition program,
required to be correct only on witness-bearing instances, gives
a total native polynomial witness solver, and conversely a witness
solver gives a singleton spanning sample. The converse may include
a redundant zero row on NO inputs; the stated contract is spanning,
not always an independent basis. The finite fixed-length circuit
application uses a verifier that checks the input length.

The complete rank or relation-membership contract is itself hard
even if no explicit basis is returned: an exact zero-rank query for
one column decides SAT. Merely retaining the original circuit and
evaluating it on supplied assignments does NOT meet the acquisition
contract. Such pointwise evaluation may be efficient while discovery
of a nonzero evaluation point is not.

## Boundary and significance

This gives a concrete task whose output size is polynomial but whose
acquisition is SAT-search hard, even with only one function and one
basis point. It removes any explanation based on exponential basis
size, count of consequences or explicit truth-table expansion.
The rank-growth law also localizes the expensive operation: find a
new independent realization or certify none exists.

It is a complexity classification and an output-sensitive algorithm,
not an unconditional superpolynomial computational lower bound.
A general SAT solver need not build evaluated bases for arbitrary
other presentations, and not every executable algebra representation
must provide the particular rank or sampled-basis interface above.
The task is relevant only if an independent argument establishes
that the required computational structure entails such discovery.
No claim that arbitrary successful computations must use this
algorithm or discover this basis. No P versus NP resolution,
novelty claim, or independent certification.

## Evidence

The author-side experiment uses 64 generated circuits with exhaustive
evaluation controls, 12 succinct guarded systems on 16-40 bits with
planted rank 1,3,5, and one zero-rank control. All 282 actual SAT
calls passed; the largest query had 182 clauses. These structured
instances test correctness and avoid explicit expansion, not a
performance or hardness benchmark. Exact native Lean replay on the
managed SSD uses all ten source-locked protected predecessor modules;
the pinned upstream compiled library cache is retained.

Exact replay candidate 916dee4f6fb648b4128719f086bc037425d05f11.
All fourteen theorem declarations and standard-axiom audit passed.
Ten protected predecessors freshly rebuilt. Twelve stages took 71.688
seconds, with 34 major faults and 3152 filesystem input blocks. WP53
and audit took 10.014 seconds. Earlier concrete field inference timed
out; generic field proof and explicit field import resolved it. Two
unused-section-variable linter warnings remain. Author-side 282 SAT
calls passed. No independent attestation, HDD compilation, or
unrestricted lower bound. Raw receipts retained. Protected admission
is a separate gate.
