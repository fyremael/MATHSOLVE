# WP60 — Acquisition of composable native execution laws

## Typed execution-law algebra

A Law from a configuration family s:A->Cfg to t:B->Cfg has a
parameter map F:A->B, native step function N:A->Nat, exact charge
function C:A->Nat, and a universally quantified native Steps proof.
Composition transports parameters and adds resources evaluated at the
appropriate intermediate parameters. Identity has zero steps and
zero charge. Lean proves associativity and both identities as equality
of Law objects (including their proof-irrelevant soundness fields).
This is a category-style calculus on indexed state families, not a
claim of general categorical semantics of all computation.

The affine_repeat theorem integrates a checked one-block law
with q steps and fee m*n+b over d decreasing counter stages,
beginning at a+d and ending at a. It proves an exact charge c with
2*c=d*(2*m*a+m*(d-1)+2*b). The local law is a premise, not an
inference from finite samples. Binary arithmetic evaluates the
closed-form charge without materializing the counter or the trace.

## Native law family and exact syntax acquisition

Generalize WP59 to native programs with arbitrary literal trees
x,y,r, in the shape

  loop (elim 0 (const (cons nil r))
       (cons (const (cons x y)) (var 1))).

The tag cons x y is nonnil and continues the loop; r is the
returned data at zero. The seven-step local block has exact fee
2*n+offset, offset=size(cons x y)+5. Three-step exit costs
size(r)+4. Entry, sweep and exit are typed laws joined by the
general composition operator. Exact range and full-run theorems
hold for all unary n and all x,y,r. The syntax recognizer discover
extracts this template from a native Prog, with soundness and
completeness proved for this grammar.

## Discovery across heterogeneous intermediate data

For arbitrary explicit Data v, define spine(v) as right-spine
length and tailSum(v) as the sum of logical sizes of its successive
proper right tails. In the recognized loop family the exact Eval
cost on v (with any additional environment) is

  tailSum(v) + slope*spine(v) + fixed,

where slope=size(cons x y)+4, fixed=size(r)+4.
The result is r. The proof works for arbitrary, non-unary v.
For unary v=ofNat n, tailSum(v)=n^2 and spine(v)=n. The acquired
report therefore evaluates the charge by the binary formula
n*n+slope*n+fixed. No unary input expansion is needed.

For a sequential let composition of two such reports R,S, the
returned constant is S.result; the first slope remains unchanged;
the new fixed term is R.fixed + S.cost(R.result)+1. The extra unit
is the actual native let charge. Thus the report on the second
program's input is not guessed from the first program's input.
Arbitrary finite binary trees of sequential compositions are
represented by Plan, whose code reconstructs native Prog syntax.
The recursive acquire function analyzes actual syntax, and the
separate checkPlan condition requires exact code reconstruction.
Lean proves every checked plan's Eval result and exact charge on
every v and environment, and acquisition completeness for every
program in the Plan grammar. The composed reports do not separately
report the exact number of small machine steps for arbitrary v.
That more specific step contract is proved for the unary single
template in the first layer. No conflation of step count and fee.

The checked_unary_execution and checked_clock theorems establish
native Runs and exact success/timeout outputs for any checked
plan on arbitrary unary n and numerical budget k. The native
clock is not executed by the report checker. WP58's Related
simulation transfers this semantic outcome to its compressed
clock, with the same logical charges. No new compressed native
bit-runtime theorem is claimed.

## Resource accounting and acquisition boundary

For literal source syntax with size P, the parser matches a
fixed grammar, visits sequential syntax nodes, and reconstructs
the candidate program. The report traverses literal intermediate
data, not the unary input n. Literal tree size and right-spine
tail sums have polynomial bounds in their explicit size. Even
a straightforward implementation with repeated traversal has
polynomial overhead in P, and the arithmetic cost for the
initial unary n is polynomial in its binary length. This is an
analytical estimate under explicit tree input and binary arithmetic,
not a separately formalized native resource bound or a claim
that all compact program representations can be traversed cheaply.
The checker builds the Plan code from the proposed plan and compares
it with the supplied source, so a different source cannot borrow
the verified certificate. A report computation is checked by
recomputation from Plan, not trusting arbitrary supplied formulas.

The acquired law here is a template instance, not automatic
invention of a new law. The covered family is infinite but narrow:
constant-result right-spine consumers and their finite sequential
compositions. All loops are total on the represented environment
family. There is no claim of completeness for general native
programs, unknown loop invariants or universal interpreter attempts.
A nonmatching source is rejected, not silently classified as
impossible or expensive. To extend the approach, add checked
parametric schemas for state-changing bodies, with independently
justified coverage and resource algebra, and test whether they
can certify whole classes of raw attempts. No compact universal
exclusion checker, cofinal short certificate existence, unrestricted
SAT lower bound, novelty or independent certification.

## Verification

Fresh replay rebuilds seventeen source-locked protected predecessors
using pinned upstream compiled dependencies on managed SSD.
Executable controls compare acquisition and reporting against the
actual small-step machine on small native inputs. Large cases
evaluate only the acquired binary formulas and reject wrong-source
plans. Initial worktree creation timed out after branch creation;
the existing branch was verified against the fetched head and
checkout recovered. Development arithmetic normalization errors
were corrected before the locked replay.

Exact replay candidate d98791b1daf49b7499c06cfb72d45f925efa95db.
All 24 theorem declarations and standard-axiom audit passed. Seventeen
protected predecessor modules freshly rebuilt; 19 stages took 107.659
seconds, 226 major faults and 15072 filesystem input blocks. WP60 and audit
took 11.815 seconds. Four harmless unnecessary-sequencing linter warnings
remain. Executable controls: 625 single-loop, 2880 two-loop, and 1024
three-loop comparisons to the native small-step machine (4529 total);
four binary-count checks at exponents 128,256,512,1024; six unsupported
source shapes and one altered-return plan rejected. Raw log retained.
No independent certification. Protected admission is a separate gate.
