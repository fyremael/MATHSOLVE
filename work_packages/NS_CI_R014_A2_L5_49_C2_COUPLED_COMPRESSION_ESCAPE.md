# NS-CI-R014-A2-L5-49 — Coupled characteristic compression realizes moment escape

## Scope

Tracker MATHSOLVE#59. Protected mathematical predecessor L5-48 merge 32c1176aeb990babcac0e00af2439e4948d235f6, proof blob 9450ec1a5ed19c1181b18bd53621b424b537cdc4; L5-46 blob 475b79cac741fdefabc6f946882e4effac550f3d. Integration base 178a5ed6563b04157c914e0a2acab53c80f06c56. This is conditional internal research at the L5-35 scalar normal-form interface, not a selected whole-space NSE realization, an A2 counterexample or certification.

## 1. Exact smooth circle-frame construction

Use unnormalized circle length 2pi, S=4 and 0<epsilon<=1/2. Choose a smooth periodic real k(Z) such that k'(Z)>=-1 everywhere, k'=-1 on a fixed closed arc I of positive length centered at Z=0 with cos Z>=1/2 on I. Such k exists: take a smooth periodic bump 0<=f<=1 equal to 1 on I, with mean a strictly between 0 and 1; let k'=(a-f)/(1-a), which has zero mean and minimum -1, and integrate periodically. Fix k once for the family.

Let L(s)=min(1,max(0,2-s)) on R and let L_e be its convolution with a nonnegative smooth unit-integral kernel supported in [-delta,delta], delta=epsilon^2/4. Set

    j(s)=epsilon^2+(1-epsilon^2)L_e(s),
    chi(s,Z)=Z+(1-j(s))k(Z),
    J=1+(1-j(s))k'(Z).

Then j in [epsilon^2,1], |j'|<=1, j=1 for s<=1-delta and j=epsilon^2 for s>=2+delta. In particular J>=j>0, J=j on I, and J<=1+||k'||_infty. The degree-one lift chi defines a smooth orientation-preserving circle diffeomorphism with chi(0,Z)=Z. Set

    v(s,Y)=-j'(s) k(chi(s,.)^(-1)(Y)).

Thus chi_s=v o chi exactly, ||v||_infty<=||k||_infty independent of epsilon. No uniform derivative or finite Fourier-degree bound on v is asserted.

Choose nonnegative smooth eta supported in (0,1/2), integral eta=1, and set G(s,Y)=epsilon eta(s) sin Y. While eta is supported, chi=id. Consequently the accumulated phase is exactly

    F(s,Z)=epsilon sin Z integral_0^s eta(t)dt,
    H=F_Z=epsilon cos Z integral_0^s eta(t)dt.

In particular |H|<=epsilon, H=epsilon cos Z after s=1/2. The source satisfies ||G_Y||_infty<=epsilon||eta||_infty, and F is uniformly smooth in Z. Set xi=H/J, R=exp(-2 integral_0^s xi(t,Z)^2 dt), rho=JR. All L5-35 characteristic and amplitude identities, including J_s=alpha J and H_s=Jg, hold exactly with alpha=v_Y o chi and g=G_Y o chi. R(0)=1, H(0)=0, 0<R<=1. M0(s)=integral JR<=integral J=2pi.

## 2. Damping survival until compression ends

Let s_*=2+delta. For s<=1-delta, J=1 and |xi|<=epsilon. For 1-delta<=s<=2-delta, monotonicity of L gives L_e(s)>=2-s-delta (in [0,1]), hence

    integral_(1-delta)^(2-delta) xi^2 ds
    <= integral_0^1 epsilon^2/[epsilon^2+(1-epsilon^2)z]^2 dz
    =1.

For 2-delta<=s<=s_*, xi^2<=epsilon^(-2) and interval length 2delta=epsilon^2/2, so contribution <=1/2. Thus integral_0^s_* xi^2<=epsilon^2+1+1/2<=2. For s in [s_*,s_*+epsilon^2], the additional contribution <=1. This interval lies inside [0,4]. Hence uniformly in labels on this interval R>=exp(-6).

On I during this plateau, J=epsilon^2, |H|>=epsilon/2, |xi|>=1/(2epsilon), so

    rho |xi|^4 >= exp(-6)/(16 epsilon^2),
    rho |xi|^6 >= exp(-6)/(64 epsilon^4).

Integrating over the plateau of length epsilon^2 and I gives

    D4>=|I| exp(-6)/16>0,
    D6>=|I| exp(-6)/(64 epsilon^2)->infinity.

The L5-48 envelope V=sup_s J^(-3)|H|^4 is >=1/(16epsilon^2) on I; thus integral R0 V diverges. These are equation-realized moment identities at the scalar characteristic interface, not freely assigned measures.

## 3. Uniform D4 upper bound, vanishing D2 and fixed-annulus mass

Since 2rho xi^4=-(J xi^2) R_s and sup_s J xi^2=sup_s H^2/J<=1, integration against -dR gives D4<=pi. Thus D4 is bounded above and bounded away from zero independently of epsilon.

For D2 split the spacetime label cylinder into J>epsilon and J<=epsilon. On the first set, rho xi^2=R H^2/J<=epsilon. On the second, 2rho xi^2=-J R_s<=epsilon(-R_s). Nonnegativity and monotonicity of R give

    D2 <= 2pi S epsilon + pi epsilon ->0.

For the limiting phase-space frequency measure at any time, define mu_s as the pushforward of rho(s,Z)dZ by xi(s,Z). For every a>0, |xi|>=a implies J<=epsilon/a. Consequently

    mu_s({|xi|>=a}) <= 2pi epsilon/a

uniformly in s, including every fixed annulus a<=|xi|<=b. The positive D4 therefore coexists with vanishing fixed-annulus mass despite exact damping and bounded drift amplitude and phase source. The higher frequency tail is not uniformly tight in the fourth moment. No uniform bound on the spatial derivatives of the frame or its inverse is asserted.

## 4. Conditional finite-h normal-form consequence

For each fixed epsilon, the smooth coefficients and frame satisfy the spatial smoothness and positive-J hypotheses of the protected L5-35 theorem with epsilon-dependent constants. Consider its scalar PDE with v_h=v, G_h=G, initial Phi_h=1, residual zero (equivalently theta_h=h and B_h=v in its notation). The frame and accumulated phase are independent of h. By the protected fixed-frame second/fourth moment convergence, for each epsilon one may choose h_epsilon->0 sufficiently small that the integrated second and fourth scaled Fourier moments differ from D2,D4 by at most epsilon. For the second-moment bound use Markov in spacetime:

    integral_0^S sum_{a<=|h_epsilon n|<=b} |c_n(s)|^2 ds
       <= a^(-2) integral_0^S h_epsilon^2 sum_n n^2 |c_n(s)|^2 ds
       <= a^(-2)(D2+epsilon) ->0.

Here Parseval normalization is the one in the protected moment contract (or consistent fixed 2pi factors if normalized Fourier coefficients are used). This is a diagonal scalar normal-form consequence, not a uniform semiclassical transfer theorem for variable degenerating frames. In particular it is not a physical LP/selector-charge counterexample: escaping frequencies may still produce a charge through another scale, and the model has not been extracted from selected NSE. No uniform fixed-band positive mass on a positive-measure time set follows from D4 alone even for these scalar PDEs.

## 5. Frontier

The exact construction closes the proposed implication from bounded drift amplitude, bounded phase source, upper mass and positive D4 to uniform L5-48 envelope or fixed critical-band mass at the coupled scalar interface. It upgrades the L5-45 abstract moment separator to a smooth characteristic mechanism. A stronger selected whole-space PDE theorem may rule out the compression or charge the escaping scales; neither follows here. Do not try to infer no selector charge from no fixed-band mass. A productive successor must resolve actual selected packet extraction/geometry, or obtain a variable-scale physical charge from escaped spectral moments with uniform time and amplitude accounting. Competing L5-44 channels, selection/packing, actual LP transfer and A2 remain open. L5 active, L3/L4 closed, MATHCERT interface-only; blind assignments #424/#425 untouched.

Candidate disposition:
COUPLED_SMOOTH_COMPRESSION_REALIZES_D4_ESCAPE__BOUNDED_DRIFT_AND_SOURCE_INSUFFICIENT__VARIABLE_SCALE_CHARGE_OR_SELECTED_GEOMETRY_OPEN.
