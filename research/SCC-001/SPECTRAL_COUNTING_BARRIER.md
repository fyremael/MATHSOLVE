# SCC-001: counting-spectrum revelation and an evaluator-capacity barrier

2026-12-06 UTC. Exploratory author-derived reduction and exact finite regression, not independent adjudication, Lean certification or novelty assessment. Protected base 4df44aa0e1d4225eaa90d80b65262126afc7587a. Continues RESIDUE_ACQUISITION_LATTICE.md, COMMON_GAUGE_RESIDUE.md and SELECTOR_ACQUISITION_TRANSPORT.md. Free affine operations, charged ANDs, arbitrary reuse, one Boolean output. Distinguish the cost of producing a symbolic presentation from the cost of evaluating its induced functions.

## 1. A cubic counting-spectrum family

Let R(u,w) be a fixed Boolean verifier circuit, with p instance bits, k witness bits and l gate nodes (binary AND/XOR, unary NOT, or affine copies; use a final node for the acceptance bit). Give each gate node a separate input coordinate r_j. Write y=(u,w,r), d=p+k+l, and H(y)=(u,q_1(y),...,q_l(y),r_l), where q_j=r_j+op_j of the predecessor coordinates is the consistency defect. Every q_j is of degree at most two. For a fixed u,w the equations q_j=0 have exactly one solution r, by forward substitution in the actual DAG. In particular the final node equals R(u,w). Put h=p+l+1 and let x have h multiplier coordinates.

Define F(x,y)=x dot H(y). It has degree at most three and a circuit of at most p+l+1+A ANDs, where A is the number of AND nodes of R: compute each local quadratic term on the input coordinates, then its product with the multiplier and add all results. No verifier search or evaluation of the original DAG on unknown witnesses is performed. If at least one consistency defect contains a genuine quadratic term, F has degree exactly three (its multiplier is distinct).

For normalized Walsh coefficients, summing over the multiplier coordinates first gives

$$
W_F(a,b)=2^{-d}\sum_{y:H(y)=a}(-1)^{b\cdot y}.
$$

Consequently with a(u)=(u,0^l,1) and b=0,

$$
2^d W_F(a(u),0)=N(u)=\#\{w:R(u,w)=1\}.
$$

For an explicit uniform family, take k>=1 witness bits and use as instance u the enable mask for all multisets of three signed literals among the 2k literals. There are p=binom(2k+2,3) clauses, including repeated literals. R tests whether every enabled clause is satisfied. It has O(p+k) bounded-fan-in nodes by computing each clause violation and ANDing with its enable bit, then checking no enabled violation. Every 3-CNF instance on k variables maps to this mask in polynomial time by padding shorter clauses with repeated literals and removing duplicates; these operations preserve every satisfying assignment. Thus the family is polynomial size in k, and counting on the displayed frequency slice is #3SAT, a standard #P-complete function under polynomial-time counting reductions. For background see Valiant's counting complexity and the model-counting survey by Gomes, Sabharwal and Selman, https://www.cs.cornell.edu/gomes/papers/ModelCounting-SAT-Handbook-prelim.pdf. No novelty claim about the elementary character-orthogonality reduction.

All coefficients have denominator dividing 2^d. Enabling exactly the k negative unit clauses gives one witness, the all-zero assignment, so the family has Walsh granularity exactly d. In particular every actual implementation has t>=d by the previous granularity law. The explicit circuit above is already sufficiently large (and may be padded by redundant gates if desired).

## 2. One genuine gate exposes the count; it does not acquire it independently

Keep all terms except the acceptance multiplier. Call this output F_0. Put alpha=x_h and beta=r_l, both raw input coordinates. The circuit acquiring the terms of F_0 ignores alpha except for its free availability. The final AND g=alpha beta is genuinely new modulo the previous affine span: all earlier nonlinear features ignore alpha, so their alpha derivatives are constant zero; free affine features have constant derivative, whereas g has nonconstant alpha derivative beta.

Now F=F_0+g. At frequency (a(u),0), define old spectral values in units 2^(-d), not units 2^(-t). Their exact quartet, in order F_0, F_0+alpha, F_0+beta, F_0+alpha+beta, is

$$
(0,\ 2^k,\ 0,\ 2^k-2N(u)).
$$

The first and third entries vanish because F_0 and F_0+beta ignore alpha but its frequency is one. Adding alpha cancels that frequency, so the sum counts all 2^k valid graph extensions. Adding beta assigns sign +1 to rejecting extensions and -1 to accepting ones. Thus the fourth entry is already the gap count, in an output mask belonging to the previously available affine span. The one-gate law of COMMON_GAUGE_RESIDUE.md yields

$$
2^d W_{F_0+g}(a(u),0)
=\tfrac12(0+2^k+0-(2^k-2N(u)))=N(u).
$$

This is an exact manifestation of the shared signed carry law. At the selected frequencies the old selected output is identically zero, yet the new selected output reveals the entire counting function. The old ALL-mask state was not empty of counting information. Any proposed accounting must retain this distinction. We do not claim that the entire old spectrum or the old state-wide residue bank is easy to evaluate, nor a proven superpolynomial jump for an all-mask minimum.

## 3. Gauge, quotient, and precision do not remove the reduction

For the programmable family, with granularity d and t actual charged gates, write s=t-d>=0. At the indicated frequency the scaled numerator is 2^s N(u). For ANY quadratic gauge Q_0, the gauged numerator is plus or minus that integer. A residue modulo 2^(s+k+2) determines its signed representative uniquely in the centered interval [-2^(s+k+1),2^(s+k+1)); absolute value and division by 2^s recover N(u). This uses only O(s+k) binary operations up to polynomial overhead; in particular the sign choice cannot hide whether N(u) is zero. The bit at position s is exactly N(u) mod 2 for either sign. Thus even normalized parity on this explicit family encodes parity model counting; no unconditional lower bound on that bit is claimed.

For the common-gauge nested quotient representation, the full spectrum is supported in an affine translate of the image of the operand frequency projection. Membership in that affine space and linear coordinates on it are computed by fixed affine/linear maps plus a zero test. Off that affine space the coefficient is zero. Inside it, evaluating a quotient residue requires only applying its quotient map; sign and magnitude recovery above remain valid. For a fixed polynomial-size family the maps and gauges for a selected actual history have polynomial-size descriptions, so they may be supplied as nonuniform advice. No uniform algorithm for finding optimum quotient maps is assumed. In the uniform reduction one can instead use the exact full frequency spectrum, or supply the maps obtained by ordinary linear elimination from the given actual history and a chosen common section.

## 4. Precise computational barrier

Define an unrestricted polynomial evaluator-capacity assertion: every polynomial-size Boolean circuit family has polynomial-size multi-output Boolean circuits evaluating its exact Walsh numerators as functions of frequency, or equivalently all its common-gauge residue bits through polynomial precision sufficient for exact recovery (with polynomial-description affine coordinates/gauge, and known scaling). A common residue evaluator with a uniform polynomial original-gate amortized budget would imply this assertion, provided its initialized cost and final conversion were polynomial and all retained bits were actual available Boolean functions. Polynomially many separate evaluators with polynomial size would also imply the assertion by concatenation.

The assertion implies #P is contained in FP/poly (polynomial-size multi-output Boolean circuits for the binary representations of counting functions): apply the explicit cubic programmable family and recover #3SAT. Standard polynomial-time count-preserving reductions from #P to #SAT or #3SAT can be compiled to circuits. In particular NP is contained in P/poly, by testing whether the count is nonzero. Conversely if #P is contained in FP/poly, the entire integer Walsh coefficient of any fixed polynomial-size Boolean circuit family is computable by polynomial-size circuits. Count the strings x where F(x)+a dot x=1; the unnormalized signed sum is 2^n minus twice that count. Normalization, scaling, fixed affine coordinate maps, gauge and modular truncation are polynomial-size arithmetic. For precision poly(n,t), the same argument supplies a simultaneous residue evaluator. This converse does not establish an incremental or optimal evaluator.

Thus the unrestricted polynomial endpoint evaluator assertion is equivalent to the nonuniform counting-circuit containment. A uniform algorithm for exact spectral evaluation on arbitrary supplied circuits would imply #P is contained in FP; conversely that containment supplies such an algorithm by the same count identity. These are conditional characterizations, not claims that either containment is false, and not an unconditional circuit lower bound. The special small-slack capacity theorems are unaffected. The reduction works even with degree at most three, and with degree exactly three for the explicit programmable family.

The implication is sharper than saying that the current bank construction has an exponential number of terms: polynomially compressing the EVALUATION of every induced function would already solve a major open complexity problem. Therefore an unrestricted polynomial per-gate charge based on the literal Boolean evaluator complexity of all residue planes cannot be justified merely by reusing the previous evaluator or by the four-mask identity. A negative conditional separation of forward circuit cost and evaluator cost, under a counting-circuit hardness assumption, is a barrier to that measure, not a proof of hardness of the forward target (which is explicitly cheap).

## 5. What should be acquired instead?

Distinguish a symbolic graph or factor presentation from its numerical contraction. The complete common Walsh sum has an exact symbolic description using the actual local gate consistency constraints and character factors; it can be formed by attaching one gate equation at a time. Evaluation can encode counting, as proved above. Compactness of presentation alone therefore does not give cheap evaluation, and hardness of evaluation does not imply the presentation required many original gates. The next useful object is a target-conditioned obstruction to compatible symbolic presentations or common continuation contracts, with independent demand and capacity. In particular do not assume that all target residues can be evaluated as free auxiliary outputs, and do not charge for solving a global contraction merely because a local gate changes one factor.

This result addresses the proposed original-gate necessary-acquisition law by ruling out an unqualified polynomial evaluator-capacity route unless the counting-circuit containment holds. It leaves open a law that charges symbolic acquisition without equating it with full numerical evaluation, or a restricted residue class with a proved polynomial evaluation theorem. No superpolynomial SAT lower bound, independent certification, or novelty assessment.

## 6. Exact replay

Run python3 research/SCC-001/spectral_counting_replay.py. Pinned script 2b03e604d7f31862589f01206fbad2fd0c447d82, SHA-256 974f4a3182e047bab1fa50eb8df02b34a321a69b177ef12c1d864ca835c17f56; execution capture b946750be91843c28894491e5da0d87d. PASS: five full Boolean circuit fixtures (six to thirteen input bits), 14,912 complete fibre-character Walsh checks, 14,912 actual four-mask frequency checks, 44 unique valid graph extensions, 14 exact instance counts, 84 signed residue/gauge checks, four singleton-granularity fixtures. Programmable catalog tests for k=1,2,3 use 281 masks and 1,610 witness extensions; these last tests are graph-consistency checks, not complete Walsh transforms of the large catalog circuits. Author-derived finite evidence only; no independent execution attestation.

Boundary: CUBIC_COUNTING_SPECTRUM__EXACT_ONE_GATE_REVELATION__OLD_MASK_COUNT_ALREADY_PRESENT__POLYNOMIAL_RESIDUE_EVALUATOR_EQUIVALENT_TO_COUNTING_CIRCUIT_CONTAINMENT__SYMBOLIC_NECESSARY_ACQUISITION_OPEN.
