# WP51 — Sparse observation demand and the access-model boundary

## A positive conservation inequality

Fix a finite set E of possible hidden realizations, with precisely one
unknown point x. A probe Q asks whether x belongs to Q; no other access
to x is available. A deterministic adaptive observation tree chooses Q
at each internal node, branches on membership, and guesses at a leaf.
The queries and guesses can depend on the transcript, not on x directly.
There is no claim that a query with a large support has a large native
description or execution cost.

Let R_j be the residual candidate set after j negative replies, and
Phi(R)=max(card(R)-1,0). For a negative reply, R'=R minus Q, so

    card(R) <= card(R') + card(Q).

Consequently any all-negative history ending with at most one possible
point must incur total queried support mass at least card(E)-1. This is
an independent structural demand and a rigorous observation-local
capacity ceiling. It does not define demand using minimum search cost.

A stronger adaptive bound uses only the negative spine of the whole
tree. Every successfully recovered hidden point either belongs to one
of the queried sets on that spine (its first positive reply), or is
the final guess. Therefore the number of successes is at most

    1 + sum_(Q on negative spine) card(Q).

The proof does not constrain the amount of computation or information
acquired after a positive reply. In particular a depth-d adaptive tree
whose probes each have support size <=k can recover at most kd+1
distinct hidden points. Correctness on all E entails card(E)<=kd+1.
For k=1 the bound is attained: choose a default point g in E, probe
each other point exactly once and return g after all negative replies.
For finite uniform random coins, the average success fraction is at
most min(1,(kd+1)/card(E)), for nonempty E and coin set. This follows by
summing the deterministic bound, no independence of adaptive probes
required. Randomness is a finite mixture, not an arbitrary native
randomized-machine simulation.

## Concrete exponential demand and the shortcut control

For E the n-bit strings, card(E)=2^n. The equality-probe access model
has exact deterministic worst-case depth 2^n-1, even though every
acceptance relation has a singleton solution and Boolean coordinate
ring F2. This gives an exponential lower bound in the restricted
query model, without a cryptographic hardness assumption.

The contrast is exact. The native verifier exposedVerifier(x,w)
checks w=x, with x encoded as the ordinary input. It has the same
pointwise acceptance fibres as the hidden-point relation, but the
fixed native identity program outputs an accepted witness at a
polynomial weighted budget. The proof uses WP49's native equality
verifier and actual successful-run bound. It does not claim that the
hidden-point model supplies x to the algorithm.

Equivalently, permitting arbitrary subset probes breaks the sparse
ceiling: asking the value of one coordinate cuts the initial
candidate set in half and n such queries determine the point.
A succinct coordinate predicate need not have an exponentially large
description or time cost. Thus charging the cardinality of the
observation support as if it were native execution cost is not valid.
The exponential demand measures lack of access, not intrinsic
difficulty of the supplied verifier code. No computational equivalence
between these access models is asserted.

## Adjudication boundary

The candidate is a deliberately restricted positive demand theorem
and an explicit failure of its transfer to unrestricted computation.
It is standard unstructured-search reasoning, not a novelty claim.
It neither establishes an SAT lower bound nor implies that every
possible residual-set or transcript potential fails. The tested
cardinality potential cannot retain its exponential demand and a
polynomial per-operation ceiling across the exposed-input shortcut.
This complements the SCC fixed-dual-rank terminal-collapse result:
a valid ceiling on a restricted operation class is not sufficient
unless it covers the native computational primitives and input access.

A successor must bind the observation to actual executable access
to the marked presentation: e.g. prove a resource-sensitive ceiling
on how many *computationally independent* obstructions a native
operation can remove, allowing succinct simultaneous elimination.
Merely counting candidate assignments, relations, or oracle calls
does not meet that requirement. No unrestricted structural-demand
theorem has been established.

## Verification

Source-locked Lean candidate, managed SSD replay of eight protected
WP45-50 modules, standard-axiom audit. The upstream compiled cache
is reused. Internal verification, not independent public certification.

Exact candidate 86837d100214ad4659b69d99d0f47bb4fcbb9f0c.
All fifteen theorem declarations and standard-axiom audit passed on
the first Lean replay. Eight protected predecessor modules freshly
rebuilt. Ten stages took 182.889 seconds, with 14725 major page faults and
1558960 filesystem input blocks. WP51 and audit took 29.385 seconds.
Separate finite regression passed 2240 adaptive trees, seven tight
scans and seven dense-coordinate controls. These are author-side
checks, not independent attestation. Raw receipts retained.
No HDD compilation. Protected admission remains a separate gate.
