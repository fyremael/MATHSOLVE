# SCC-001: orbit-corrected interaction capacity and the cancellation barrier

Status: author-derived proof and bounded exact regression; not independent adjudication, Lean certification or novelty assessment. Base 864d976257ddbcf87b86bbee3aa72329d2ec2f36. Continues MULTISHIFT_INTERACTION_DEMAND.md. One Boolean output, t>=1 charged ANDs, free affine operations, arbitrary reuse. The new capacity is sensitive to the entire shift orbit, not just a chosen basepoint. It strengthens the switched-bent structural demand but does not improve its unrestricted gate-only lower bound. An explicit family of optimal circuits disproves an additional universal charge for cancellation alone.

## 1. The actual translation action

Fix a b-dimensional input subspace L. Include ALL shifts h in L in the joint gate-difference transcript D(x)=(g_j(x+h)+g_j(x))_(j,h). For s in L define
    (T_s D)_j(h)=D_j(s+h)+D_j(s).
Then D(x+s)=T_s D(x), T_0=Id and T_s T_u=T_(s+u). The T_s are invertible linear maps on profiles vanishing at zero. The complete actual nonempty transcript fibres partition the original input cube; translation by s bijects the fibre of D with that of T_s D. No assumption of independent raw operand coordinates is needed.

Write K(D)={s in L:T_s D=D}, k(D)=b-dim K(D). This is a subspace, and the orbit contains exactly 2^k distinct labels. Equivalently K(D) is the common space of linear structures on the L-coset of x: every gate profile has a constant difference under s over the entire coset. A profile is affine on L iff all shifts are linear structures. Each operand is affine in input and earlier gates, so all operand profiles also have constant differences along the corresponding prefix's common linear structures.

The two operand-difference vectors A_j,B_j transform by the SAME invertible T_s under a change of basepoint (raw affine differences are unchanged by T_s). Thus each local rank r_j=dim span(A_j,B_j) and the rank-two count r2 are constant on the orbit. The use of every shift is essential to this invariance; a list containing only a basis is not necessarily closed under rebasing.

## 2. Exact transport of the common linear structures

Let K_j be the common linear-structure subspace of all gate profiles through gate j on this coset, with K_0=L. For s in K_(j-1), the operand differences alpha(s),beta(s) are constant on the coset and linear in s. If r_j<=1, at least one operand is constant on the coset or the two differ by a constant. Their product is then a constant or affine function of one operand. Hence K_j=K_(j-1).

If r_j=2, the two operand functions modulo constants are independent. The gate difference along s is
    Delta_s(pq)=alpha(s) q+beta(s) p+alpha(s) beta(s).
It is constant on the entire coset iff alpha(s)=beta(s)=0, by the same independence. Thus
    K_j=K_(j-1) intersect ker(alpha) intersect ker(beta).
Let e_j=dim K_(j-1)-dim K_j. It is zero at ranks zero and one, and lies in {0,1,2} at rank two. The sum of e_j equals k(D). Among rank-two gates let N_i count those with e_j=i. Then the exact identity
    r2(D)-k(D)=N_0-N_2
holds. In particular at the FIRST rank-two gate, all earlier gate profiles are affine, so its two independent operand slopes on L imply e_j=2. If any rank-two gate occurs, k>=2 and N_2>=1. This is an exact accounting of new constraints on linear structures versus reuse of previously constrained directions. A rank-two event with e_j=0 need not have redundant output globally or even on the coset. Nothing here identifies a gate index charged on one coset with a distinct index on another.

## 3. The orbit-corrected Fourier law

By the preceding multishift theorem, the real normalized Fourier coefficients of a single nonempty transcript fibre indicator I_D belong to 2^(-(t+r2(D))) Z, even for arbitrary affine input projections. For the union J_O of all fibres in one orbit O, the translates of I_D by representatives of L/K(D) have disjoint supports and sum exactly to J_O. At frequency omega annihilating L, each translate has the same coefficient, and therefore
    Fourier(J_O)(omega)=2^k Fourier(I_D)(omega).
At other frequencies J_O has zero coefficient by L-invariance. Consequently
    Fourier(J_O) in 2^(-(t+r2-k)) Z.
Integer negative exponents denote ordinary integer divisibility; the displayed lattice may be coarser than Z. Nonempty orbit indicators have positive mean, so their denominator exponent t+r2-k cannot be negative.

Let Phi be any L-invariant Boolean test of the complete transcript, i.e. select entire actual orbits. The empty selection is constant zero and trivial. Summing their indicators gives
    gamma(Phi) <= max(0,t+max_selected(r2-k)-1).
For a nonconstant test selecting at least one orbit the same bound holds without the outer maximum: a nonconstant Boolean indicator cannot have all Fourier coefficients integral, as its mean is strictly between zero and one. Here gamma is sign Walsh granularity. The constant-one test always has gamma zero. Equivalently for every selected orbit the available indicator denominator is at most t+N_0-N_2. The extra orbit factor cannot be obtained by adding scalar bounds for separately chosen directions. The result is an actual-history cancellation-sensitive conservation law: each two-direction shrink subtracts a unit from the rank-two allowance, and each zero-shrink event adds one. It is not a gate-count lower bound unless a target forces a large corrected allowance and independently limits those zero-shrink events.

Sharpness check for an affine-profile history: take independent products of external bits and distinct shift coordinates, so only rank-one events occur and k=0. The joint slope indicator of b independent external bits has sign granularity b-1 at t=b. Another example below shows arbitrarily large r2-k even at optimal budget; the inequality does not claim tightness of that surplus for each circuit.

## 4. Target-forced demand after orbit cancellation

Use the switched bent family and b independent blocks from MULTISHIFT_INTERACTION_DEMAND.md, m>=4. Write L for the b-dimensional span of the distinguished shifts, and c for the b-bit output slope on an L-coset. The response indicator Phi_c is invariant under L and is a test of the full joint transcript (the output mask and affine output slopes are fixed). Its exact sign granularity is b(2m-3)-1, from the already proved tensor Fourier identity. Therefore for EVERY response class there exists an actual orbit with
    t+r2-k >= b(2m-3), equivalently t+N_0-N_2 >= b(2m-3).     (1)
In particular for t<b(2m-3), a selected witness must contain a rank-two event and consequently k>=2 and N_2>=1. Each response class must therefore contain an orbit with
    r2 >= b(2m-3)-t+2,
    N_0 >= b(2m-3)-t+1.
At the strongest single-shift lower bound t=b(2m-4)+1 and b>=2, the respective demands are b+1 and b, instead of the preceding b-1 rank-two demand. Moreover at least four DISTINCT transcript labels in the same orbit witness this stronger count, in each of the 2^b disjoint response classes. These are transcript labels, not distinct gate indices. At b=1 the threshold equals the joint demand; no positive deficit is forced and the strengthened positive-deficit conclusions do not apply.

Equation (1) is unconditional on the actual history. It strengthens necessary structural expenditure near the scalar threshold without establishing a stronger unrestricted gate-only lower bound. The no-rank-two class still needs t>=b(2m-3). More generally every history in which each rank-two event eliminates at least one new linear-structure direction has N_0=0, so the same gate bound holds. This is an actual restriction on the repeated interactions, not on depth or number of gate outputs.

## 5. Cancellation can be free even at an optimal gate budget

For every positive even t, use 2t+2 independent input bits s,r,u_1,v_1,...,u_t,v_t and the single target
    F_t = sum_(j=1)^t (s+u_j)(r+v_j).
All arithmetic is binary. The displayed t independent ANDs compute F_t. The input change p_j=s+u_j, q_j=r+v_j, retaining s,r, is invertible. Hence the target is linearly equivalent to an inner product on 2t bits with two unused coordinates. Its normalized sign Walsh coefficients on the active dual subspace have magnitude exactly 2^-t, and the rest vanish. The Fourier gate-denominator lower bound gives C_times(F_t)>=t, so the circuit is optimal. The gate functions themselves are linearly independent modulo affine functions, as is seen from the distinct quadratic monomials p_j q_j in those coordinates. No dead, redundant or cancelling duplicate gate is needed.

Take L to be the two-dimensional span of shifts flipping s and r. On every L-coset all t gate profiles have the same quadratic term sr. Their sum is affine because t is even:
    F_t = sum_j u_j v_j + s sum_j v_j + r sum_j u_j.
The two slopes are independent balanced bits. Every gate has rank two in the full L transcript at every input. The first gate destroys both common linear structures, so e_1=2 and K_1=0. Every subsequent gate has e_j=0. Thus
    r2=t, k=2, N_0=t-1, N_2=1, r2-k=t-2.
This surplus is unbounded even in optimal circuits with an affine final shift profile and independent output slopes. It disproves a universal bound r2<=k, or any budget penalty above the optimal scalar Fourier lower bound proportional to r2, N_0 or r2-k, even under minimality. It also disproves the claim that eliminating each hidden nonlinear profile necessarily requires an additional charged multiplication. Free XOR can cancel coincident quadratic profiles while all gates perform independently necessary computation globally.

The example does NOT refute a bound conditioned on the exact high-granularity switched-bent response indicators. Its own slope indicators are affine-flat indicators of codimension two and have sign granularity one. The gap between the large available transcript surplus and the small observable demand is explicit. A target-conditioned law must exploit exact output-response coefficients or other necessary global information, rather than just count nonlinear profiles or linear-structure losses.

## 6. Exact replay

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/shift_orbit_cancellation_replay.py (seed 2026120904). Checks 84 actual histories on independent raw pairs or arbitrary affine inputs, 324 full shift groups, 2,245 orbits (1,316 with nontrivial shrink), 8,437 actual orbit labels, 11,439 prefix-structure tests, 9,592 fibre rebasing tests, 289,240 exact Fourier entries and 1,296 orbit-union Boolean tests. Includes a sharp nonconstant orbit with negative corrected interaction allowance and three optimal free-cancellation circuits at t=2,4,6, comprising 4,368 complete actual transcript labels. Verifies the independent balanced slope indicators and exact minimal Fourier gate budgets. PASS initial capture 3f344f56c1f74f58b680e5a738e8ee7c. The symbolic proof, not finite replay, establishes the arbitrary-budget law and infinite counterexample family.

## 7. Disposition

The orbit-corrected conservation law charges the initial loss of shared linear structures, while measuring repeat interactions separately. Free cancellation in optimal circuits is a genuine counterexample to a universal additive cancellation tax. The next bounded mathematical obligation is a target-conditioned refinement distinguishing surplus that actually contributes to the fine dyadic response coefficients from surplus that disappears in the output projection. The switched-bent family is a calibration, not a superlinear lower bound or a resolution of the five-versus-six indexed embedding problem. Do not add the class counts or the rank-two counts as independent gate costs.

Boundary: EXACT_FULL_SHIFT_ORBIT_FOURIER_CONSERVATION__LINEAR_STRUCTURE_SHRINK_TRANSPORT__EVERY_RESPONSE_CLASS_STRONGER_REUSE_DEMAND__OPTIMAL_FREE_CANCELLATION_COUNTEREXAMPLE__TARGET_CONDITIONED_SURPLUS_CHARGE_OPEN.
