# WP55 — Native diagonal acquisition calibration

## Unconditional finite-budget lower bound

Fix B>=0, u=unary(B), and the native sized encoding of u.
WP45's total bounded interpreter generates a list A_B of exactly 2B
attempted outputs. It includes the actual output of every program c
on u whenever 2^esize(c)<=B and its successful run has time t<=B.
The list can also include malformed, repeated or timed-out default
outputs; excluding them is conservative, and does not undermine
coverage. This is an overapproximation, not the set of exactly the
programs whose weighted cost is <=B.

Define V(u,w) by w notin A_B. The Lean source constructs the actual
native polynomial program: bounded attempts, bit-string equality,
a Boolean fold for membership, and negation. No hypothetical
efficient oracle for unbounded program evaluation is used.
For n=Nat.size(2B) we have 2^n>2B. There are exactly 2^n strings of
length n, so a witness outside A_B exists at that length.
Every accepting run on u has either 2^esize(c)>B or t>B.
In particular no successful program, even one chosen specifically
for u, has 2^esize(c)*(t+1)<=B.

This is a lower bound in the unrestricted native instruction language
at the specified budget, not a restricted search strategy, and is
not explained by output length. For any fixed program its description
threshold is eventually met, so successful runs take more than B.
The bound follows by diagonal exclusion, not a new independently
computed algebraic structural invariant. The verifier is specifically
constructed against the entire bounded program class.

## Density and randomized candidate generation

For any length n at least 2^n-2B of its strings are accepted.
Taking n=Nat.size(4B) ensures at least half of the strings are
accepted (strictly more than half if B>0). This proves that absence
of short deterministic programs within the budget is compatible with
abundant witnesses. Uniform sampling with independent external random
bits succeeds with probability >=1/2 on that length. The claim is
about candidate generation, not the cost of certifying the candidate
or a randomized simulation of the native deterministic cost model.
There is no contradiction: external randomness is not a free fixed
program description.

## The padded upper bound

The input u occupies 2B+1 encoded units. A short escaping witness can
be hardcoded by Prog.const. Its size is esize(w)+14 and run time
esize(w). The proof uses esize(w)<=4*Nat.size(2B)+1 and
2^Nat.size(2B)<=2*(2B+1) to bound the score by the polynomial
p(X)=2^19*(2X+1)^4*(8X+2) at X=esize(u).
WP45's uniform selector then supplies a total native polynomial
solver for V. Thus the lower bound is linear in input size and
does not establish an NP separation. The construction's explicit
unary padding is essential to its known verification upper bound.

## Compact input: the precise outstanding obstruction

Use B itself as binary encoded input, and run the bounded programs on
B itself, not on unary(B). Define the semantic relation C(B,w) by

    w notin attemptsP(selfClockedUniversal)(unary(B), B).

Exactly the same pigeonhole argument gives a short witness of length
Nat.size(2B). The same exclusion applies to native programs operating
on B. The known direct verifier enumerates 2B attempts under a B
clock. It runs in time polynomial in the numerical budget (and
the candidate length), not necessarily polynomial in the binary
input length. Expanding the unary budget is not a free transformation.

compact_verifier_boundary proves that if there were a fixed native
polynomial verifier agreeing with C, it would have no total native
polynomial witness solver, under the explicitly stated cofinality
premise: for every natural-coefficient polynomial p, some B has
p(esize(B))<=B. This premise follows analytically by choosing B=2^k:
esize(B)<=4(k+1)+1, and every fixed polynomial in k is eventually
bounded by 2^k. This elementary growth comparison is not separately
formalized in this tranche.

With the ordinary machine-model concordance and a length check
w.length=Nat.size(2B), an efficient compact verifier would yield a
polynomially balanced NP witness relation whose search is not in P,
and hence P!=NP. This conclusion is conditional on the efficient
verifier, not evidence that it exists. The short-witness restriction
can be added without changing the lower bound because every accepted
short witness is still outside the attempt list. It is not legitimate
to transfer the padded verifier's time bound through binary encoding.
No efficient verification algorithm for compact escape is supplied.

## Implication for necessary acquisition

WP54 transfers independently obtained acquisition lower bounds to
solvers of restriction-closed families. WP55 calibrates that goal
with a native relation that excludes every computation in a charged
finite budget, despite logarithmic output and high witness density.
It also pinpoints the cost: the known test for exclusion performs the
bounded universal search itself. A succinct, independently checkable
exclusion certificate with short auxiliary data would need its own
soundness and completeness proofs; checking an attempted output alone
or counting its subsequent consequences does not suffice.
This is a diagonalization/description-time calibration, not a
novelty claim, an algebraic demand inequality for ordinary SAT, or
an unconditional superpolynomial lower bound for polynomially
verifiable witness problems.

## Verification scope

Native Lean declarations use WP45's actual bounded universal machine,
not a simulated black-box oracle. Fresh replay rebuilds the twelve
source-locked protected predecessor modules WP45–54. Existing pinned
upstream compiled libraries are reused. No independent attestation
or certification, and no empirical benchmark of the universal
interpreter's runtime.

Exact replay candidate f94f6b67ac7217159a645329429336f57e4b5381.
All 19 declarations and standard-axiom audit passed. Twelve locked
predecessor modules freshly rebuilt. Fourteen stages took 83.695
seconds, 3 major faults, 464 filesystem input blocks; WP55 plus audit
took 11.364 seconds. Initial replay failed two local elaboration
steps, corrected in the final candidate; density and compact-input
lemmas added. Three harmless linter warnings remain. No new empirical
interpreter benchmark or independent certification. No HDD compilation.
Protected admission is a separate gate.
