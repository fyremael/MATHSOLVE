# NS-CI-R014-A2-L5-57 — Positive stock absorption of strict-high self-renewal

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-56 merge 00a50e0de97e45399a3d5ccf5dea25f0f2c8dc02, blob 65557bd72ee02fb91098890da2998668fe0e63c9. Integration base 81914d83ab7bd7a30fbaeac2eedd8d48c6ce81ae. Use the L5-53 observation bank and L5-55 heat-pair resolvent in the actual unforced whole-space Leray-Hopf equation. We prove absorption of the pure strict-high cubic renewal in a positive softened inverse-square stock ledger on fixed-tail intervals, provided the threshold is sufficiently small in terms of the LP partition and stock exponent. This is not absorption relative to the signed actual pair force, nor closure of replenishment, changing-tail/scale stock accounting or A2. No certification.

## 1. Fixed physical tail and genuine source split

Let J be a L5-53 parabolic observation window at frequency lambda>=4, and I=[a,b] a subinterval. Let S_K0 be a real even smooth radial low-pass with symbol equal to one on |k|<=K0, zero on |k|>=2K0, between zero and one; write H=1-S_K0, h=H u, v=S_K0 u. Here H denotes the fixed high-pass operator, not the guard amplitudes of L5-56. All cutoffs in this tranche are fixed on I. Choose K0>=C_LP lambda sufficiently large for the remote-pair divisor and enlarged support cutoffs of L5-55. Require K0>=C_LP Lambda(t) almost everywhere on I, with C_LP also large enough that every LP shell meeting h has index p>Q(t). This is a hypothesis about the interval, not an implication of A2 or an assertion of bounded selector variation. Then h is solenoidal, supported above K0, and for h_p=Delta_p h,

    ||h_p||inf<=C c0 nu lambda_p

at almost every time on I. Indeed H commutes with Delta_p and is uniformly L-infinity bounded (identity minus a smooth convolution); nonzero shells have lambda_p>=c_LP K0, hence p>Q. Put a_p=||h_p||2. The zero shells may be omitted. LP square sums with powers of lambda_p are equivalent to the corresponding homogeneous Sobolev norms on this high support, with constants uniform in K0.

The actual shell evolution has the exact source split

    partial_t h_p=nu Delta h_p+N_p^h+J_p,
    N_p^h=-Delta_p H P div(h tensor h),
    J_p=-Delta_p H P div(v tensor v+v tensor h+h tensor v).

The first source is entirely internal to the selected high field; the second has at least one complementary factor. The smooth H is not an orthogonal projection, so self-transfer is not presumed to vanish in a weighted energy identity. The two fields overlap in the cutoff transition zone; the split is exact algebraically, not a sharp partition of physical energy.

Let F_h=-T(t) P div(h tensor h) be its force on the bank. Every contributing pair of h_p,h_j is comparable, |p-j|<=d, because both frequencies are remote and the output support is |k| between lambda/4 and 4 lambda. The fixed d is supplied by the support triangle inequality. Sum all these ordered pairs, with K=max(lambda_p,lambda_j) in each resolvent. Define

    B_h=sum B_pj(t;h_p,h_j),
    W_h=sum [B_pj(t;N_p^h,h_j)+B_pj(t;h_p,N_j^h)],
    W_J=sum [B_pj(t;J_p,h_j)+B_pj(t;h_p,J_j)].

These are the same heat resolvent operators as L5-55, on the actual high-pass shell equation. In particular

    partial_t B_h=-F_h+W_h+W_J.

For fixed bank and tail the sum and its integrated derivative are justified by the L2 product estimates and fixed-scale convergence argument of L5-56: h is in L-infinity_t L2 intersect L2_t H1, both h and v are bounded Fourier multipliers on L4, and ||u||4^2 is time-integrable on a finite interval by Leray interpolation. The shell sources in L2 are bounded by C lambda_p ||u||4^2 a.e.; the inverse-frequency square sum and finite partner count give convergence of the renewal tails in L1_t bank. The stock has uniform-in-time convergence by the energy bound. No Q derivative occurs. Coarse transport can separately be removed using the L5-56 commutator; this tranche isolates the pure h tensor h source, not the whole W_Sigma of L5-56.

## 2. Absolute pure-tail renewal: the softened weight

Fix 0<s<1 and set alpha=2(1-s)>0. Define the positive weighted stock and its viscous dissipation

    E_s=(1/2)|| |D|^(-s) h ||2^2,
    D_s=nu|| |D|^(1-s) h ||2^2,

where |D| has Fourier symbol |k|. They are finite under Leray in L-infinity_t and L1_t respectively, because h is supported above K0>0. Define the common dimensions for the bank ledger by

    P_s=lambda^4/(nu K0^alpha) E_s,
    L_s=lambda^4/(nu K0^alpha) D_s
       =lambda^4/K0^alpha || |D|^(1-s) h ||2^2.

We show the stronger absolute (before summing signed vectors) estimate

    sum_(p,j) ||B_pj(N_p^h,h_j)||bank
       + ||B_pj(h_p,N_j^h)||bank
           <= C_s c0 L_s.                                      (1)

Besides the L2 x L2 -> L-infinity resolvent estimate of L5-56, use the L1 x L-infinity -> L-infinity bound

    ||B_pj(t;f,g)||bank <= C lambda^4/(nu K^2)||f||1||g||inf,

and its exchanged version. To prove it, use the heat integral representation with input cutoff kernels in L1 (on L1 and L-infinity respectively), the output kernel in L-infinity applied to their L1 product, then integrate in the heat parameter. As in L5-56, the two comparable input heat exponentials dominate the compact output inverse heat growth for K/lambda sufficiently large. All constants are independent of shell indices and bank labels. This mixed norm is essential for the high-high-to-low interaction.

Decompose the quadratic source N_p^h by ordered LP input pairs (r,l). For a fixed support-dependent integer d' sufficiently large, call the inputs separated if |r-l|>d'; then the output index p is within a fixed distance of the larger input index r. Otherwise the two inputs are comparable, |r-l|<=d', with r>=p-d'' whenever the output contributes. These are exhaustive support cases, with constants d',d'' enlarged if needed. The multiplier Delta_p H P div has L1 convolution norm <=C lambda_p uniformly in p and K0 on nonzero output shells; this follows from smooth rescaled annular symbols, including the H cutoff (if its transition intersects the annulus the two scales are comparable).

For separated inputs use the lower input in L-infinity. The strict-high threshold and a geometric sum give

    ||N_p^(sep)||2 <= C c0 nu lambda_p^2 sum_(|r-p|<=C) a_r.

For comparable inputs use both in L2, giving

    ||N_p^(comp)||1 <= C lambda_p
        sum_(r>=p-C) sum_(|l-r|<=C) a_r a_l.

These bounds also justify the respective source sums by convergence in the indicated norm at each a.e. time. For example the comparable products are absolutely summable in L1 before the fixed multiplier; the separated contributions have finitely many upper shells and geometrically bounded lower L-infinity sum. The source equality follows by L2 convergence of the LP input partial sums and continuity of the fixed multiplier on L1.

For |p-j|<=d, the L2 bilinear bound with the separated estimate gives

    ||B_pj(N_p^(sep),h_j)||bank
          <= C c0 lambda^4 sum_(|r-p|<=C) a_r a_j.

Multiply by (lambda_p/K0)^alpha and sum over p,j. Finite neighbor counts, comparable weights and 2 a_r a_j<=a_r^2+a_j^2 give at most

    C_s c0 lambda^4 K0^(-alpha) sum_r lambda_r^alpha a_r^2.

For the comparable source use instead the L1 x L-infinity estimate, and ||h_j||inf<=C c0 nu lambda_j. This gives

    ||B_pj(N_p^(comp),h_j)||bank
          <= C c0 lambda^4 sum_(r>=p-C) sum_(|l-r|<=C) a_r a_l.

Multiply by the same weight and sum in p,j. The partner count in j is bounded. Interchanging nonnegative sums and using

    sum_(p<=r+C) lambda_p^alpha
           <= C_alpha lambda_r^alpha,
    C_alpha <= C 2^(C alpha)/(1-2^(-alpha)),

then the finite neighbor inequality for r,l gives the same weighted bound with C_s finite for alpha>0. The exchanged renewal contribution is identical by the exchanged norm estimate. For any nonzero pair of h shells lambda_p>=c_LP K0, so (lambda_p/K0)^alpha>=c_LP^alpha; discarding the extra weight costs only a fixed factor. Plancherel proves (1).

This controls absolute cubic renewal, not just its signed contribution to a scalar energy identity. The proof is conditional on every shell of the fixed tail being strict-high almost everywhere on I. It neither uses sign cancellation nor assumes the nonlinear force is negligible at every point.

## 3. Positive stock evolves with viscous absorption

The weak high-pass equation implies the exact weighted energy identity

    E_s(b)-E_s(a)+integral_I D_s dt
          = integral_I (T_s+I_s) dt,                          (2)

where

    T_s= integral (h tensor h):grad[ H |D|^(-2s) h ] dx,
    I_s= integral (v tensor v+v tensor h+h tensor v):
                     grad[ H |D|^(-2s) h ] dx.

The Leray projection disappears from the test because H |D|^(-2s)h is solenoidal. The sign convention is (a tensor b)_ij=a_i b_j and gradient indexed partial_j of component i. The self-adjoint H in the test is required; dropping it would test a different evolution. I_s is a signed complementary replenishment, not an assumed nonnegative input or a bound for the near-active stress on the bank.

For T_s the same two triad cases yield

    |T_s| <= C_s c0 D_s.                                      (3)

Here are the details. Decompose the test into grad H |D|^(-2s) h_p. This has L2 norm <=C_s lambda_p^(1-2s) a_p, and L-infinity norm <=C_s lambda_p^(1-2s)||h_p||inf<=C_s c0 nu lambda_p^alpha. The multiplier bounds use smooth annular extensions and uniform rescaled kernel norms; the H transition affects only comparable scales. For separated tensor inputs the larger input r is comparable to p. The lower L-infinity sum is <=C c0 nu lambda_p, and the other input is tested in L2 against the L2 norm of the differentiated test. This bounds the total by

    C_s c0 nu sum_p lambda_p^alpha a_p sum_(|r-p|<=C) a_r.

For comparable tensor inputs with r>=p-C use L1 products of the two L2 norms against the L-infinity test bound. Sum in p using the same geometric alpha>0 sum as in Section 2. Both estimates are <=C_s c0 nu sum_p lambda_p^alpha a_p^2, proving (3).

Weak justification for (2): first insert a fixed smooth upper-frequency cutoff S_L, equal to one below L and zero above 2L, into the high-pass equation and test it in the weighted L2 norm of S_L h. This fixed band field is absolutely continuous in L2 by the weak equation, since its Laplacian and projected nonlinear source from u tensor u in L1 are bounded in L2 for each L; its lower support avoids zero. The weighted test on the full tensor is grad H |D|^(-2s) S_L^2 h. The bounds just proved hold uniformly for that test, since S_L^2 on each shell has uniform rescaled multiplier bounds and unchanged support. At a.e. time the absolute triadic majorants are finite and summable, and the tests converge on every fixed shell. Dominated convergence in the triadic sums and time passes the self-transfer, using D_s in L1. For mixed terms, v is in L-infinity_t L2 intersect L-infinity_t L-infinity at fixed K0 by energy and Bernstein. Hence each mixed tensor is bounded in L2 on I, and the differentiated high-pass weighted test converges in L2_t L2 by Plancherel and h in L2_t H1. The viscous integrals converge by dominated convergence. The weighted endpoint energy converges at each weakly continuous L2 representative by Plancherel; in fact its upper tails are uniformly bounded by C L^(-2s) sup ||u||2^2. Passing the finite-cutoff identities gives (2) at all endpoints and an AC E_s on I. No strong energy equality for the full Leray solution, no uniform H1, no differentiated selector and no prior critical integrability are assumed.

Choose the strict-high threshold sufficiently small that eta_s=C_s c0<1, where C_s can be taken as a single bound for (1),(3) and the fixed support constants. For example fix s=1/2 and require eta_s<=1/2. If the campaign's fixed c0 has not been quantitatively checked against C_s, the absorption is conditional on this explicit inequality, not asserted at an arbitrary threshold. Changing the threshold changes the selector and is not inferred to preserve A2. Then

    E_s(b)+(1-eta_s) integral_I D_s dt
         <= E_s(a)+integral_I I_s dt.

Equivalently the bank-scaled replenishment I_s^bank=lambda^4 I_s/(nu K0^alpha) satisfies

    P_s(b)+(1-eta_s) integral_I L_s dt
         <= P_s(a)+integral_I I_s^bank dt.                     (4)

Combining with (1),

    integral_I sum_(p,j) (||B_pj(N_p^h,h_j)||bank
                            +||B_pj(h_p,N_j^h)||bank) dt
       <= eta_s/(1-eta_s) [
          P_s(a)-P_s(b)+integral_I I_s^bank dt].               (5)

The bracket is nonnegative by (4). One can replace the signed replenishment by its positive part to obtain a looser positive-resource bound. This is an actual positive stock ledger: purely internal renewal consumes no separate unlimited allowance, and it can be paid from net stock expenditure and complementary replenishment. It is not an estimate by a fraction of the absolute or signed actual F_h, which can be small by geometric cancellation.

## 4. Relation to the signed stock, and what is still open

The actual heat-resolvent stock obeys

    ||B_h||bank <= C lambda^4/nu sum_(p,j) K^(-2) a_p a_j
                <= C P_s,

since K>=c K0 and K^(-2)<=C K0^(-alpha) K^(-2s), by finite neighbor count and Plancherel. The force itself satisfies

    ||F_h||bank <= C lambda^4 ||h||2^2 <= C L_s

by the output L1-to-sup derivative kernel and lower support of h. Thus the positive ledger majorizes both signed endpoint stock and absolute pair expenditure. Its initial stock is bounded by C lambda^4 E^2/(nu K0^2), E=sup_I||u||2, not a scale-uniform bound relative to A0=nu lambda R. Its dissipation estimate is distinct from a global physical energy bound; normalization does not remove the lambda^4/K0^alpha factor.

For fixed s<1 all estimates are uniform in the number of high shells and the terminal frequency. At s=1 the exponent alpha vanishes; the comparable-input estimate would have to sum a constant over the output indices p up to r+C. In a finite band with N eligible shell indices this argument gives an O(N) factor; for an infinite tail there is no uniform geometric bound. This is an obstruction to this absolute summation proof at the exact inverse-square endpoint, not a proof that the endpoint inequality is false. Likewise C_s grows in the presented proof as s approaches one. The softened positive stock does not magically eliminate this gap.

The fixed-tail hypothesis K0>=C_LP Lambda(t) a.e. on I is not implied by a finite A2 integral on every episode. No splitting by arbitrary measurable strict-high time sets without stock boundary terms is allowed. Mixed J_p contains below-tail advection as well as genuine complementary replenishment; I_s measures signed energy input to h, not the absolute mixed pair force. Neither W_J, I_s^bank uniformly across selected scales, nor the remaining near-active stress is bounded by common A2/Leray budgets here. L5-56 coarse transport removal and its adaptive strain budget are compatible with splitting these terms further, but do not supply the missing mixed estimate. We have not proved that full coherence cannot regenerate rapidly or that selection and packing of such intervals is available.

Next: examine complementary input I_s and W_J modulo transport, with exact fixed-tail boundary terms. In particular seek a signed transfer cancellation across *adjacent* scale stocks, so that replenishment of one tail is charged as expenditure from another without double counting, while respecting the factor lambda^4/K0^alpha and the endpoint s=1 issue. Establish a uniform selected-interval estimate or a precise obstruction. No A2 closure, independent certification or reopening of L3/L4; L5 active, MATHCERT interface-only, blind cohort untouched.

Candidate disposition:
STRICT_HIGH_PURE_CUBIC_RENEWAL_ABSORBED_BY_SOFTENED_POSITIVE_STOCK_DISSIPATION__FIXED_TAIL_AND_THRESHOLD_CONDITIONAL__EXACT_INVERSE_SQUARE_SUMMATION_AND_COMPLEMENTARY_REPLENISHMENT_OPEN.
