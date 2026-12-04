# WP62 — Native symbolic extraction and guarded resource laws

## Scope and exact semantics

WP61 acquired invariant linear polynomial observable spaces from
explicit supplied polynomial dynamics. WP62 removes the manual
transition specification for a restricted family of actual native
programs. The input is native Prog syntax, not an equation or
sampled execution. Two opaque unary tails r,a and ordinary
symbolic nil/cons constructors describe the environment. The
interpretation of a Shape is exactly a native Data tree on every
pair of natural parameters. Shape.fee computes its exact logical
size as a nonnegative affine function in r,a. This is independent
of the physical representation of the tree.

extract recursively handles native nil, literal, variable, cons,
let and elim instructions. Variable access uses the native
out-of-range nil convention; var charges one plus logical size,
const charges size, cons/let/elim include the native unit charges.
An elim whose scrutinized symbolic constructor is known follows
that branch, binding the head and tail exactly as native Eval
does. An unknown unary tail cannot be assumed nil or nonnil.
Extraction rejects that case and rejects nested loops.
extract_sound proves every successful extraction on every
symbolic environment agrees with Eval in both output and fee for
ALL natural r,a. This is an induction on source syntax, not
verification by representative runs. The method may reject
programs that are actually summarizable; no completeness claim
outside the extracted fragment.

## Guarded dynamics

For a loop with native input pair (remaining,accumulator), supply
two shape environments, positive (cons(nil,r),a) and zero (nil,a).
Here r in the positive branch denotes remaining MINUS ONE. All
unary tails stay opaque, and only known outer constructors are
inspected. A successful positive output must have a known
nonzero continuation tag and a pair of recognizable unary
expressions. The zero output must have an explicit nil stop tag
and recognizable unary return. A recognized unary expression is
one of a literal k, r+k, or a+k. unary_sound proves this decoder
does not expand the unknown unary tail.

acquire computes the two symbolic outputs and affine costs from
the native body, classifies the unary expressions, and includes
one unit of actual loop dispatch cost in each branch. The
separate Boolean checkPositive and checkExit compare proposed
reports with symbolic evaluation and unary decoding of the
supplied source. checked_positive and checked_exit prove their
exact native Eval judgments and loop charges. This checker
shares the proved extractor; it is not an independently
implemented symbolic interpreter.

To conclude a complete run, require nextR=remaining(0) in the
report: at remaining R>0, the next remaining is R-1. This proves
termination independently of the accumulator transition. recur
evaluates the report using that decreasing recursion; checked_recur
proves its output and exact charge equal the native loop on every
natural input pair. The proof uses the native Eval.loop_step and
loop_stop rules and charges their units. It is a big-step exact
cost theorem, not a new exact small-step count contract. The
recurrence evaluator itself can take O(R) iterations; it is the
semantic specification, not the accelerated implementation.

## Operator acquisition from reports

The executable Lean controls emit the recognized unary
expression tags and exact affine fee coefficients from actual
source variants. The Python WP62_OPERATOR control consumes
these reports and constructs the positive polynomial update
on (R,a,z), with accumulated native fee z:

    R' = R-1
    a' = expr(R-1,a)
    z' = z + f_r*(R-1) + f_a*a + f_k.

WP61's existing coefficient elimination acquires the observable
space from these polynomial maps, and its separate exact
coefficient checker checks closure and readouts. In this finite
family the maps are affine. Apply the positive operator only for
d<=R, and use the separate zero report at termination. Do not
apply the affine extension past the guard. This is a tested
cross-language bridge; the Python transport, matrix powering
and serialization are not themselves formalized in Lean.
General semiconjugacy and charged closure were proved in WP61.

The controlled source family varies accumulator updates:
a+k, R-1+k, or constant k; k=0..4. Each is also generated
with a let binding that re-reads the whole result, introducing
additional native copying charges. Thus 30 sources with
different transitions or resource laws are submitted as syntax,
and no transition or fee formula is supplied to the Lean
extractor. Native controls compare the acquired recurrence
against the actual small-step evaluator. Huge controls check
the operator against independently calculated sums for these
variants. They do not execute huge native traces.

## Acquisition cost: explicit limitation and next obligation

This construction certifies symbolic extraction, not the
complexity of acquiring arbitrary structure. The source is a
tree, the symbolic evaluator substitutes into tree values, and
size computations use those values. For example start with nil
and iterate the source construction let p (cons (var 0) (var 0)).
The source grows linearly with nesting depth d, whereas the
logical result size obeys s(0)=1, s(d+1)=2*s(d)+1, hence
s(d)=2^(d+1)-1. A tree representation can be exponentially
larger than the source. Sharing the same child in a DAG avoids
that expansion in this example but needs its own encoding,
cost and soundness contract. No assertion about Lean physical
allocations follows merely from the logical tree size.
This is an obstruction to charging acquisition by the final
operator dimension or source length alone; it is not a lower
bound against all symbolic extraction algorithms.

For successful extraction a natural next representation is a
hash-consed expression DAG with memoized affine size/fee forms.
Charge unique records, coefficient bit lengths, normalization
work and guard splitting. Independently justify coverage for
unknown tests and quantify the cost of acquiring a closed
representation. Need not expand symbolic objects or time traces.
No general program-to-polynomial compiler, uniform efficient
acquisition, general loop termination test, cofinal short
universal-exclusion certificate, unrestricted SAT lower bound,
novelty or independent certification is claimed.

## Evidence

Native Lean source uses the actual pinned upstream Eval rules.
The source-locked replay rebuilds nineteen protected predecessor
modules using retained exact upstream compiled dependencies
on managed SSD. Initial local proof failures concerned symbolic
lookup normalization and branch rewrites; these were corrected
before locking the final candidate. No mathematical claim of
external certification.

Exact replay candidate 7bbe694be62d20d77ad667f8f2c0a9bae4a584ef.
All 14 theorem declarations and standard-axiom audit passed. Nineteen
protected predecessor modules freshly rebuilt; 21 stages took 156.337
seconds, 335 major faults and 28536 filesystem input blocks. WP62 and audit
took 12.322 seconds. Harmless simp/sequence linter warnings remain.
Executable controls: 30 native source variants, 1920 exact comparisons
against native small-step execution, 60 altered fee reports rejected,
two unsupported shapes rejected. The extracted reports fed WP61 closure
acquisition: 30 checked operators, 8640 guarded range comparisons and
120 huge-input terminal checks at exponents 128,256,512,1024. Raw logs
and control hashes retained. No huge native traces executed. Protected
admission is a separate gate; no independent certification.
