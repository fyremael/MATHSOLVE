# SCC-001: necessary continuation cosets and private context acquisition

Author-derived exploratory theorem and bounded exact regression, not independent adjudication, Lean certification or novelty assessment. Research base bcd5f64c17a62880c1ada1ed1a21a0921c52fcf3. Continues COMPOSITIONAL_CERTIFICATES.md, CONTEXTUAL_ACQUISITION_TRADEOFF.md, INDEXED_FACTORIZATION_RIGIDITY.md and SYNCHRONIZED_DEPTH_CAPACITY.md. One Boolean output, free affine operations, charged AND, unrestricted reuse. We derive a necessary continuation contract forced by the indexed restrictions of a single target. The charged features are actual gates in the original circuit, not materialized residuals.

## 1. A common operand quotient, with disjoint resource charges

Split inputs into x in F2^n and y in F2^m. Classify every gate of ANY actual history as context-only if its output depends only on y (including constants), or data-bearing otherwise. Let j and s be the respective counts, so t=j+s. This is a semantic classification, not a chronological cut. A context-only gate may have used data-bearing predecessors. Grant its value as a formal context function for the purpose of the normal form, but keep the charge j. No claim that it can be precomputed with j gates is made.

Retain the actual s data-bearing gates in order. Split each operand into its affine x term, its context-only term (an affine combination of raw y and context-only outputs available at that gate), and its fixed linear combination of strictly earlier data-bearing outputs. Absorb constants into context terms. Replace the sums of the first two terms by formal raw operand bits. The same triangular computation H on 2s formal bits, and the same final output mask on its s gates, work for every context:

$$
f(x,y)=A(x)+B(y)+H(Lx+R(y)).
$$

Here A is affine, B is context-only, L is linear, and each coordinate of R belongs to the actual bank V_y spanned by 1,y and the j context-only gate outputs. This follows by induction over the data-bearing gates. Granting all context-only outputs in the description does not alter their actual chronological use or remove their resource charge.

Write r=rank L and let pi be the quotient by im L. The common context signature C(y)=pi R(y) takes values in a space of dimension 2s-r. Every coordinate of C is in V_y. If C(y)=C(y'), there exists h with Lh=R(y)+R(y'). Then f_y(x+h)+f_(y')(x) is constant, since the H terms coincide and A is affine. This is an actual common-circuit necessity, not independent fitting of contexts.

Define P(y) to be the translation class of f_y modulo addition of arbitrary affine functions of x (a finite equivalence relation; translations preserve the affine subspace). The slightly weaker affine-modified class suffices. Necessarily P factors through C. Let M be the number of different classes. Define the common constant-derivative space

$$
K_f=\{h:\Delta_h f_y \text{ is constant in }x\text{ for every }y\},
\qquad d=n-\dim K_f.
$$

K_f is linear by the translation identity, and ker L is contained in it. Thus r>=d. For quadratic restrictions, P is exactly the indexed polar matrix (translations change only affine terms, and equal polar matrices imply affine difference); d is the rank of the stacked polar matrices. Neither invariant requires materialization.

Let E_C be the span of 1 and the coordinates of C, with dimension 1+l. Let a=dim(E_C intersect Aff_y)-1, where Aff_y is the affine function space on context inputs. Since V_y extends Aff_y by at most j dimensions, a>=l-j. Choosing l coordinate combinations as a basis modulo constants determines C completely; its l-bit signature may have constrained range. Therefore

$$
\lceil\log_2 M\rceil\le l\le 2s-r\le2s-d,\qquad
j\ge l-a.
$$

In particular 2s>=d+ceil(log_2 M). This combines shared data-direction and context-class demand, not the maximum of independently evaluated residual costs.

## 2. The affine refinement profile and a tight private acquisition theorem

For a rank-a linear map of y into F2^a, consider the maximum number of P-classes occurring on any one fibre. Minimize this maximum over all rank-a maps, and denote the result rho_a(P). Affine offsets do not change the partition. The definition uses only the target indexed class map. It is not claimed efficiently computable for arbitrary succinct targets.

The a independent affine forms in E_C modulo constants can be used as the first a coordinates of the l-bit signature. On each of their common fibres the other l-a bits have at most 2^(l-a) values. Since P is constant on each C-fibre, we get the necessary refinement contract

$$
\rho_a(P)\le 2^{l-a}.
$$

Together with the inequalities of section 1 this is one system with common l,a,s,j, not separately optimized values for different obligations.

A stronger equality case: if M=2^q and 2s=d+q, then r=d, l=q, and the C-fibres are EXACTLY the P-fibres: the signature has at most 2^q values, all required by the distinct classes. Let a_P be the dimension modulo constants of the affine functions of y constant on every P-fibre. Then a<=a_P, giving

$$
j\ge q-a_P.
$$

If a_P=0, every nonconstant coordinate combination of the minimal signature requires a nonlinear context direction. At least q actual context-only charged gates are necessary, including when those gates are interleaved with data-bearing ones. This is independent lower bounding of private acquisition in a tight continuation budget. It does not require the actual circuit to compute any particular coding of P, or all of its class indicators. No claim of a contiguous prefix or independently computable pure bank is made.

## 3. Explicit family with exact private charge at the minimum data budget

For q>=1 use data triples (a_i,b_i,c_i) and context pairs (u_i,v_i), with h_i=u_i v_i. Set

$$
f_q(x,y)=\sum_{i=1}^q a_i(b_i+c_i h_i).
$$

The polar of the quadratic x-restriction on each triple is the form a_i wedge b_i plus h_i a_i wedge c_i. Thus P(y) is equivalent to the q-bit label h(y); M=2^q. Their common radical is zero: the radicals of the two forms for each triple have zero intersection. Hence d=3q. Section 1 implies s>=2q.

The zero label fibre contains the all-zero y and every standard coordinate vector, so any affine function constant on that fibre is constant everywhere. Thus a_P=0. Every history with s=2q requires j>=q. Conversely compute the q context products h_i, then c_i h_i and a_i(b_i+c_i h_i) for each i. This uses exactly s=2q and j=q, all data-bearing gates genuinely depend on x. Therefore both the minimum s and the minimum j conditional on that minimum s are EXACTLY attained. It is not an assertion of unconditional minimum total cost.

We can also prove a tradeoff at every budget, without assuming tight saturation. For any rank-a linear map A on the 2q context bits choose a coordinate column basis; let p_i in {0,1,2} be the number of selected columns in pair i, with sum p_i=a. On a fibre h_i=1 the pair is fixed at 11; on a fibre h_i=0 it can be 00 or either of the two unit vectors. Fix nonbasis coordinates in zero pairs to zero and vary among the zero vector and each selected unit vector. The contributions of all selected columns are independent. Thus for each h-label its fibre has at least product_(i:h_i=0)(p_i+1) different images under A. Sum over the 2^q labels and divide by 2^a to get a lower bound on the average number of labels per A-fibre,

$$
2^{-a}\prod_i(p_i+2)\ge 2^{q-a/2}.
$$

The last inequality follows individually from (p+2)/2^p >= 2^(1-p/2) for p=0,1,2. The maximum is no smaller than the average, so rho_a(P)>=2^(q-a/2). (Finite fixtures show a stronger exact integer profile; no general exact formula asserted.)

Use the same a,l from section 2 to conclude l-a>=q-a/2, hence l>=q+a/2 and l+j>=2q. Since l<=2s-3q,

$$
\boxed{s\ge2q,\qquad 2s+j\ge5q.}
$$

These are necessary for every actual history, with no bound on reuse or interleaving. At s=2q they force q private context-only gates, exactly achieved by the construction. If j=0 they force at least ceil(5q/2) data-bearing gates. For intermediate budgets they force j>=max(0,5q-2s). They imply unconditional total cost >=ceil(5q/2), and the explicit upper bound is 3q. The unconditional bound is only linear and coincides in order (and numerical value here) with the elementary nonlinear-dimension bound. The new information is the exact conditional private charge and tradeoff, not a stronger overall complexity claim.

## 4. Evidence and research boundary

Run python3 research/SCC-001/necessary_continuation_replay.py. Script pinned at eb6da8a7981ca464b10e662709963bddbb7ba5ec, SHA256 3d1d8df0b6113d0020de886b708c1b6403fee304eb25bfed63bf12bf4381a912; capture 67f5b9de0acf4d5bacec392cbe2ac2f4. Exact PASS: 216 actual histories on 1..3 bits per block, 687 actual gates, 105 context-only gates including 49 after data-bearing gates; 4,704 pointwise reconstructions of the common triangular history, 755 equal-coset class checks, 216 full affine-refinement profile checks, 72 saturated cases. For q=1,2,3 independently enumerate all 2,897 affine direction spaces of the context domains, verifying the incidence lower bound by exact integer arithmetic and the class profiles; 33,824 target points verify the explicit witness, with distinct polar matrices and common radical zero. This finite regression is not formal proof or independent attestation.

The certificate is target-conditioned, preserves the common continuation map, and charges actual context-only gates disjointly from data-bearing ones. The affine partition profile is a hierarchy of obligations on the same encoding. Its major limitation: the information-capacity charge can be bypassed by allowing more data-bearing gates, and the exhibited demand is linear. Even the strongest class-count bound has log M<=m and d<=n. No generic superpolynomial lower bound follows from these counts. The next question is whether the induced class map must satisfy additional algebraic compatibility contracts that bound the cost of the extra signature bits, not merely their number. In particular seek a simultaneous hierarchy of target-forced relations on the same formal H and on overlapping context partitions, with a disjoint or amortized resource charge. Do not sum lower bounds from overlapping gate counts as if they were independent. No SAT separation, unrestricted superpolynomial lower bound, or independent mathematical certification.

Background: multiplicative complexity with affine equivalence, Boyar et al., https://www.nist.gov/publications/boolean-functions-multiplicative-complexity-3-and-4 ; contextual single-output certificates here are not a claim of novelty relative to all literature.

Boundary: COMMON_CONTINUATION_COSET__AFFINE_REFINEMENT_PROFILE__EXACT_TIGHT_PRIVATE_CONTEXT_CHARGE__ALL_BUDGET_TRADEOFF__SUPERLINEAR_TARGET_DEMAND_OPEN.
