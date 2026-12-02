# SCC-001: quadratic seed divisibility at saturated feedback rank

Status: author-derived exploratory mathematics and exact finite regression. Not independently adjudicated, Lean-certified, or a novelty claim. Extends [common feedback rank](COMMON_FEEDBACK_RANK.md), protected base 771da84d9b5392ab75e03fbb6b6e327dc792c7db. Model: free affine operations, charged ANDs, unrestricted nonlinear reuse.

## 1. Simultaneous maximal-degree exterior recursion

Use the predecessor notation: a t-gate circuit, triangular feedback matrix D, U=im D of rank kappa, and echelon basis u_i of U ordered by increasing largest pivot p_i (indices 1..t). Put h_i=u_i dot g. Each h_i is a Boolean quadratic polynomial H_i(x,h_<i), and every available output is a Boolean quadratic polynomial R(x,h_1,...,h_kappa). Treat x and h as independent formal Boolean variables until substitution. The degree filtration on their Boolean ring has associated graded exterior algebra over F2: the symbol of a product of total maximal possible degree is the wedge product, since repeated variables reduce degree.

Let T_kappa be the degree-two homogeneous symbol of R, and A_i the degree-two symbol of H_i in the exterior algebra on x,h_<i. For i descending from kappa to 1 define

$$
T_{i-1}=A_i\wedge\partial_{h_i}T_i.
$$

Here the contraction partial removes h_i from each monomial containing it and kills the others. Inductively T_i is the degree-(kappa-i+2) symbol of the output after eliminating h_kappa,...,h_(i+1), including zero if the upper degree is unattained. In fact, writing that polynomial as P_0+h_i P_1 in its square-free representation, the next substitution is P_0+H_i P_1. If the current degree bound is b, P_0 has degree <=b, P_1 has degree <=b-1, and only the product of their relevant maximal symbols can attain b+1. Thus the recursion is exact, including cancellations and degree losses. No lower-degree term can recover a lost unit of degree later because each substitution increases degree by at most one.

In particular if kappa>=1, all available output symbols of degree kappa+2 lie in the single subspace

$$
A_1\wedge\bigwedge^{\kappa}E,\qquad E=\mathbb F_2^n.
$$

This is a common quadratic divisor of the entire maximal-degree output shadow, not independent divisors for each output. The nonzero seed A_1, when a saturated output exists, is a sum of at most p_1 wedges of linear input forms: the gates through p_1 have no feedback, since every feedback column supported strictly before p_1 is zero by the largest-pivot basis property. All pivot positions lie in 1..t-1 by strict triangularity. Consequently the alternating matrix of A_1 has rank <=2p_1<=2(t-kappa). Both the factor and seed-rank restriction are necessary. The recursion is also defined when kappa=0, with no forced seed divisor.

## 2. A direct nondivisibility witness

For d>=3 take independent d-dimensional coordinate blocks A and B, with top exterior volume elements a and b. Set H=a+b. There is no Q in exterior degree two and R in exterior degree d-2 with H=Q wedge R. Indeed Q wedge Q=0 in characteristic two, so Q wedge H=0 would be necessary. Decompose Q into within-block and mixed components Q_A,Q_B,Q_AB. The mixed component wedges to zero with each volume. The two other contributions Q_A wedge b and Q_B wedge a have distinct bidegrees (2,d) and (d,2), and are injective in Q_A,Q_B. Hence both within-block components vanish. Every monomial of Q_AB wedge R has positive degree in both blocks, and cannot equal H, which has nonzero pure-block components. This argument still excludes divisibility after extending by other input coordinates: project all other coordinates to zero in the exterior algebra. It uses only the given target symbol, not circuit minimization. Thus any circuit of a target with this degree-d symbol has feedback rank >=d-1, improving the predecessor degree-only bound d-2.

## 3. A strict target-only spectral consequence

Define B(k,s)=sum_{j=0}^{min(k,s)} binomial(k,j). For positive integer slack s define K(s) as the largest integer k>=0 satisfying 4^s B(k,s)>=2^k. The binomial tail 2^(-k)B(k,s) is nonincreasing in k, as proved in the predecessor, and tends to zero at fixed s. In particular K(1)=4, K(2)=9, K(3)=15. Let d=K(s)+2 and m>=2d. On two m-bit blocks x,y use the explicit bent target

$$
f(x,y)=x\cdot y+\prod_{i=1}^{d} y_i+\prod_{i=d+1}^{2d}y_i.
$$

Its degree is d, and section 2 excludes feedback rank d-2. The normalized Walsh coefficient at (u,v) is 2^(-m)(-1)^(u dot v+h(u)), by summing over x, where h is the sum of the two monomials. Therefore granularity gamma=m, all 2^(2m) coefficients are nonzero, and the odd residue has density one. Nonlinear dimension is 2m, as follows from full Walsh support (a constant directional derivative would constrain it to a hyperplane).

If a circuit of <=m+s gates exists, pad it by redundant zero gates to t=m+s. Apply inequality (3) of COMMON_FEEDBACK_RANK.md with r=2m and bit s of the scaled spectrum. It forces 1<=4^s 2^(-kappa)B(kappa,s), i.e. kappa<=K(s). But d=K(s)+2 and the exterior witness forces kappa>=d-1=K(s)+1. Contradiction. Thus

$$
C_\times(f)\ge m+s+1.
$$

At budget m+s the predecessor degree-only elimination of (3) does not reject this target: kappa=K(s)=d-2 satisfies that scalar necessary inequality. The new certificate supplies one more gate of exclusion at precisely this boundary. This is a strict improvement over that specified test, not every known lower bound. For s=1,d=6,m>=12 it proves C_times>=m+2; a direct construction uses m+2(d-1) gates. In the general family the latter remains a linear upper bound because m>=2d. No superlinear or SAT claim. No implication that a target with a divisible leading symbol is realizable at the budget.

## 4. Evidence and limits

Run python3 research/SCC-001/feedback_divisor_replay.py (standard library, seed 20261202). 1,920 randomly generated circuits on 3..6 inputs and 1..6 gates. Independent truth-table Mobius transformation agrees with exact exterior recursion for 2,778 available gate-output shadows, including 562 nonzero saturated shadows. 835 seed polar-rank checks; 365 within/mixed-block nondivisibility component checks for d=3..8 and exact ranks of the within-block obstruction map; 12 exact integer K(s) thresholds; independent full Walsh transform of the d=3,m=6 bent fixture (4,096 coefficients). The general d=K(s)+2 bent claim uses the displayed symbolic Walsh proof, not enumeration of its larger truth tables. PASS capture 02bd6daf00ac47e3b4bc4d611f383d7c; script SHA256 ccbff351d6884a7434f8416db0738b8d636a144d75338e0bba2ec35263d18955. Finite tests are not independent proof or certification.

The maximal-degree recurrence retains exact shared feedback structure but addresses saturated degree only. The next obligation is a degree-deficit filtration retaining common lower-degree terms through reverse elimination: Boolean idempotence produces lower-degree contributions, so applying the maximal-degree exterior recurrence at lower grades is invalid. Seek quantitative rank/ideal obstructions stable under growing deficit and arbitrary reuse, rather than treating one missing degree as a general conservation law. No unrestricted SAT demand, proof certification or novelty assessment.

Boundary: SATURATED_FEEDBACK_COMMON_QUADRATIC_SEED__EXACT_EXTERIOR_REVERSE_RECURSION__BENT_BOUNDARY_SEPARATOR__DEGREE_DEFICIT_TRANSPORT_OPEN.
