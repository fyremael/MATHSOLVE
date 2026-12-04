# YM-D003-MRS-R002-R2P1-C4 — fixed-mean exact 1PI mass response

Status: PROVISIONAL_NATIVE_LEMMA__EXACT_FINITE_DIMENSIONAL_IDENTITY__MRS_BRIDGE_OPEN

Exact Solve base c2760ae5cbd07ee7d3472b8199edada45ea61c69. Prior mixed-slice tranche PR 1408, protected merge 6f2d8bed38271aa0d14244ef19f947a55a782e6f; continuation comment 7380240028. Forge source authorities 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45. Parent MT1-A/A1 and C4 remain open.

Source inspection: MRS, Construction of YM_4 with an infrared cutoff, CMP 155 (1993), DOI 10.1007/BF02097397, author-uploaded HTML rendering https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff . Eq III.1 and following text require the exact quadratic tuning. Sec V.B/C discusses background-dependent covariance and large-field link treatment; Eq VI.16 checks relative normalization of the Faddeev-Popov determinant and quadratic counterterm. These do not supply a uniform differentiated 1PI estimate. The rendering is not a primary PDF byte lock. The following is a native abstract reduction, not a theorem attributed to MRS.

## 1. Exact fixed-mean identity

Use a real finite-dimensional field coordinate space, symmetric mass insertion matrix K, and a parameter-independent measure/domain. Let t be the coefficient of H(A)=A^T K A/2 in the action, not an assertion about the sign or scaling of MRS b_rho. Define Z_t(J)=integral exp(-S_0(A)-tH(A)+J^T A)dmu, W=log Z. Assume positive Z, differentiability under the integral through the required mixed derivatives (e.g. locally dominated exponential moments), and positive definite covariance G on a local source chart. All statements hold locally where the inverse source map exists. A signed measure needs a separate nonzero partition and invertibility argument; no positivity claim for MRS is made.

Let phi=W_J, J=J_t(phi), Gamma_t(phi)=J^T phi-W_t(J). At fixed phi the J derivatives cancel by stationarity. Consequently

$$
\partial_t\Gamma_t(\phi)=\langle H\rangle_{t,J_t(\phi)}
=\tfrac12\phi^TK\phi+\tfrac12\operatorname{Tr}(KG).
$$

G=W_JJ=(Gamma^(2))^(-1). This identity includes all interactions retained in the fixed measure and action, without making an independent Gaussian approximation. It differs from differentiating a Wilsonian background action at fixed coarse field; a correspondence to the renormalized MRS 1PI sector must be proved.

For field directions u,v define B_u=D_u Gamma^(2), B_uv=D_u D_v Gamma^(2). Assume K is independent of phi and t. Since D_u G=-G B_u G, differentiating again yields

$$
\partial_t\Gamma^{(2)}[u,v]
=u^TKv+\tfrac12\operatorname{Tr}\{K(GB_uGB_vG+GB_vGB_uG-GB_{uv}G)\}.
$$

Proof: differentiate the first identity twice in phi; apply the inverse matrix differentiation rule to each factor in D_u G. Mixed derivatives commute by the stated regularity. No perturbative truncation. The tree mass term is exactly K; the correction uses the full 1PI three- and four-point vertices. For a Gaussian with t-independent linear source terms B_u=B_uv=0, and the response is exactly K.

## 2. Connected-cumulant counterpart and cross-term cancellation

At J_t(phi) let X=A-phi. Write G=E[XX^T], T=third connected tensor, U=fourth connected tensor (fourth centered moment minus the three covariance pairings). Contract K into the last two legs, denoted T:K and U:K. For a vector a, T[a] is contraction into its third leg.

At fixed J, the derivative of expectation is minus covariance with H. The condition that phi stays fixed gives

$$
J'_t=G^{-1}\operatorname{Cov}(A,H)
=K\phi+\tfrac12G^{-1}(T:K).
$$

Indeed H=phi^T K phi/2+phi^T K X+X^T K X/2. The first constant drops from the covariance. The same decomposition gives

$$
\operatorname{Cov}(XX^T,H)=T[K\phi]+GKG+\tfrac12(U:K).
$$

The two non-disconnected covariance pairings in the centered fourth moment yield GKG. Hence, at fixed phi,

$$
\frac{dG}{dt}=-GKG-\tfrac12(U:K)+\tfrac12 T[G^{-1}(T:K)].
$$

All explicit mean-linear terms cancel between the insertion and the source adjustment. This is not a bound on implicit background dependence of the cumulants. Inverting G,

$$
\partial_t\Gamma^{(2)}
=K+\tfrac12G^{-1}\{U:K-T[G^{-1}(T:K)]\}G^{-1}.
$$

Both representations agree by the inverse differentiation rule and Legendre duality. Do not identify a fixed coarse background B with phi without proving the source/field correspondence. Do not discard T by an assumed A -> -A symmetry: cubic gauge vertices are present.


## 3. Determinants, subtraction forests and varying running parameters

If a determinant or cutoff factor depends on A but has no explicit t dependence in the original regulated integral, it is already in the fixed measure/action; differentiating at fixed A adds no separate explicit t mark. Its influence on the connected vertices is still fully present. If the Gaussian reference, determinant, variables, domain, or other counterterms vary with t along a chosen flow, the original identity applies only after restoring an equivalent fixed representation, or after including their derivative. For a general differentiable action S_t and fixed measure, the first identity reads partial_t Gamma=E[partial_t S_t] at fixed phi. For a differentiable density w_t relative to a fixed measure, include -partial_t log w_t where that expression exists, or differentiate the unnormalized density directly. Moving domains need their own boundary terms.

For a positive definite finite matrix Q_t, the Gaussian log determinant derivative is Tr(Q_t^(-1) Q'_t); a normalized determinant ratio requires the difference of the two such terms. One cannot estimate a determinant and its compensating counterterm as if each were a small uniformly summable scalar. Source Sec VI relative normalization must be preserved.

For a finite subtraction forest with t-independent bounded linear local Taylor projectors P, differentiation commutes with P on its differentiability domain, so D_t(1-P)A=(1-P)D_t A. Leibniz marks every factor, including already-running counterterms; if P depends on t the additional P' A term is mandatory. This is a finite algebraic statement, not justification of termwise differentiation of an infinite forest sum.

## 4. Quantitative frontier: projected trace, not bare operator norm

Let P_mass be a fixed local projection normalized by P_mass K=1. For the abstract representation and t-independent reference quadratic term, write the relevant coefficient as t+sigma(t). Then partial_t sigma=P_mass applied to the trace correction in Section 1 (or the amputated cumulant correction in Section 2). A bound uniformly strictly below one on the correct t interval suffices for the derivative part of MT1. The interval self-map or root bracket remains separate. To transfer to MRS, match normalization, sign, source chart, actual local projector, running marginal derivatives, and admissible fixed-IR regulator. If t is a reparametrization of b_rho, both explicit and implicit terms must be transported to that parameter.

A sufficient scale estimate would be an absolutely convergent decomposition of the projected trace correction into shells with sum of absolute values <= q_R < 1 uniformly in rho. For example bounds A_R g_i^4 with g_i^2 <= c/(i+i0) would give sum <= A_R c^2(1/i0^2+1/i0), for i>=0 and i0>0, by the integral comparison. This is only a proposed sufficient bound, not a source-established order of the response.

Warning: in the elementary isotropic massless scalar envelope in four dimensions, the integral of |p|^(-4) over M^i <= |p| <= M^(i+1) is exactly |S^3| log M. Thus two propagators in a closed trace alone do not give UV scale summability. If the only absolute shell majorant is proportional to 1/(i+i0), that majorant diverges logarithmically in the number of shells. This is a power-counting obstruction to an argument using just one running coupling squared and an absolute scale sum, not a lower bound on the actual MRS response. Cancellations, renormalized insertions or a running normalization may change the conclusion. The mixed-slice lemma is a kernel estimate and does not automatically bound this coincident trace.

Next smallest source-specific obligation: derive the leading local projected one-mass-insertion 1PI shell coefficient, including both three-vertex and four-vertex terms, ghost/gauge-restoring contributions through the actual effective vertices, and the full quadratic subtraction. Determine whether the leading shell term cancels, is summable, or belongs to a multiplicative mass renormalization that must be factored before applying the fixed-point gate. Obtain the remainder estimate and then the actual C4 marginal-flow induction. No C4/C5 closure, infrared removal, OS reconstruction, mass gap or certification is asserted.

## Replay

CONTROL capture dd486eb2a76742a3a2cda404855a8e4a, output SHA256 9a76db7e6525f129c9e4995bff39ed78edfa627f98976dfa462ee0a2c7a4cf9c. Exact rational check of 500 components across 200 weighted finite distributions in dimensions 1 and 2, with nonzero means and non-diagonal K. Verifies the connected identity against direct fixed-mean differentiation. It does not replay actual gauge-field amplitudes, prove convergence or constitute independent certification.

