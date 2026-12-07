# NS-CI-R014-A2-L5-60 — Quartic visibility beyond the pair and triad stocks

## Scope

Tracker MATHSOLVE#59; predecessor L5-59 merge 406751c83ed1b0141f567be008faac0631580f48, blob 460b14dc364a72fc5806304540158a0cb53d53bf; integration base 0a195e3c2bf4a500bd5ffc6bdb0a260f79a35191. Actual unforced whole-space smooth finite-energy initial data and a local classical solution. Show that the positive heat-future pair stock and the pure cubic renewal profile of L5-59 both vanish initially, while the pure quartic source is nonzero, and the actual observed force acquires a nonzero second-order coefficient in a specified Fourier neighborhood. This is a separator for pair-plus-triad visibility stocks, not a theorem against every finite-order resource, a global regularity result, or certification.

## 1. The next renewal observable

Keep the fixed remote high pass H=1-S_K0, h=Hu, v=u-h, the L5-53 bank T(t) and L5-59 heat profile G(t,sigma;h). Denote the pure quadratic high-tail vector field by N(h)=-H P div(h tensor h). Regard G as quadratic in h at fixed t,sigma. Define the cubic and quartic functionals

    C(t,sigma;h)=D_h G(t,sigma;h)[N(h)],
    Q(t,sigma;h)=D_h C(t,sigma;h)[N(h)].

Here D_h is the polynomial directional derivative, not the frequency operator. C is exactly L5-59's pure renewal R_self. Q includes both changes of the existing pair and changes of the internal nonlinear source. In particular if A(t,sigma;a,b) is the symmetric bilinear map with G=A(h,h), then

    C=2 A(N(h),h),
    Q=2 A(N(h),N(h))+2 A(D N(h)[N(h)],h).

The derivative of N is the sum of its two tensor orderings, with the original H and P retained. On smooth data these expressions are well defined also at sigma=0. Define the triad stock S_3(t)=int_0^infinity ||C(t,sigma;h(t))||_bank d sigma; S_2 is L5-59's observable stock. On a local smooth interval they are finite and continuous, by continuity in sufficiently high Sobolev norms, high support of both h and N, and exponential auxiliary heat decay relative to the compact output. The same is true of int||Q||d sigma there. No general Leray bound for Q is asserted. These stocks measure current pure renewal, not all conceivable triad correlations. In fact the fixture below is invisible to any multilinear observation of degree two or three supported on total Fourier frequency in the bank, even with independent heat times on the leaves or intermediate products. This follows from exact support, not a sign cancellation.

## 2. Four carriers with no visible pair or triple

Work first at output frequency one. Let K be a large positive parameter, q=e3, and take

    k1=(K,0,0),        a1=(0,1,0)
    k2=(0,K,0),        a2=(0,0,1)
    k3=(2K,3K,0),      a3=(3,-2,0)
    k4=(-3K,-4K,1),    a4=(4,-3,0).

Every k_i dot a_i=0 and their sum is q. A signed sum of at most four carriers has horizontal component K*(n1+2n3-3n4,n2+3n3-4n4) for its net signed counts n_i. If this vanishes, n1=3n4-2n3 and n2=4n4-3n3. For |n|_1<=4 the only possibilities are n=0 and n=+/-(1,1,1,1). To verify: if n4=0 then |n|_1=6|n3|; if n4>=1 and n3<=0 the sum is at least 8 n4; if n3>=1 then n4+n3<=4, and direct substitution for the six positive pairs (1,1),(1,2),(1,3),(2,1),(2,2),(3,1) leaves only (1,1) with |n|_1<=4. The negative case follows by sign reversal. In particular the only vanishing horizontal sums for two inputs are opposite identical carriers, giving zero; none for three. All other such sums have horizontal magnitude >=K. The only four-input sums near q are the permutations of the four positive carriers. Every nonempty proper subset of the four positive carriers has horizontal magnitude >=K. Choose K sufficiently large compared to the remote cutoff so that H=1 on these intermediate sums as well as the original carriers.

## 3. Exact incompressible quartic coefficient

For a subset S of {1,2,3,4} let k_S=sum_{i in S}k_i. Define real vectors v_S by

    v_{i}=a_i,
    v_S=1/(|S|-1) P_{k_S} sum_{A disjoint-union B=S; A,B nonempty}
                                      (v_A dot k_B) v_B.        (1)

The partitions in the sum are ordered. The proper-subset wavevectors never vanish. Formula (1) follows directly by matching Taylor coefficients for the quadratic vector field -P[(h dot grad)h]: the coefficient with those distinct leaves in the order |S|-1 Taylor term is (-i)^(|S|-1) v_S. For proper subsets this also holds for the pure high-pass vector field because H=1. For the full set the formula defines an output coefficient with the final projector P_q but without the final H; the observed force is not itself high-pass filtered. The t^2 coefficient of that force is 3 i v_{1234}, so its second derivative is 6 i v_{1234}. This is an algebraic evaluation at central carrier frequencies, not an infinite-energy solution. Linear heat terms cannot create the four-leaf coefficient at that derivative order.

Direct multiplication using P_k=I-kk^T/|k|^2 gives

    (v_1234)_1 =
       K^2 (153504 K^8 + 189392 K^6 + 70782 K^4 + 6817 K^2 + 189)
       / [6 (2 K^2+1)(13 K^2+1)(18 K^2+1)(20 K^2+1)] > 0.      (2)

The following standalone symbolic replay computes (1) and checks (2), including all ordered partitions. It is not a numerical simulation of a solution.

    import sympy as s
    from itertools import combinations
    K=s.symbols("K", positive=True)
    k=list(map(s.Matrix, [(K,0,0),(0,K,0),(2*K,3*K,0),(-3*K,-4*K,1)]))
    a=list(map(s.Matrix, [(0,1,0),(0,0,1),(3,-2,0),(4,-3,0)]))
    def ks(S):
        return sum((k[i] for i in S), s.zeros(3,1))
    V={(i,):a[i] for i in range(4)}
    for n in (2,3,4):
        for S in combinations(range(4),n):
            w=s.zeros(3,1)
            for j in range(1,n):
                for A in combinations(S,j):
                    B=tuple(i for i in S if i not in A)
                    w+=V[A].dot(ks(B))*V[B]
            x=ks(S)
            V[S]=((w-x*x.dot(w)/x.dot(x))/(n-1)).applyfunc(s.factor)
    expected=K**2*(153504*K**8+189392*K**6+70782*K**4+6817*K**2+189)/(6*(2*K**2+1)*(13*K**2+1)*(18*K**2+1)*(20*K**2+1))
    assert s.factor(V[(0,1,2,3)][0]-expected)==0
    print(V[(0,1,2,3)][0].subs(K,64))

Expected exact output: 355484692000351397888/31747527446606811. The symbolic coefficient was evaluated with SymPy in the authoring runtime; no independent replay is claimed.

## 4. Actual smooth strictly subthreshold data

Fix physical output frequency lambda>=4 and viscosity nu>0. Scale the carrier wavevectors in Section 2 by lambda, leaving polarizations unchanged, so their sum is q_lambda=lambda e3. The quartic coefficient of the force second derivative scales by lambda^3 (three quadratic derivative symbols); its first component remains nonzero. Fix R sufficiently large for bank activation. Add a real solenoidal Schwartz low packet with Fourier support in narrow caps about +/-lambda e1, normalized to observed maximum A0=nu R lambda as in L5-58/59. Take K0=L lambda with L large enough for the remote support and strict-high separation from the selector; then choose dimensionless K sufficiently large relative to L. Around each signed high carrier put the same nonnegative even smooth Fourier bump of radius delta, multiplied by gamma P_xi a_i. Their sum z is real, Schwartz, solenoidal and finite energy. Choose delta sufficiently small relative to lambda and all fixed support gaps. The observed bank sees only the low packet, the high pass removes the low packet and preserves z, and gamma>0 may be chosen arbitrarily small to put every high shell below half its viscous threshold. All other shells above a fixed multiple of lambda vanish; hence the initial selector is bounded by C lambda independent of K, and activation gives its comparable lower bound. Take L larger than the requisite LP constants times this upper-bound constant.

By the carrier support separation, every pair or triple sum of the high caps misses the bank, except opposite pairs near zero which also miss it. Heat factors do not enlarge support, nor do pressure projection, high pass, or any intermediate convolution beyond the sum of supports. Thus at t=0,

    G(0,sigma)=C(0,sigma)=0 for all sigma>=0,
    S_2(0)=S_3(0)=0.

On the neighborhood of q_lambda, the quartic symmetrized symbol for Q(0,0) has first component equal at the central carriers to 6 i gamma^4 lambda^3 (v_1234)_1, up to positive Fourier normalization constants. All relevant proper-subset frequencies are remote and away from zero. By continuity, shrink delta so that the imaginary part of the symmetrized first component stays strictly positive there. Convolution of the four nonnegative bumps is positive near q_lambda. No other signed quadruples contribute there. The label r=1,n=e3 has positive multiplier near q_lambda, so Q(0,0) is nonzero in X. By continuity in auxiliary heat time,

    int_0^infinity ||Q(0,sigma)||_bank d sigma >0.

In particular the pure quartic renewal cannot be bounded by a finite constant times S_2+S_3 (nor by current pair and cubic force norms), even with the threshold arbitrarily small. Continuity of these quantities on a local smooth interval also rules out a finite such pointwise bound on an a.e. positive-time interval: the left side has a positive lower bound for small t, while the proposed right side tends to zero.

For actual evolution use the smooth finite-energy initial datum u_low+z. Local classical existence and high Sobolev continuity preserve the strict-high margins on a positive interval, with no uniform lifetime asserted. The projected force F_h=G(t,0) is twice differentiable in the bank norm near zero, by classical regularity from smooth data. We isolate a fixed smooth Fourier subprojection near q_lambda. The initial F_h and its first derivative vanish under this projection: all terms have at most three high/low leaves, and no such sum reaches q_lambda. To check mixed terms, if the number of high leaves is at most three, a nonzero high horizontal sum has magnitude >=K lambda and cannot be cancelled by at most four low leaves. A zero high horizontal sum for at most three high leaves has all net counts zero, hence no vertical carrier component. Remaining low carriers lie along e1, not e3; choose cap widths small enough to separate these sums from q_lambda. The same argument excludes all mixed four-leaf terms in the second derivative near q_lambda. Four pure high leaves can reach it only by taking each positive carrier once. Intermediate proper subsets are all remote, so any complementary high-pass split at those intermediate frequencies vanishes. Linear and explicit compensation derivatives at this order have fewer than four leaves and cannot contribute there. The surviving coefficient is precisely the pure quartic symbol (2). Thus the projected actual F_h(t) has a nonzero order-t^2 Taylor coefficient, and the observed pair stock becomes positive for small positive t. We do not claim that the entire force has zero first derivative: mixed contributions may occur at other observed frequencies.

## 5. Frontier and limitations

L5-59's pair-only observable stock is not closed; adding the pure cubic renewal stock also fails to close its own pure quartic source. The argument is stronger than merely finding a four-vector sum: pressure projection, all ordered binary interaction trees, signed carrier uniqueness, strict-high activation, and actual smooth finite-energy evolution are included. The result does not disprove every degree-three resource (a stock may include latent correlations with outputs outside the bank), does not establish failure of every finite hierarchy, and does not imply a half-crossing or repeated regeneration along one trajectory. There is no common scale-uniform quartic budget proved here.

Next scientific decision: avoid indefinite order-by-order bookkeeping unless a structural closure is available. Investigate a full nonlinear future observation functional or a generating-function hierarchy under a quantitatively small strict-high condition, with explicit convergence and a scale-uniform source/stock estimate. A potential route is to seek a contractive self-tail evolution in a norm that controls hidden correlations without the global-energy overcount of L5-58; strict-high shell amplitude alone is not assumed to give that contractivity. Alternatively prove a structural all-orders obstruction with actual projected coefficients rather than extrapolating this example. Mixed renewal, moving cutoffs, transport, cross-bank stock packing and A2 remain open. No certification; L5 active, L3/L4 closed, MATHCERT interface-only, blind cohort untouched.

Disposition:
PAIR_AND_PURE_TRIAD_OBSERVABLE_STOCKS_VANISH_WITH_NONZERO_QUARTIC_RENEWAL__ACTUAL_PROJECTED_SECOND_ORDER_VISIBILITY__FINITE_GENERAL_CLOSURE_AND_COMMON_BUDGET_OPEN.
