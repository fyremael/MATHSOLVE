# SCC-001: shared two-coordinate geometric transport and exponential observable reuse

Status: author-derived proofs and bounded exact regression, not independent adjudication, formal certification or novelty assessment. Protected base f8da9861c590b1c787df46f700991016f66e2ac2. Continues COMMON_ORBIT_PACKET_GEOMETRY.md, OBSERVABLE_ORBIT_RESIDUES.md and COMMON_GAUGE_RESIDUE.md. Arbitrary affine inputs, binary AND charge, free affine operations and arbitrary reuse. Includes unconstrained planes and exact signed carries. No stronger unrestricted gate lower bound is claimed.

## 1. Retain the whole homogeneous packet system

At a prefix of j gates use raw frequency space E=F2^(2j), common effective-bit linear graph a=D xi (the homogeneous part of a=c+D xi), and the actual frequency projection M:E->F2^n. Each packet pattern records the local type and, for every plane, active or inactive. The homogeneous subspace U in E is defined by the following local equations from COMMON_ORBIT_PACKET_GEOMETRY:
* active plane: a_i=0 (homogeneous part of a_i=1);
* inactive plane: a_i=0, xi_i=eta_i=0;
* line: (xi_i,eta_i) dot u_i=lambda_i a_i;
* point: no equation.

The polar form beta of the quadratic phase is the sum of the standard alternating forms of the active plane pairs, restricted to U. Let K=U intersect ker M, R=rad(beta restricted to K). Define the latent projected direction
    T=M(U intersect R^perp),
where orthogonality is with respect to beta. If the actual affine raw packet is nonempty, its quadratic pushforward is either zero or a quadratic-sign packet with support direction T, by the quadratic Gauss sum formula of SPECTRAL_STRATA. The homogeneous formula defines T even for an empty affine packet. It is important not to erase those latent patterns, or to identify different U,beta,K with equal T. Affine offsets and output masks change affine right sides, not these homogeneous data.

Append one gate, with new raw frequency y in F2^2. On the old effective bits the new homogeneous graph is a=D xi+E_new y, where the same two feedback columns E_new apply to EVERY old packet pattern. The new effective bit has homogeneous value zero. The new projection is M'(xi,y)=M xi+M_new y, with the SAME two columns M_new for all patterns. For each fixed prefix pattern let Umax be the homogeneous solution space of its old local equations with these new effective bits, without imposing the new local equations. Then Umax intersect E=U and delta=dim Umax-dim U<=2. The local equations of any new type/active choice involve only y and the new effective bit zero. Every child direction U' satisfies U subset U' subset Umax. Thus all child systems come from one common two-coordinate extension of the old graph, not new independent feedback matrices. This is a statement about every latent pattern simultaneously; affine solvability and actual occurrence still have to be imposed.

## 2. A common interval surviving quadratic Gauss cancellation

Fix a prefix pattern. Write Kmax=Umax intersect ker M', kappa=dim Kmax-dim K, so 0<=kappa<=delta<=2. Extend beta to the old-active-pair form on Umax (ignore the last raw pair for the moment). Define
    J=Kmax intersect K^perp,
    R0=R intersect Kmax^perp,
    C=M(U intersect J^perp),
    Eplus=M'(Umax intersect R0^perp).
The polar form on a child U' is either beta or beta plus the new pair alternating form, depending on whether the last gate is an active plane. Pairings with any vector in the old space E are the same in either case.

We prove the simultaneous interval
    C subset T, T' subset Eplus,
    C subset T' and T subset Eplus,
    dim T-dim C <= kappa,
    dim Eplus-dim T <= delta.                         (1)
Here T' is the latent Gauss direction of ANY child pattern, with K'=U' intersect ker M' and R'=rad(child beta restricted to K'). Indeed R0 is contained in R', since its vectors lie in K and pair to zero with Kmax, independently of the new pair term. Also R' is contained in J, since each vector in R' annihilates K and lies in Kmax. Since J intersect K=R, J/R has dimension at most kappa, so imposing J instead of R costs at most kappa dimensions on U intersect R^perp, hence at most that many projected dimensions. This proves the lower inclusion and loss bound; for u in U annihilating J, it annihilates R' under either polar form. The upper inclusions follow from R0 subset R and R0 subset R'. For the upper dimension, Eplus intersect M(U)=M(U intersect R0^perp): if M'v=M u with u in U, then v-u lies in Kmax and hence annihilates R0. The codimension of R0 in R is at most kappa, so the dimension gain inside M(U) is at most kappa. The gain beyond M(U) is at most dim M'(Umax)-dim M(U)=delta-kappa. Summing gives (1).

Therefore all child Gauss support directions, together with the prefix T, lie in ONE interval of width at most kappa+delta<=4. Each child can lose at most kappa<=2 dimensions relative to T, and add at most delta<=2. This includes active plane polar additions, projected cancellation, rank-deficient raw maps and all local line/point choices. Intersecting every space with the common shift annihilator L^perp preserves the inclusions and does not increase either dimension bound. Affine frequency shifts change positions only. If a projected packet is zero, its latent direction remains in the interval but contributes no coefficients. In particular (1) is NOT a statement that every observable new support is close to an observable nonempty support at the preceding output mask. It is a family law on retained common systems.

The same interval contains all siblings, rather than independent per-child estimates. Its width is bounded in terms of the newly appended pair, regardless of the number of earlier gates or of the complexity of the prefix. Iteration measures relative acquisition with explicit ancestry. It does not imply a small number of distinct observable T values when many different latent ancestors are reused.

## 3. Exact orbit-tree capacity and signed integer transport

Fix a shift subspace L in the actual input domain throughout the history. A prefix orbit O has stabilizer K_L and size 2^k. For one representative D the next two operand-difference profiles A,B are fixed by the prefix, since the operands are affine in the inputs and preceding gates. Write r=rank(A,B). The next output-difference profile is p B+q A+AB, so there are at most 2^r extensions of this representative label. The possible operand sets C for these extensions are the parallel affine cosets of the kernel of the two-column system. Rank zero gives the whole plane; rank one two parallel lines; rank two four points.

The stabilizer loss e is determined by the parent profiles (SHIFT_ORBIT_CANCELLATION): e=0 at ranks zero and one, and at rank two it is the rank of the two constant operand slopes on K_L. It is therefore common to all children of this parent orbit. Each child orbit has size 2^(k+e), of which exactly 2^e labels extend D, by the orbit-stabilizer theorem. Consequently the number of actual child orbits is at most 2^(r-e), including rank-deficient affine projections. On independent formal raw pairs, every local assignment is possible given the previous raw prefix, so the bound is equality. The full shifts may have a kernel in raw space; the stabilizer calculation still uses the same group L.

Put q(O)=j+r2(O)-k(O), z(O)=number of rank-zero gates in its prefix. The increment of q is max(1,r)-e, and that of q-z is r-e. Starting at the unique empty orbit with q=z=0, the weighted branch budget gives
    sum_(actual prefix orbits O) 2^(-(q(O)-z(O))) <= 1.   (2)
At a node the sum of the weights of its children cannot exceed the parent weight. In particular (2) holds for any antichain of orbit nodes (no node descends from another), and for the full level j. It is equality at full levels for independent formal raw pairs. This accounts for all unconstrained planes as well as actual orbit merging: rank zero uses a possible denominator bit without splitting the transcript orbit. The simpler sum 2^-q<=1 follows, but neither bound counts separate gates on distinct branches.

To retain signs and ALL carries, store for each actual representative prefix fibre I_D and each affine mask psi in the span of inputs and previous gates the integer Fourier array
    P_D^psi = 2^s Fourier(I_D (-1)^psi), s=j+r2(D).
Integrality follows by the same modified-history sign expansion as OBSERVABLE_ORBIT_RESIDUES before orbit summation; psi need not have affine shift profile. Write u,v for the next actual operands and g=uv. For the child label E specified by C subset F2^2, and epsilon in F2, the exact local integer coefficients are
    H_C^epsilon(a,b) = 2^max(1,r)/4 sum_((p,q) in C)
                           (-1)^(epsilon pq+a p+b q).
They are integers: for r=0 the whole-plane Walsh sum is either 0, +/-2 or 4; for r=1 a two-point sum is 0 or +/-2; for r=2 a singleton sum is +/-1. With s'=s+max(1,r),
    P_E^(psi+epsilon g) = sum_(a,b in F2) H_C^epsilon(a,b) P_D^(psi+a u+b v).  (3)
This follows by Fourier expansion in the two operand bits, followed by multiplication by the parent fibre phase. All children and both output-mask choices use the SAME quartet of old arrays, with the same actual u,v. The equation remains correct if those masks coincide or include affine input terms. It is an integer identity, not a parity-only recurrence; all signs and carries are preserved.

At the finest allowed scale, for a fixed D and fixed psi, the mod-two arrays of all its children and both epsilon values lie in a span of dimension at most one for r=0 or r=2, and at most two for r=1. At rank zero the old-mask choice epsilon=0 is zero mod two and epsilon=1 is the XOR of all four arrays; at rank two all coefficients are odd, giving that same XOR for every C and epsilon. At rank one each nonzero row is the indicator of one of the two parallel two-frequency cosets of the fixed kernel direction annihilator, so only the two pairwise XORs occur. The dimension bound is on the span of these entire frequency arrays, not on independent choices of coefficients at each frequency. It applies before distinct child-dependent demodulations. For an affine output shift profile, demodulate with a linear phase psi on the representative and restrict to L^perp: the scaled orbit numerator at q=s-k is exactly the corresponding P_D on that slice. To add several orbits with different q, choose one common integer scale Q>=max q and sum their arrays with multipliers 2^(Q-q). If the target denominator is B<=Q, its odd mask is the bit Q-B of that sum, provided the target grid is 2^-B. This transports the actual carries, including orbits above threshold and all plane packets, without replacing them by independent parity masks.

Equations (1)-(3) describe a common geometric and arithmetic extension, not a target-only bound on the cost of finding its ancestry. The weighted tree accounts for multiplicity and the local array transform ties together all output phases; neither is a claim that exponentially many branches constitute independent expenditures.

## 4. One optimal gate can expose exponentially many directions

For m>=1 take independent bits s,x_1,...,x_m,z_1,...,z_m. Use m prefix gates
    g_i=(s+x_i)z_i,
then one final gate
    f=s sum_i g_i = s sum_i (1+x_i)z_i.
Use the one-dimensional shift group L spanned by flipping s. At the prefix, every gate difference is z_i. Thus there are 2^m transcript fibres, already invariant under L, exactly z=c. All have the SAME unsigned spectral direction Z=span{z-coordinate functionals}. Every signed phase in the prefix affine gate span is affine on each such fibre, so its nonzero signed support is a translate of this SAME Z as well. There is just one observed support direction, even if every prefix mask is retained.

The final gate difference is
    Delta_s f=sum_i (1+x_i)z_i.
On z=c this fixes c dot x+sum_i c_i. For c=0 the child fibre is unchanged. For each c!=0 there are two nonempty child fibres, whose unsigned spectra have the same direction
    Z+span{sum_i c_i x_i^*}.
These are pairwise distinct as c ranges over the nonzero vectors in F2^m, and distinct from Z. Thus a SINGLE charged gate exposes 2^m-1 genuinely new observed spectral direction spaces, reusing the m previous gates. No rank-two events or high-capacity carry complications are needed. The prefix latent line types differ even though the observed directions agree. The common interval theorem does not identify those distinct antecedents.

The final circuit is optimal: its derivative is a nondegenerate inner product on 2m bits up to an affine term, with exact sign Walsh granularity m. The single-shift conservation law DERIVATIVE_TRANSCRIPT_CONSERVATION requires t>=m+1, achieved by the displayed circuit. Equivalently the nonlinear dimension of f is 2m+1. Hence no universal constant, polynomial in the prefix observed-direction count, or additive budget penalty proportional to the number of newly exposed directions can hold, even for optimal computations. This does not contradict a relative bound using the actual latent prefix constraints: they have already acquired the information needed to distinguish all c.

## 5. Target-forced prefix deadlines and conditional latent diversity

The orbit capacity q increases by at most two at each gate (and never decreases), by section 3. Fix any cut j=t-s. A final fine orbit with q>=B MUST descend from a prefix orbit of capacity q_j>=B-2s. Conversely every final orbit descended from a prefix with q_j<B-2s is coarse at threshold B; their total signed and unsigned response contributions have grid 2^(-(B-1)) Z. This holds for arbitrary plane patterns and all high-capacity carries. It is valid on every affine phase graph preserving the chosen shift group. Thus in the switched-bent family of OBSERVABLE_ORBIT_RESIDUES every response class on every such graph must contain at least 2^b(2^b+1) distinct z points whose actual prefix transcript orbit already meets q_j>=B-2s. All those points are measured against the final target response class, not against a freely chosen intermediate target. This is an unconditional prefix deadline for the necessary fine support, albeit vacuous when B-2s<=0. It does not assert that those points all have distinct prefix orbits.

Under the two saturation and all-constrained hypotheses of COMMON_ORBIT_PACKET_GEOMETRY there is also a deadline for distinct LATENT types. There are at least 4^b distinct final structural types in each response class because at least that many distinct final unsigned spectral directions are needed. Every such type has only lines and points at its gates, so there are at most seven possible local suffix types per gate. Hence at cut j the set of distinct prefix types occurring among those final fine witnesses has cardinality at least ceil(4^b / 7^s), even if their observed prefix spectral directions all coincide. More precisely let A_c be this set of prefix types, and let r2(tau) count its point gates. If B>t, each fine orbit has at least R*=B-t+2 point gates by the first-rank-two shrink theorem. Otherwise use R*=max(0,B-t). A type tau can then have at most
    sum_(r=max(0,R*-r2(tau)))^s binom(s,r) 6^(s-r)
suffix words; an empty sum is zero. Consequently the sum of these capacities over A_c must be >=4^b. This counts possible type continuations, not independent new gates, and is conditional on the two predecessor hypotheses. These prefix ancestry constraints are exactly the distinction illustrated by section 4: equal visible supports are not interchangeable when their acquired latent types are different.

## 6. Exact regression

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/family_geometry_transport_replay.py (seeds 2026121005/06). Initial expanded PASS capture aa6472a8bda541daa58090579b84ee07: 600 prefix intervals, 5,400 child intervals, 3,600 direct affine-quadratic Gauss checks (2,860 nonzero), 24 genuine radical losses and 448 upper-envelope gains. On 56 actual histories with independent raw pairs or arbitrary affine input maps, check 1,115 parent orbits, 1,969 capacity increments, 520 weighted orbit levels, 5,008 signed phase rows (536,000 exact integer coefficient comparisons), 1,115 same-quartet parity-rank checks, and 38,760 exact grouped signed/unsigned carry entries. Five optimal reuse examples m=1..5 expose 57 distinct new directions in total, with the exact single-shift optimality bound and direct Walsh support checks. The arbitrary-budget results follow from the symbolic proofs; replay is author-side finite regression only. Predecessor common packet replay is required.

## 7. Scope and next obligation

The exact common two-coordinate extension (1), orbit-tree weight (2), and signed integer transport (3) incorporate both escape routes of the preceding conditional incidence theorem. They constrain what can coexist in one history, while the optimal counterexample rules out charging newly visible directions as separate acquisitions. The prefix deadlines of section 5 connect the conserved extension to the necessary target distribution and (conditionally) to latent ancestry diversity. They do not yet imply a stronger gate-only lower bound for the switched-bent target. The next objective is to derive a target-forced demand on the LATENT ancestry (including distinct constraint systems with identical observed directions), or an invariant of the whole exact quartet transport that excludes economical common histories. Do not infer an exponential gate count from an exponential direction count.

Boundary: COMMON_TWO_COORDINATE_EXTENSION__SIMULTANEOUS_GAUSS_DIRECTION_INTERVAL__WEIGHTED_ORBIT_TREE__EXACT_SIGNED_QUARTET_CARRIES__OPTIMAL_EXPONENTIAL_OBSERVABLE_DIRECTION_REUSE__TARGET_FORCED_LATENT_ANCESTRY_OPEN.
