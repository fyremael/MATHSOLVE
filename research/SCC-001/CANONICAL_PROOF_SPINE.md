# SCC-001 / PNP-ABOVE: canonical proof spine and fixed determinant benchmark

Status: Steward-directed research allocation, exploratory author mathematics. Not theorem promotion, certification, or constitutional change. Supersedes open-ended SCC exploratory continuation as the active research direction. Source base MATHSOLVE 2852bdff244468c00fd5dc29dee9e4c0780d2b78; methodology MATH-PROGRAMME 43c6adff5ce4d72550c312223b04de3128d8df27, docs/research/architecture_of_impossibility.md, especially II and VII. Trackers #1309 and #1136, parent MATH-PROGRAMME #162.

## 1. Backward proof obligations

| Node | Statement / dependency | Disposition |
|---|---|---|
| P0 | P != NP | Open; follows from P1 |
| P1 | SAT has no polynomial-size unrestricted Boolean circuit family under locked encoding | Open; sufficient, stronger than P0; needs P2 and P3 |
| P2 | For each fixed k, independently derived necessary demand exceeds admissible capacity at budget n^k infinitely often | Open; needs R,N,C,J |
| P3 | Apply SAME demand/capacity to total encoded SAT including malformed inputs, or transfer from a proved NP family with polynomial reduction size | Open |
| R | Boolean algebra B_n, V0=span(1,x_i), legal V'=V+span(uv) for u,v in V; target f in V_t | Established exploratory interface, RESULT.md; arbitrary affine reuse, one charged AND |
| N | Explicit target forces a common mathematical obstruction in every successful history, not auxiliary materialization or separately fitted outputs | First indispensable open bridge |
| C | Independent quantitative upper bound in same representation for ALL t-gate histories including arbitrary nonlinear feedback | Open at required scale |
| J | Composition controls common gate dependence, cancellation, reuse and errors; combine N,C without circularity | Open at required scale |
| M | First milestone: explicit polynomial-time family with unrestricted C_times(f_n)/n -> infinity, via SCC | Open; tests N,C,J |
| M0 | Frozen benchmark f_m(A)=det over F2, m-by-m matrix, N=m^2, m>=2 | Working target, not claimed hard |
| M1 | C_times(f_m)>=ceil(m^2/2) | Proved below; linear only |
| M2 | Rule out projected coefficient demand as standalone universal capacity route | Proved below; cheap simultaneous surrogate |
| M3 | Target-conditioned cost of eliminating incompatible collision terms while maintaining exact determinant on ALL matrices, unrestricted actual histories | Active next lemma N_det, not proved |

No implication from M to P != NP; M tests the method. A superlinear AND lower bound implies a superlinear ordinary binary gate lower bound since every binary Boolean gate uses at most one AND plus affine operations. Polynomial multiplicative and ordinary circuit size are equivalent up to polynomial overhead, not constant factors. Do not represent M as routine. Literature context: https://arxiv.org/abs/2604.23958 (general circuit lower bounds); https://arxiv.org/abs/1102.0072 and https://arxiv.org/abs/1710.09502 (tensor rank and rank-method barriers); contextual references, not proof hypotheses or novelty adjudication.

## 2. Existing SCC evidence allocation

Load-bearing representation and falsifier sources at the pinned base:

* RESULT.md: exact one-gate graded transport; exponentially many consequences of one gate.
* GATE_LABELLED_AFFINE_FRONTIER.md, AFFINE_REFINEMENT_COMPATIBILITY.md, CUBIC_EXTENSION_OBSTRUCTION.md: common history necessary, but affine-query dimension ceiling.
* SELECTOR_ACQUISITION_TRANSPORT.md: equality wrapper reveals enormous banks without acquiring them; no auxiliary materialization.
* COLLECTIVE_OBSTRUCTION_CEILING.md: universal low-degree prelude discharges bounded-codimension marginal constraints.
* COMPOSITIONAL_CERTIFICATES.md: distinguish resource contracts from hidden internal acquisition.
* SPECTRAL_COUNTING_BARRIER.md: efficient spectral evaluators can conceal counting-circuit containment assumptions.
* CONTEXTUAL_ACQUISITION_TRADEOFF.md, CROSS_FIELD_FACTORIZATION_CAPACITY.md: restricted existential demand and explicit linear bounds; no general superlinear bridge.
* DIRECT_SUM_ACQUISITION.md: unrestricted additive cost false.
* NECESSARY_CONTINUATION_COSETS.md, TRANSLATION_BANK_TRANSPORT.md, HIDDEN_SELECTOR_ACQUISITION.md: shared quotient and rank-loss controls, arbitrary interacting feedback unresolved.

All other SCC mathematical files are retained as supporting research, not presumed wrong or independently reaudited. No supporting result becomes a proof-spine dependency until its exact implication is demonstrated against N_det or another approved target. This is a scoped classification, not a certification audit. Separate native PNP-ABOVE WP00-WP63 source-lock/replay obligations retain their own authority and claim boundaries; this reframing does not close or mutate them.

## 3. Fixed benchmark and linear baseline

Determinant over F2 is polynomial-time computable by Gaussian elimination. Boolean conditional row swaps, pivot flags and elimination give O(m^3) ANDs: use bounded pivot search, conditional swaps and row additions, recording failure. No lower bound follows.

Lemma: for m>=2, no nonzero matrix H has constant derivative D_H det(A)=det(A+H)+det(A). Invertible matrices over F2 have determinant 1, so invertible left/right changes preserve det and transform H to diag(I_r,0) for rank r>0. If r<m the derivative at 0 is 0, at I is 1. If r=m the derivative at 0 is 1, and at diag(1,0,...,0) is 0 (both matrices singular). Hence every nonzero direction has nonconstant derivative.

Any t-AND circuit has each gate operand expressible as an affine combination of inputs and earlier AND outputs. Collect at most 2t input linear forms of these operands in a common map L. For H in ker L all gate outputs are unchanged under x->x+H by induction. The final output is affine in inputs and gate outputs, so its derivative in H is constant. Thus ker L=0 for determinant and 2t>=m^2. Exact unrestricted linear baseline; no novelty claim for the general linearity-dimension method.

## 4. Necessity test: determinant permutation coefficients cheaply reproduced

Let U_r be matrices with at most one 1 per row; U_c the analogous column domain. Define the cheap total Boolean function

$$
Q_m(A)=\left(\prod_{i=1}^m\sum_{j=1}^m a_{ij}\right)
        \left(\prod_{j=1}^m\sum_{i=1}^m a_{ij}\right).
$$

Each sum is affine, so Q uses 2m-1 ANDs. On U_r, Q=1 iff every row and column has odd weight. Every row then has exactly one 1; total weight m forces every column to have exactly one 1. This is exactly the permutation-matrix case, precisely when det=1 on U_r. Transpose proves equality on U_c. This is one common circuit, not separate fits.

In the Boolean ring with unique square-free ANF, let pi_r delete monomials containing two or more variables from any row, and pi_c analogously. These projections are determined by values on U_r and U_c: the coefficient on allowed support S is the XOR of values on all subsets of S. Hence pi_r Q=pi_c Q=det (det is in both retained spaces). Even the entire pair of projections agrees simultaneously.

The determinant row-mode coefficient tensor has one coordinate per column choice for each row, equal to 1 precisely for permutations. Flattening across k rows versus m-k rows has exact F2 rank binom(m,k): repeated-column assignments give zero rows/columns; distinct assignments have row vector determined by their selected k-subset, supported on permutations of its complement. These nonempty support sets are disjoint for different k-subsets. Balanced rank is binom(m,floor(m/2)), exponential in m. ALL these ranks are reproduced by Q's projected coefficients; likewise column partitions.

Despite this, Q differs from det. For m>=3 use block diag(J_3,I_(m-3)): all row and column weights odd but rank m-2, so Q=1 and det=0. At m=2 there are also disagreements (e.g. invertible rows 11,10). Thus a universal output statistic depending only on (pi_r,pi_c), even the complete pair, cannot exclude all t-AND outputs for t>=2m-1 by comparison with determinant. This does NOT rule out capacity conditional on exact full row multilinearity, or tracking discarded information along actual histories. It locates what the extra condition must accomplish.

Let I_r be the ideal of Boolean functions vanishing on U_r, generated by products of distinct entries in the same row: vanishing means all retained ANF coefficients vanish; each discarded monomial contains such a pair. Likewise I_c. Both projections jointly specify the coset Q+(I_r intersect I_c). In a Boolean ring intersection equals ideal product: h in both implies h=h^2 in their product. A row-multilinear function in this coset is uniquely det, because restriction on U_r determines all its coefficients. This is a target constraint, not its computational cost. Requiring intermediates to be multilinear would improperly restrict the witness class.

## 5. First open lemma and execution rule

N_det: derive a target-forced joint obstruction using exact cancellation of row/column collision terms in a successful single-output determinant history. It must distinguish det from cheap Q EVEN THOUGH both full retained projections coincide. Specify the obstruction from determinant or its exact algebraic identities independently of shortest-circuit search; do not impose multilinearity on intermediates. An acceptable terminal form is a budget-indexed necessary condition on actual shared operand pairs and a separate capacity law whose violation at t=c*m^2 holds for every fixed c>0 eventually. First supply a nonvacuous necessary constraint; full comparison is open. The collision-coset characterization alone is insufficient.

Candidate attack: use all row-additivity identities simultaneously. For fixed row i take the difference between evaluation at r+s and XOR of evaluations at r and s, other rows fixed. These identities plus correctness on U_r uniquely determine det by expanding each row in the standard basis (additivity implies value zero at zero). For actual g=uv this difference involves cross terms and old nonadditivities; preserve common operands and require cancellation in FINAL output only. Next tranche must prove a target-forced quantitative condition for these coupled residuals or give a legal short-history counterexample defeating a specified condition. Do not merely derive another generic transport identity, count separately revealed coefficients, or enumerate small cubic fixtures.

Acceptance: prove the precise N_det implication, or falsify a specified candidate mechanism with an asymptotic family and show why it fails. Then prove independent C,J in same carrier and test M. Retain fixed benchmark until a mathematical reason to reject it is recorded. A negative result eliminating an actual route counts; another description of the same ceiling without eliminating a candidate does not. No new exploratory side branches, standalone public expositions, bulk compute, or promotion until the proof spine identifies a load-bearing obligation. No novelty, Lean or independent certification claim here.

## 6. Replay and disposition

Run python3 research/SCC-001/determinant_necessity_replay.py. Exact regression exhausts 66,066 matrices at orders 1..4, both sparse domains and ANF projections, all nonzero directions at orders 2 and 3, flattening ranks for every cut size, permutation formula against Gaussian elimination through order 3, and explicit singular countermodels. Replay capture bdda4a5cdfdb4b6882742d9fa3d20044; script SHA256 09a0683bee33f0c5225089c71949cbaa4ae34215f1a0d7b9d5915af461530b54. Author-side regression, not independent verification.

Boundary: CANONICAL_PROOF_SPINE_FROZEN__DETERMINANT_BENCHMARK__UNRESTRICTED_LINEAR_BASELINE__SIMULTANEOUS_PROJECTED_DEMAND_FALSIFIED__TARGET_FORCED_COLLISION_CANCELLATION_OPEN.
