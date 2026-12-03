# WP57 — Exact raw native clock transition and algebraic control

## 1. Local clock: actual interpreter, not an abstract surrogate

The upstream machine has Cfg, step, stepCost, costSum, and clockRun.
The new State is active(c,rem,fuel,theta) or done(result). The tick
of a done state is itself. An active tick checks, in order:

1. IsFinal(c): return the exact success-tagged configuration value.
2. fuel=0: return nil.
3. stepCost(c)<=rem and size(step(c).toData)<=theta:
   advance to step(c), subtract the charged cost, decrement fuel.
4. Otherwise return nil.

Free machine steps consume fuel, even when cost is zero. Finality
precedes the fuel check, so final states at the budget boundary
are not rejected. For a cumulative-clock state at machine step n,
with costSum(c0,n)<=k, Lean proves

 tick^(b+1)(active(step^n(c0), k-costSum(c0,n), b, theta))
       = done(clockRun(c0,k,theta,b,n)).

For initial program p and data v use k, fuel=3k+1 and the actual
upstream guard thetaFun(k+esize(p)+v.size). The upstream bound
on successful configurations discharges the guard premise.
After 3k+2 local ticks the result is exactly clockedResult(p,v,k).
This is a semantic transition equivalence, not an alternative
unverified interpretation of native programs.

## 2. Coverage of every raw attempt

WP45 safeClock invokes the fixed typed universal interpreter on
arbitrary raw input d, with outer budget K(d)=U.bound.eval(d.size).
Use that outer clock, not an assumed successful parse of the inner
description. Lean proves its local terminal result equals safeClock
for ALL d. Decode with exactly the two tree-tail operations and
readBits used by WP45 rawAttempt. The result therefore includes
malformed descriptions, timeouts, and all default outputs.
The input state set for compact budget B is the raw initialization
over codeListP(unary B); the compact input being interpreted remains
the binary natural B, not unary B as the inner program input.

The initial description family has an exact indexed presentation:

 d in codeListP(unary B) iff
 exists j, 0<j<=2B and d=Data.parse(j.bits).

This avoids constructing the 2B-element list when specifying
initial states. It follows that d.size<=max(1,Nat.size(2B)).
However the inner interpreter input has EXACT tree size
2B+d.size+esize(B)+3. The numerical clock is already unary inside
that tree. The outer budget and guard are polynomial in this
numerical input size, not in log B.

## 3. Exact certificate criterion

The forbidden observable is zero on active states; on a completed
state it is one iff the decoded raw result equals the target w.
WP56's ideal-preservation and membership theorem now transfers
directly to the actual raw attempt relation: every certificate
satisfying initialization, preservation and detection proves
Escape(B,w). Conversely, Escape is equivalent to vanishing of
the forbidden observable along all ticks from all initial states.
Absorbing terminal states are essential to the converse.
Applying semantic_algebraic_complete proves an exact equivalence
between Escape and existence of a single function-ring generator g:

 g(s)=0 on the initial set,
 g(tick(s))=g(tick(s))*g(s),
 forbidden(s)=forbidden(s)*g(s).

No short or efficiently checkable representation of this generator
is supplied. This closes the native semantic coverage gap left
by WP56, not the compact verification gap.

## 4. Resource-aware algebraic clock control

An active state's configuration remains inside the actual size
guard; remaining cost and fuel are nonincreasing. The native
stepProg and stepCostProg have upstream verified time bounds
stepBound(theta), stepCostBound(theta) for a guarded configuration.
The proof reuses those programs rather than pricing them as
constant-time operations. It gives no bound on their gate
representation in the binary budget length.

Over F2 let l=live, a=final, f=(fuel>0), c=(cost<=rem),
s=(next-size<=theta). The four exclusive branch selectors are

 H=1-l, F=l*a, A=l*(1-a)*f*c*s,
 R=l*(1-a)*(1-f*c*s).

For any encoded output bit whose candidate values are h,y,v,z,
the next bit is H*h+F*y+A*v+R*z. Lean verifies this formula for
all Boolean flags and F2 payload values and proves it for an
arbitrary Boolean projection of the exact active tick.
Hold applies to done states. The formula is local, not an
unrolling of all computations.

WP57_CONTROL.py constructs an explicit AND/XOR/NOT gate DAG
for the clock-control layer: binary subtraction with borrow,
comparison, nonzero fuel, one-hot guards, gated counter updates
and branch payload muxes. Each gate is a degree-at-most-two
polynomial equation over F2. Input payloads and machine-derived
cost/size/finality flags are ports, NOT computed by this circuit.
All values must fit their chosen width; choose sufficient width
for machine-derived quantities, or provide a correctly computed
overflow flag. No silent modular comparison of overflowed inputs.
Counters of width k and payloads of width 2k yield exactly 61k+16
nodes (including inputs and constants), from the construction.
The tested widths 8,16,32,64,128 give 504,992,1968,3920,7824 nodes.
4096 exhaustive two-bit clock cases and 2560 seeded wide-word
cases agree with numerical reference semantics; all four branches
covered. These are gate-control regressions, not interpreter
execution tests or an independent correctness certificate.
The Lean branch identity is formal; the Python subtractor/gate
generator is not itself separately formally verified.

## 5. Remaining substantive boundary

The actual transition semantics, all raw-attempt coverage,
indexed initialization, guarded active-state size bounds,
and algebraic certificate soundness/completeness are now proved.
The gate-control portion is explicitly generated. A full
finite-width bit-level compiler for Cfg.toData, tree operations,
stepProg, stepCostProg, and the outer initialization and decoder
is NOT supplied. Standard bounded polynomial-time simulation
can give circuits polynomial in the numerical resource bound;
that would still not be polynomial in the binary budget length.
The exact unary clock expansion above makes this distinction
unavoidable for the existing literal representation.

Next target: a compressed clock/representation simulation, or a
proof-carrying abstraction that never expands the unary clock
or full configuration yet preserves all attempted outputs. Its
coverage, cost and verification must be independently established.
An algebraic invariant of the clock wrapper alone cannot exclude
arbitrary universal-machine outputs. No compact exclusion checker,
polynomial proof-existence theorem, superpolynomial SAT lower
bound, novelty or independent certification is claimed.

## 6. Verification boundary

The exact replay rebuilds fourteen protected predecessors with
the pinned upstream compiled libraries retained on managed SSD.
Development corrected local clock unfolding, namespace and
size-bound proof steps before the final locked candidate.

Exact replay candidate 66a9f3daa7a6e9c6930afea9d0240dd4318545e8.
All 26 theorem declarations and standard-axiom audit passed. Fourteen
protected predecessor modules freshly rebuilt; 16 stages took 109.318
seconds, 278 major faults and 20720 filesystem input blocks. WP57 plus
audit took 13.631 seconds. Raw control log retained. No HDD compilation
or independent attestation. Protected admission is a separate gate.
