# YM-D003 GAP-04/05 — overlapping three-time Wilson patch and trace midpoint leakage

| Field | Result |
|---|---|
| Status | Exact conditional Wilson ladder law, exact overlap elimination, rigorous fixed-patch weak-coupling limit and nonzero gauge-invariant midpoint covariance |
| Conditional on | Fundamental SU(2) Wilson action, periodic four-dimensional lattice side >=4, six interior parallel spatial links, exterior links fixed to identity, three consecutive microscopic time layers |
| Strongest supported claim | For the same gauge-invariant loop trace at past, midpoint and future, conditional midpoint covariance divided by endpoint variance tends to a strictly positive explicit constant. Overlapping decimation cannot be assumed to give vanishing relative leakage solely as beta increases. |
| Not claimed | Typicality of the fixed exterior, the stationary ground-state coarse law, a lower bound on physical-time leakage, uniform coercivity, failure of all blocking maps, mass gap, novelty or certification |
| Support route | Exact finite source restriction, classical dominated Laplace limit and rational covariance algebra |
| Foundation | SU(2) normalized Haar on S^3, positive quadratic forms, Gaussian conditional moments |
| Certification | Native provisional research; no independent certification |
| First executable step | Obtain an energy-weighted bound after averaging actual retained boundaries, with block side and time length growing in lattice units; test a relative Schur complement estimate, not a microscopic vanishing-coupling assumption. |

Derivation base 50f015f9efb54e75867c83ba8cc1a15de4fcc305. Consumes protected PR 1458 (5cf43ab6fb573baa000b976ee1260b8d8a00d3f0) and PR 1455. Exact external source reopened: [PublicWilson.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean), definitions plaquette, wilsonEnergy, wilsonLaw, mesh. Fundamental representation chart as in PR 1458; full selected-family/phase correspondence remains GAP-03. No controller or certification change.

## 1. Exact overlapping patch

Coordinates (t,x,y,z) on the periodic side-l lattice, l>=4. Retain six links directed in positive x, at starting vertices (t,0,j,0), t=-1,0,1, j=0,1. Write U_t for j=0 and V_t for j=1. Fix every exterior link to identity, interpreted as evaluating the continuous positive conditional density given all other links, not conditioning on a positive-probability event. Every variable link has six incident plaquettes. At each time the two parallel links share one xy plaquette; successive times in each column share one tx plaquette. All seven shared plaquettes are distinct; no plaquette contains more than two variable links. The remaining incident plaquettes have just one variable link. For l=4 the exterior time layer wraps, but remains fixed and no additional shared plaquette occurs.

Identify SU(2) with unit quaternions q_i in S^3, ordered (U_-,V_-,U_0,V_0,U_+,V_+). Let E be the seven ladder edges and d_i their degree (2,2,3,3,2,2), a_i=6-d_i>=3. At the fixed boundary, the exact Wilson conditional action up to a constant is
$$
H(q)=\sum_i a_i(1-q_{i,0})+\sum_{ij\in E}(1-q_i\cdot q_j).
$$
The conditional density is proportional to exp(-beta H) product normalized Haar. This is not the whole Wilson measure. Choose at each time for each variable link a nonshared spatial plaquette, e.g. one in the xz plane. Its normalized real trace is q_{i,0} in this chart, hence the observable is a genuine gauge-invariant loop trace before fixing the exterior. Reflection t->-t preserves the boundary and action. Past and future are conditionally independent given the two full midpoint links. For the retained midpoint statistic use C_beta=2 beta(1-U_{0,0}); the same trace is observed at all three times on U. The complementary V loop supplies a diagnostic but is not in this coarse map.

Actual overlap integration: at any interior layer let exterior staples for the two eliminated links sum to S,T (five for each, excluding their shared plaquette). In a general retained chart their shared plaquette is u(U A V^-1 B^-1) with A,B retained unit quaternions; replace V by B V A^-1 so this becomes U dot V and rotate its staple sum accordingly. Then the exact factor, up to the constant exp(-11 beta), is
$$
\int dV\,e^{\beta V\cdot T}Z(\beta|S+V|),
\qquad Z(t)=2I_1(t)/t.
$$
The constant counts five exclusive plaquettes per variable and one shared. The retained plaquette holonomies rotate covariantly; there is no product Z(beta|S|)Z(beta|T|) representation for arbitrary S,T. For example the mixed derivative of its log at S=T=0 equals beta^2 A(beta) I/4, A=Z'/Z: rotational invariance gives uniform marginals, E[V|U]=A(beta)U and E[UV^T]=A(beta)I/4. This identifies an explicit overlap-induced term. It is not dropped by decimating the remaining links. For the ladder, direct conditional integration of the two endpoint layers gives the product of two such factors depending on the midpoint and fixed boundary; integrating midpoint observables gives the three-time law with no approximated interactions.

## 2. Rigorous weak-coupling limit of this finite patch

Use geodesic coordinates x_i in the tangent R^3 with |x_i|<pi sqrt(beta) and
$$
q_i=(\cos(|x_i|/\sqrt\beta),\ \sin(|x_i|/\sqrt\beta)x_i/|x_i|).
$$
Interpret at zero continuously. The exceptional antipode is Haar-null. After scaling, Haar is a constant times beta^-3/2 times (sin(r/sqrt(beta))/(r/sqrt(beta)))^2 dx_i. The factor is <=1 and tends to 1 on compacts. The anchor terms and 1-cos(theta)>=2 theta^2/pi^2 on [0,pi] give beta H >= (6/pi^2) sum_i |x_i|^2. The nonnegative shared plaquette terms do not weaken this bound. Taylor expansion on compact sets yields
$$
\beta H\longrightarrow \tfrac12\sum_i a_i|x_i|^2+
\tfrac12\sum_{ij\in E}|x_i-x_j|^2
=\tfrac12\sum_{i,j}L_{ij}x_i\cdot x_j,
$$
where L=6I-adjacency(E)>0. Row sums of absolute off-diagonal entries are <=3, so L>=3I. Dominated convergence gives normalized joint density convergence in L1 and all fixed polynomial moments. The three color components are independent centered Gaussians each of precision L. This is a proved local asymptotic of the exact finite Wilson conditional measure, not an assumed Gaussian law for the full lattice. The loop variables W_i=2 beta(1-q_{i,0}) tend to |x_i|^2, and 0<=W_i<=|x_i|^2 gives moment convergence.

Conditional prediction also converges in the sense needed for leakage. C_beta is strictly increasing in r=|x_U0| on its chart, so its sigma algebra equals that of r. Disintegrate x_U0=r n on the sphere. For every fixed r, the conditional numerator of E[W_U+|r] and denominator are integrals in the remaining variables and n; the common radial factor r^2 cancels. The Gaussian domination above gives uniform convergence on each compact radial interval (compact Taylor convergence plus uniformly integrable tails), with continuous strictly positive limiting denominator. The endpoint conditional predictors therefore converge uniformly on compact intervals. For the integrated squared predictor, Jensen gives E[|E[W_U+|r]|^2 1_{r>R}]<=E[W_U+^2 1_{r>R}], uniformly tending to zero by Gaussian domination and bounded normalization. The same applies to V. Thus all products of the conditional predictions converge after radial integration. This step is needed; ordinary weak convergence of the joint law alone would not imply convergence of conditional covariance.

## 3. Exact limiting midpoint covariance

Write X=x_U0, Y=x_V0. Conditional on (X,Y), the endpoint pairs are independent, identical Gaussians with mean R(X,Y) and per-color covariance
$$
R=\frac1{35}\begin{pmatrix}6&1\\1&6\end{pmatrix}.
$$
Their midpoint per-color covariance after both endpoint integrations is
$$
M=\left[\begin{pmatrix}6&-1\\-1&6\end{pmatrix}-2R\right]^{-1}
=\frac1{1081}\begin{pmatrix}198&37\\37&198\end{pmatrix}.
$$
Let m=M_11=198/1081, c=37/198, v=35/198. Then Y|X=cX+xi, with xi independent centered Gaussian covariance v I_3. For the U endpoint, its conditional squared-norm mean given X,Y is 3R_11+|aX+bY|^2, a=6/35, b=1/35. Given X this has variance
$$
4 b^2(a+bc)^2v|X|^2+6b^4v^2 .
$$
The expectation of the predictor given X depends only on |X|^2, so conditioning on that squared norm instead of X does not add any variance of its mean. Averaging gives the exact matched-loop residual
$$
D_{UU}=12b^2(a+bc)^2vm+6b^4v^2
=\frac{86831}{8652486150}>0.
$$
For the V endpoint replace (a,b) by (1/35,6/35), yielding D_VV=32664/160231225. The reflection conditional covariance formula is exact at finite beta: conditional on both midpoint links, past and future endpoint pairs are independent with identical laws. Thus their expected conditional covariance given C_beta is the covariance of the full midpoint predictors after subtracting their conditional means given C_beta. By section 2 it tends to the Gaussian value just calculated.

For clarity, the entire two-probe residual form can also be computed using C=L^-1 and Wick's identity Cov(|x_i|^2,|x_j|^2)=6 C_ij^2:
$$
D_{ij}=6\left(C_{i,4+j}^2-\frac{C_{i,2}^2 C_{4+j,2}^2}{C_{2,2}^2}\right),\quad i,j=0,1
$$
with zero-based indexing. It equals the symmetric matrix with diagonal values above and off-diagonal 11962/480693675. Its determinant is 8/5608092875>0. This two-probe test conditions only on U midpoint; V is not part of the matched coarse observable algebra. Adding V to the midpoint changes the diagnostic and must not use this same residual matrix.

The endpoint per-color variance is C_44=C_55=6708/37835. Thus Var(W_U+) tends to 6(6708/37835)^2 and the matched trace conditional covariance divided by that variance tends to
$$
\frac{93864311}{1764072737856}\approx 0.00005320886661 .
$$
The complementary trace ratio is 1471241/1361167236, approximately 0.001080867186. Centering the loop variables has no effect on covariance. Scaling by 2 beta cancels in the ratio, so the same normalized statement holds for raw normalized real traces. This is a strictly positive weak-coupling residual for a true gauge-invariant matched observable on this conditional patch, not a claim that it is large enough to defeat a particular Schur budget. In particular it does not refute a finite small constant independent of beta. This fixed patch spans just two lattice time steps; physical time vanishes on the continuum trajectory, and the exterior is a specified conditional chart, not a typical or phase-compatible ground-state sample. It cannot be used as a lower bound on stationary physical-time operator leakage. The new result rules out eliminating leakage by assuming a Markov coarse closure or a vanishing-in-beta bound uniform over all fixed boundary data at this microscopic scale.

## 4. Relative energy budget for the actual stationary problem

Independently of the fixed-boundary patch, in the stationary chart of PR 1455/1458 put T=K^n, A=PTP, D=QTQ, B=QTP, E_c=I-A, E_f=I-D. If E_c>=delta_c I and E_f>=delta_f I with positive deltas on centered sectors, the exact energy-relative coupling is
$$
R_{cf}=E_f^{-1/2} B E_c^{-1/2}.
$$
If ||R_cf||<=rho<1 uniformly, the full loss is at least (1-rho) diag(E_c,E_f), by the weighted cross-term inequality. Equivalently the fine minimization of the loss at fixed coarse v is E_c-B^*E_f^-1 B, attained at w=E_f^-1 Bv. The exact completion of squares is
$$
\langle v+w,(I-T)(v+w)\rangle
=\langle v,(E_c-B^*E_f^{-1}B)v\rangle
+\|E_f^{1/2}(w-E_f^{-1}Bv)\|^2.
$$
A sufficient observable criterion is B^*B<=theta delta_f E_c with theta<1, using B^*B=A_{2n}-A_n^2. Unlike a uniform absolute norm of the three-time discrepancy this weights each coarse observable by its own loss, rather than the smallest diagonal loss. It is not an unconditional improvement if E_f has no uniform lower bound. A necessary and sufficient relative condition given the diagonal gaps is a uniform positive margin in the exact Schur complement; the displayed scalar sufficient criterion is stronger.

The local conditional covariance computed above is not this stationary loss form. To use patch elimination for the actual Wilson stationary measure, one must average against the retained boundaries including the endpoint ground-state weights, keep the exact chosen coarse map and control all patch overlaps. In the periodic reviewed law one must instead prove the phase-compatible Gram limit and temporal boundary bridge; no exchange of limits is made. A small local conditional ratio is not enough: the sum of patch influence may grow with physical block size and temporal separation. Conversely the positive local residual does not prevent a uniform relative bound. Next target: derive a multiscale energy inequality for the full conditional midpoint predictor, controlling its residual variance by the coarse physical-time loss and independently established fine coercivity, with overlap and boundary contributions explicit. A possible route is conditional variance decomposition on nested retained sigma algebras plus relative energy charges; do not invoke global exponential clustering or assumed strong-coupling endpoint. The actual operator estimates remain open.

## 5. Exact checks, trust quartet and disposition

CONTROL replay bdbbb00dbfb347d8916de453770a43a2, output SHA256 a425bcd71843ee91dee72c3b6a527b7fd3c99cf58d3fb54c03b70f764e0dcd79: exact rational ladder inverse, midpoint Schur complement, complementary-loop covariance and five actual periodic plaquette incidence enumerations (side 4 through 8). Replay ac43ccd306414822a25544a602083ee7, output SHA256 6aabbcb4fcd30329b686acbd0fce3dd1edf1242d5fe5a61398f17bf217615618: both matched/complementary Gaussian conditional covariance formulas agree with the independent Wick covariance calculation, normalized ratios and positive two-probe determinant. These are exact finite checks of the algebra and incidence, not a numerical sampling of the Wilson law or independent verification of the Laplace argument. No new literature novelty claimed.

**Proved:** exact overlapping patch factor and its mixed derivative, exact fixed-boundary six-link law, dominated finite-patch weak-coupling limit including conditional predictions, nonzero matched trace relative covariance, stationary energy-relative Schur criterion. **Checked:** five lattice incidence enumerations and exact rational coefficients. **Open:** averaging actual boundary law, growing blocks/time separation, exact family and phase bridge, uniform relative loss and fine/coarse coercivity. **External verification:** independent mathematical and source-semantic scrutiny before promotion.

| Debt | Node | Discharge |
|---|---|---|
| ANALYTIC_ESTIMATE | GAP-04 | Actual coarse conditional law over growing physical blocks, including overlapping induced factors and boundary normalization |
| ANALYTIC_ESTIMATE | GAP-05 | Actual nested conditional variance bound relative to coarse loss, fine coercivity, uniform strict Schur margin |
| SEMANTIC_CORRESPONDENCE | GAP-03 | Phase-compatible periodic/ground-state Gram transfer on reviewed family and dense physical words |
| MISSING_LEMMA | GAP-06 | Fixed physical-time uniform contraction, not a fixed microscopic time-step result |

Reader control: in the limiting patch, if Y were absent from the endpoint predictor (b=0), the matched trace conditional covariance would be zero. With b=1/35 it is positive, even after the weak-coupling limit. The ratio is small but does not tend to zero. This is a precise obstruction to a particular simplifying assumption, not evidence that the full physical spectrum lacks a gap.

No status promotion or MRS closure. Next bounded target: construct the actual nested midpoint conditional expectation decomposition on the Wilson physical transfer and derive an energy-relative telescoping bound with overlapping patch terms charged once. Establish a volume/scale-uniform estimate for the first nontrivial charge, or exhibit the explicit unsummable coefficient/boundary term. Do not continue fixed-size patch calculations merely to accumulate local examples.
