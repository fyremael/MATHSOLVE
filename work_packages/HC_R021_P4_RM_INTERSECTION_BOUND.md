# HC-R021-P4 — Real-multiplication intersection bound

**State:** candidate Solve lemma; not certified  
**Parent:** `9ad3589226c09069f3005e495797df4d64bf366d`  
**Date:** 2026-12-03  
**Campaign:** HC-001; restricted target HC-R021-A8-CM4-C2

## HC-R021-L012 (candidate): eliminate the small numerical exceptions in L011

Assume the hypotheses of L011, including simple admissible Example 11.2.7 gluing, a transitive pure-translation action with linearization, and the source assumptions: genus-four Jacobian, principal polarization Theta, real quadratic multiplication by F, g an automorphism with g* = eta(f), norm(f)=1, f^2 != 1, q a positive integer. Write D=g*Theta, H=(g^-1)*Theta, and I=integral_X D H^3.

Then with t=Tr_{F/Q}(f),

    I = 12(t^4 - 4t^2 + 2) >= 564,
    dim Ext^2_X(E,E)^G >= 188 q N - 2.

In particular neither dimension-forcing rank 20 nor injection of semiregularity on the full invariant Ext^2 is possible for any q,N >= 1 under these hypotheses. For a nontrivial transitive orbit, N>=2, so the bound is at least 374. This removes the apparent exceptions (1,2) and (1,3) in the coarse L011 bounds. It does not show that rank(ob_E)>20.

### Proof

Because g is an automorphism of the integral cohomology lattice, every eigenvalue of g* on H^1 is an algebraic integer. The field embedding is faithful, so both real conjugates of f occur (indeed each on a complex H^{1,0} block of dimension two). Thus f is integral and t is an integer. Norm one gives conjugates lambda and lambda^-1. They are real, and f^2 != 1 implies |t|>2; hence |t|>=3. This step does not assume the full ring of integers acts integrally.

Use the real-multiplication normal form already established in L006. Relative to H, D has eigenweights lambda^4, lambda^4, lambda^-4, lambda^-4 on the four complex directions. Write H=sum h_i in an adapted complex basis of decomposable two-forms, h_i^2=0. Its top intersection is 24 because H is principal. The commuting even forms satisfy

    H^4 = 24 h_1 h_2 h_3 h_4,
    D H^3 = 6 (2 lambda^4 + 2 lambda^-4) h_1 h_2 h_3 h_4.

Integrating yields I=12(lambda^4+lambda^-4). Since lambda+lambda^-1=t, the expression is 12((t^2-2)^2-2). The polynomial in t^2 increases for t^2>=9; its minimum there is 12(81-36+2)=564. This is a universal lower bound, not a claim that a suitable Jacobian or gluing realizes equality.

L011 gives dim Ext^2(E,E)^G >= (N q/3) I - 2, using finite etale descent and Serre duality. Substitution proves the bound. Since q,N are positive integers the right hand side is at least 186, greater than 28, the dimension of the degree-two semiregularity target, and greater than 20. This precludes full-invariant-space injectivity and the proposed proof of rank<=20 by smallness of that space. It does not preclude a 20-dimensional obstruction image inside a larger invariant space. QED.

### Arithmetic cross-check

Equivalently use S_0=2, S_1=t, S_{k+1}=t S_k-S_{k-1}. Then S_4=t^4-4t^2+2. At t=+/-3 the value is 47, I=564, and for q=1,N=2 the lower bound is 374 (not 14). At t=+/-4 the value is 194, I=2328. The excluded t=+/-2 yields I=24, explaining why the generic Khovanskii-Teissier bound cannot capture the nontrivial RM hypothesis.

## Consequences for the active obligation

No need to determine whether N=2 is actually realizable merely to test small-invariant-space dimension forcing: even if it is admissible, the route cannot work by this criterion. Curve-class realizability itself is not decided.

P4-A0d remains open. Focus on computing object-specific Yoneda actions on the eight L007 generators, or a symmetry that constrains the actual image rather than the dimension of the full invariant Ext group. A positive first-order result still requires A2 (all-orders stability). Weak equivariant semiregularity on a smaller obstruction space is not ruled out; Route G remains open. The restricted Hodge theorem and full Hodge conjecture remain unproved.

## Sources and status

- Eyal Markman, arXiv:2509.23079v1, section 11.2.1, Corollary 11.2.6 and Example 11.2.7: https://arxiv.org/html/2509.23079v1
- work_packages/HC_R021_P4_CONTRACTION_RANK.md (L006 normal form).
- work_packages/HC_R021_P4_EQUIVARIANT_DIMENSION_OBSTRUCTION.md (L011 exact intersection-dependent bound).

This is a candidate research lemma, not a MATHCERT disposition or new Hodge case. Require exact-head specialist mathematical scrutiny before protected proof promotion. No novelty or priority assertion.
