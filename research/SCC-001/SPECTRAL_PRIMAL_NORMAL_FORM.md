# SCC-001: a spectral pair loss forces a hereditary primal factorization

Status: author-derived theorem with exact finite regression, not independent mathematical adjudication, Lean certification or novelty assessment. Protected base 2395ebfc0234f412cbddf95a296b04f0d8529118. Direct successor to PRIMAL_HYPERPLANE_FEEDBACK (#1606, protected 30aa2357a9fd9d7a27f4d20522a57adecacface9). Free affine operations, charged binary AND, unrestricted triangular reuse. All products in the normal form below are Boolean products (idempotent), not exterior products until the highest homogeneous symbol is taken.

**Theorem.** Let a Boolean function have degree four and a nonzero quartic exterior symbol which is not a product of two quadratics, both globally and on every affine hyperplane. In a rank-three triangular history computing it, suppose e_j belongs to the common feedback image V and the two columns at pair j span a plane V0. Then deleting these columns cannot lower feedback rank. In particular no ten-gate realization of the sixteen-input switched-bent target with rank three can have both the zero inactive flag and a coordinate unit flag. The remaining rank-three sectors have zero absent, or zero present and no unit flag. Ranks four and five and numerical interval [10,16] remain open.

## 1. Transport the spectral loss into the chronological history

Write g_i for actual gate outputs, D for their feedback mask matrix, V=im D and V_i for the two-column span at pair i. The columns at pair j are supported strictly before j. Since e_j belongs to V and dim V=3, V=V0 direct sum span(e_j), with V0=V_j a plane supported strictly before j. Let W=sum_(i!=j) V_i be the span of all remaining operand feedback masks, and delta_j=3-dim W the pair deletion loss, identical to dim(row(D) intersect W_j) in the spectral stratum formula (W_j denotes the coordinate row space of raw pair j, not W).

If delta_j>0, W has dimension one or two. It cannot have dimension zero, since the pair j alone spans only two directions, and it has a vector with nonzero e_j coordinate, since otherwise the full rank would be two.

First consider delta_j=1. W is a plane, W intersect V0 is a line spanned by a nonzero mask l. Choose hmask in W with e_j coefficient one. Then W=span(l,hmask), hmask=e_j+v with v in V0. Put q=l dot g, h=hmask dot g. All gates before j can depend on q alone, because hmask is not supported before j. In fact q has degree at most two: its last supported gate has index p<j, and no gate through p can use the nonzero mask l, by strict triangularity. All gates before j therefore belong to the class P(x)+A(x)q, P of degree at most two and A affine (reduce q^2=q).

Choose the basis (l,m) of V0 with m independent of l, and write h2=m dot g=r(x)+L(x)q, r quadratic or lower, L affine. The two operands at j have independent masks spanning V0. An invertible binary change of their two-form basis makes their masks l and m. If this requires replacing one operand by their sum, the old product differs from the new product by one operand, because (u+v)v=uv+v. This correction is in the preceding class P+Aq; no change of the history or of its feedback flags is being assumed. Thus there are affine a,b and quadratic or lower R, affine C such that the actual feature h satisfies
    h=(q+a)(r+b+Lq)+R+Cq.
Here R+Cq includes the old-product correction and the earlier gates in v dot g.

For all gates other than j, both operand masks belong to W, so they are affine in the formal independent variables x,q,h. Each such gate is quadratic or lower in those variables. Also g_j=h+v dot g, and v dot g is of the form P+Aq by the pre-j observation. Consequently the actual readout has the exact form
    F=P+Aq+(B+epsilon*q)h,
where P is quadratic or lower, A,B affine, epsilon in F2. No assumption on the number, fan-out, or AND depth of the remaining gates is used. In particular h can be reused in arbitrarily many subsequent gates. These are all shared features of the SAME actual history, not a decomposition chosen independently of the spectral matrix.

## 2. Boolean normal form contradicts hereditary nondivisibility

Substitute the formula for h, using q^2=q. We show either the global quartic symbol is a product of two exterior quadratics (possibly zero), or there is an affine hyperplane on which this holds.

If epsilon=0 and B is nonconstant, restrict to B=0. The result is P+Aq, of degree at most three, contradicting the required nonzero quartic. If B is constant zero the same contradiction is global. If B=1, expand
    F=P+R+a(r+b)+q[A+C+r+b+(1+a)L].
The part not carrying q has degree at most three; the multiplier of q has degree at most two. Thus its quartic symbol is the exterior product of the quadratic symbols of q and that multiplier.

If epsilon=1, put c=B+a. If c is nonconstant, restrict to c=0 (a genuine affine hyperplane). If c is constant, use the whole space. In either case B=a+c with c a bit. Then
    (B+q)(q+a)=(1+c)(q+a)
by Boolean idempotence. The exact restricted expression becomes
    F=P+(1+c)a(r+b)+BR
      +q[A+(1+c)(r+b+(1+a)L)+R+(B+1)C].
Again the first part has degree at most three and the multiplier of q has degree at most two. In particular the degree-four symbol is a product of two exterior quadratics, including zero if either factor vanishes. This conclusion also covers c=1, when the entire distinguished multiplication contribution is annihilated. The restrictions do not depend on the hidden nonlinear feature q: their defining equations are affine in the original inputs.

For delta_j=2, W is a line with a generator hmask=e_j+v, v in V0. Every gate before j is affine-input, so v dot g has degree at most two, as do both earlier features in the two operands at j. Therefore h=hmask dot g is a product of two degree-at-most-two polynomials plus a degree-at-most-two polynomial. All other gates are quadratic in x,h, hence F=P+B h with P quadratic or lower and B affine (including g_j=h+v dot g). A nonconstant B can be set to zero on an affine hyperplane; constant B=0 gives degree at most two globally; constant B=1 gives a quartic symbol equal to a quadratic exterior product globally. This is the same two-loss argument as the predecessor, and is included for completeness.

Thus both positive deletion losses are impossible, proving delta_j=0 under the theorem hypotheses.

## 3. Close the spectral sector, not the entire budget

For the actual switched-bent target the predecessor supplies nonzero quartic nondivisibility on all 65535 nonzero affine slopes, by ten exact symmetry-reduced exterior certificates, and the global nondivisibility theorem. In any minimal ten-gate rank-three realization, the predecessor also shows any unit flag requires a pair of rank two and there is at most one unit flag. If zero is present and a unit e_j occurs, the predecessor's signed common-kernel and mass analysis forces k=1, z_j nonzero, delta_j=1 and pointwise alignment of the all-active and singleton signs. Section 2 contradicts delta_j=1 already; it is unnecessary to use the additional alignment condition. This is strictly stronger than just excluding misaligned phase packets.

Hence at rank three the zero-present one-unit sector is empty. The result holds for arbitrary triangular reuse and is a direct incompatibility between a spectral necessary equation on the common row space and a target-forced primal obstruction. It is not a bound on independent per-packet descriptions. It does not exclude rank-three zero-present no-unit histories, rank-three zero-absent histories, or ranks four and five. The switched-bent gate interval remains [10,16]; no superlinear claim.

## 4. Replay and limits

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/spectral_primal_normal_form_replay.py. The regression generates actual chronological gate masks and affine operands with rank three, exactly one unit flag, pair loss one or two, including all three binary operand-basis possibilities and arbitrary constants. It independently computes literal gate truth tables and Mobius transforms, extracts the common chronological features, checks the exact Boolean normal form and both values of each nonconstant affine control, and compares the restricted quartic to the wedge of the actual quadratic factors. It also replays all ten predecessor exterior certificates. This is finite author-side regression, not the universal proof: sections 1 and 2 are symbolic and do not rely on sampled nonexistence. Initial test harness failure was a mutable-set alias in the operand basis change; replacing in-place XOR with a fresh set restored the independent literal truth-table comparison. Initial corrected PASS capture 784732d7548541dab654fa2a35bff712: 360 histories, 1440 outputs (570 loss-one epsilon-zero, 582 loss-one epsilon-one, 288 loss-two), 2348 restriction/global checks including 1816 proper hyperplanes and 1135 nonzero quartic cases. No independent certification or novelty assessment.

Boundary: RANK_THREE_UNIT_FLAG_REQUIRES_ZERO_PAIR_LOSS__SPECTRAL_POSITIVE_PAIR_LOSS_FORCES_HEREDITARY_QUARTIC_FACTOR__ZERO_PRESENT_UNIT_SECTOR_EXCLUDED__TEN_GATE_FEASIBILITY_OPEN.
