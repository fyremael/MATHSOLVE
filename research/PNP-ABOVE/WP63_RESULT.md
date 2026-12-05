# WP63 — Shared expression acquisition and necessary record demand

## Exact semantics and separate checking

WP62 represents symbolic outputs as trees. WP63 uses a topologically ordered finite graph. A record is nil, an opaque unary tail, or cons of two earlier identities. Each carries a cached affine logical-size form. The local checker verifies backward references and the exact sum of child size forms plus the constructor unit. Atoms use WP62 sizes. Mathematical decoding is defined by well-founded recursion; the checker never evaluates that unfolding.

Lean proves cached_size and exact_logical_size for accepted graphs. replay_extract proves that successful fixed-graph source replay agrees with WP62 on the interpreted symbolic environment, in both result and fee. replay_sound and report_sound transfer this to actual native Eval for every natural parameter pair. Replay checks literals, variable references, let, known elim branches and cons by identities. Unknown tests and loops are rejected. Invalid references have the explicit default nil meaning; the theorem concerns the interpreted environment. The builder rejects unbound variables. No completeness claim for all WP62 inputs.

intern searches the list by exact node identity and either reuses a record or appends one. build walks explicit source and literals, carries references and accumulates native fees from cached forms. checkReport validates the graph and separately replays source on the fixed graph without calling build or intern. This is a separate formally sound checker, not an independently developed implementation. Universal builder semantic correctness without the checker is not claimed.

## Necessary and sufficient record bounds

Let P=sourceUnits(p) count explicit program and literal tree nodes, and G0 be initial graph length. build_growth proves for every successful construction

    length(Gfinal) <= G0 + P.

The induction uses intern_growth (at most one record per request); intern_reuse proves no growth on a hit. P counts both branches even though extraction follows only one known branch. This is a record-count theorem, not a native step or bit-runtime bound.

For every accepted graph and valid root i, every distinct syntactic subtree of meaning(G,i) is represented by an index <= i (subtrees_cover). distinct_subtree_floor proves

    card(distinct subtrees of meaning(G,i)) <= length(G).

The demand is determined by the target expression, not a selected construction history. It holds with duplicate, irrelevant or nonminimum records. In an initially empty arena, exact interning gives one record per distinct encountered shape (by induction on topological order, author-side argument). A noncanonical initial graph can contain redundant records. Output-only demand omits discarded intermediates. With G0 preexisting records and D distinct required output subtrees, at least max(0,D-G0) new records are needed in an append-only construction; the sharper deficit is the number not already represented. This result concerns syntactic nil/r/a/cons DAGs, not all semantic encodings, Boolean circuits, or the cost of finding an unknown target. Different shapes may coincide at particular parameter assignments.

## Resource accounting

Separate record acquisition, identity resolution and coefficient arithmetic. At most P new records and at most P constructor requests follow from explicit source traversal. For N=G0+P, the deterministic list scan uses O(N) candidate indices and indexed list reads cost O(N) links, giving a conservative O(P*N^2) list-operation bound for construction/replay plus O(N^2) graph validation. Environment lookup costs depend on initial environment length plus O(P); the encoded lengths of variable indices and references must also be charged. No hashing assumption or formally verified runtime/physical allocation bound.

With a valid initial graph, a new size coefficient sums at most two earlier coefficients plus at most one. If M>=1 bounds initial coefficients, after t new records the maximum is <=2^t*(M+1)-1. The native fee sums O(P) such terms plus literal and dispatch costs. Coefficient bit lengths are O(log(M+1)+P+log(P+1)). Elementary binary arithmetic therefore has polynomial cost in explicit input size for this known-shape loop-free fragment. This is an analytical bound, not a general bound for guard discovery or algebraic closure. The full logical native copy costs are preserved even when physical acquisition is cheap.

## Tight exponential duplication control

Let p0=nil and p(j+1)=let p(j) (cons (var 0) (var 0)). Explicit source size is 4j+1. Logical output size S0=1, S(j+1)=2*S(j)+1, hence S(j)=2^(j+1)-1. Its complete binary subtrees have distinct heights and are its only distinct subtrees, so D(j)=j+1. The lower theorem forces j+1 records in this graph model. Starting empty, exact interning uses exactly j+1 in the tested family. Native fee C0=1, C(j+1)=C(j)+2*S(j)+4 (two reads, cons, let), hence C(j)=2^(j+2)+2j-3. These closed forms are elementary author-side derivations tested against executable controls, not separately universal Lean theorems for the particular source family.

At j=1024 the graph has 1025 records and source 4097 units; logical size is 2^1025-1 and fee 2^1026+2045. Size and fee have 1025 and 1027 bits respectively. Only graph operations and binary natural arithmetic execute, not the expanded native output or copying process. Record counts are not byte counts or runtime measurements.

Controls compare WP63 with WP62 at small duplication depths and both guard environments of 30 WP62 source variants. They reject altered output references and fees, malformed graphs and unsupported source cases. No giant tree is decoded.

## SCC implications and unresolved boundary

WP63 gives a representation-specific distinction between reuse and independent construction. SCC's separate joint-support result (JOINT_SUPPORT_CAPACITY.md at cef86283b2fee66f22c9acf603f35789a51f5e44) concerns independent feedback directions in a charged AND circuit, not tree records. WP63 does not import that bound or infer a general acquisition lower bound from syntactic demand.

Next: a necessary acquisition measure for semantic relations invariant under changes of representation. Distinguish representation minimization from discovering equivalences, especially branch/guard refinement and shared algebraic closure. Charge the acquisition of relations, not only the surviving graph or its consequences. A complete DAG-to-WP62 recurrence/readout decoder without arbitrary unfolding, unknown-guard solver, formal bit-runtime bound, universal exclusion certificates and unrestricted lower bound are open. No novelty or independent certification claim.

## Verification

Twenty WP63 declarations passed development compilation after local Lean lookup/branch normalization and monadic induction corrections. Exact source locked for fresh replay. Executable controls ran on the byte-identical development source; these are separate from fresh proof replay.

Exact replay candidate 32d838a27fa35c9b4aeba7794d72468c7e414232.
All 20 theorem declarations and standard-axiom audit passed; twenty
protected predecessor modules freshly rebuilt. 22 stages took 143.124
seconds, 262 major faults and 14952 filesystem input blocks. WP63 and audit
took 13.285 seconds. A harmless unused binder warning remains. Controls
rerun against the exact replayed module: 12 duplication depths, 5
expanded comparisons, 60 source/guard comparisons, 120 altered reports
rejected, 4 invalid graphs and 3 unsupported sources rejected.
At depth 1024: 4097 source units, 1025 graph records, 1025-bit logical
size and 1027-bit exact fee. No giant native output expanded. Raw logs
and control hash retained. Protected admission separate; no independent
certification.
