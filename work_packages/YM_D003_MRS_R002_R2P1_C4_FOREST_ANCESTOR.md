# YM-D003-MRS-R002-R2P1-C4 — marked forest recombination and ancestor reserve accounting

| Field | Result |
|---|---|
| Result status | Proved finite forest differentiation/recombination criterion, sharp restriction obstruction, and conditional one-mark ancestor charge and determinant derivative estimates |
| Conditional on | Fixed finite-cutoff domains, differentiable amplitudes and fixed local projectors; for recombination independent complete label sums and common restrictions; for residuals a retained designated ancestor reserve and marked rooted one-edge moment estimate; for determinant estimates an invertible common supported chart |
| Strongest supported claim | The source separates decoupled low-leg ordinary renormalization objects from exceptional background factors. Complete free label sums recover the isotropic marked Taylor jet exactly, whereas translation invariance alone does not suffice. A designated retained ancestor reserve can absorb the temporal second-moment cost once; unmarked determinant stability alone does not control its mass derivative. |
| Not claimed | Complete source-admitted marked forest majorant, actual MRS weighted Jacobian, exact critical mass tuning, C4/C5 closure or physical mass gap |
| Support-route class | Negative result and conditional analytic estimates supported by exact finite verification |
| Foundation | Classical finite-dimensional differentiation, finite graph/forest algebra, rooted positive majorants and finite matrix trace estimates; constructive source and cutoff-uniformity bridges deferred |
| Certification | Provisional native research, not independent certification |
| First executable step | Extract the exceptional Section VI normalized determinant mass derivative in a common finite supported chart; establish its relative resolvent/trace budget or identify the first missing inverse/normalization estimate. In parallel the ordinary branch still requires the complete marked label-domain identity. |

Exact Solve base 7a0abf0788ba1804c4033e74c1393b9a366afcc4. Consumes C0 finite grammar, C2-HV and C3-B/C, mixed mark PR 1408, reference reverse slopes PR 1425, weighted transport PR 1426, anisotropic moments PR 1429 (d2238ff8204ba6d84172299ce6b3a451ec52a15b). Protected Forge source authorities 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45.

## 1. Source cut: where the recombination can and cannot occur

Reopened Magnen, Rivasseau and Seneor, CMP 155 (1993), 325–383, DOI 10.1007/BF02097397, [author-uploaded rendering](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff). V.D pp. 364–365: the temporal decoupling at fixed spatial i is auxiliary; the translated V.2 slices replace, rather than augment, ordinary slices. At zero vertical interpolation the translated momentum windows revert to ordinary windows. The fifth-order Taylor procedure assigns the renormalization objects with at most four low-momentum legs to decoupled terms. V.E pp. 365–366: the two-/four-point local terms are made translation invariant by a Mayer expansion before counterterm cancellation; details are referred to [R]. V.B/C describes explicit localization insertions associated with ELFR, including cross-covariance error terms, so zero vertical interpolation is not a statement of complete spatial/label independence. V.E treats the background Gaussian normalization and nondominable Faddeev–Popov determinant directly with the corresponding large-field region, not as ordinary vertically expanded contributions. VI evaluates their combination with the uncancelled counterterms and effective potential. VII pp. 377–378 explains borrowing large-field suppression to enlarge the lower-frequency protective corridor. This establishes the existence of a suppression budget in the undifferentiated construction, not a spare budget of a specified size for every differentiated graph. The source HTML is not byte-locked; no new independent source equivalence is asserted.

The correct distinction is not simply free versus interacting. It is between complete label sums with common domains, residual constraints or localization insertions that obstruct those sums, and exceptional determinant factors. An ordinary local coefficient can be a sum of contributions of the first two types. The third type must retain its separate normalization interface. There is no evidence here that every source-generated term meets the quantitative hypotheses below.


## 2. Exact marked forest algebra and the completeness test

For a fixed finite graph with independently labelled edges, let G_(e,alpha)(t,p) be differentiable kernel factors, and let the finite label sets be independent of t,p. In a common domain the graph integral is multilinear in the edge factors. If all labels are independently summed, the graph equals the graph with each edge replaced by sum_alpha G_(e,alpha). This is distributivity, not a norm inequality. Differentiation inserts one marked factor in each product term. A fixed linear Taylor projector P commutes with the mass derivative and finite label sums under the relevant differentiability/integrability conditions. For a fixed finite nested subtraction forest, induct on its contraction tree: at a subgraph use P or (1-P) on the recombined subgraph, then treat that projected coefficient as a factor in the parent, differentiating it by the product rule. The result is the sum over one mark on an original factor, including the mark inside a projected local counterterm. An already determined lower-scale coefficient is a new input with its own derivative; it cannot be counted as independent of t by definition. The statement is for fixed finite forest terms with multilinear factorization, or their finite sums; a t-dependent projector, a moving integration domain or variable cutoff includes its own derivative.

Equivalently use the pair (F,F_t) at the reference t. Its product law is (FG,F_t G+FG_t), with componentwise sums and fixed linear projections. This exact first-jet algebra makes the derivative inventory explicit; the bare mass term contributes once. For C0 MAYER, a finite graph polynomial in activities has the same product rule when its combinatorial/exclusion data are fixed; if they vary, derivatives of those data cannot be omitted. No infinite interchange follows without a differentiated rooted majorant.

**Restriction obstruction.** Let two nonnegative smooth weights w_+(p_0), w_-(p_0) sum to one, and near zero take w_±=1/2±L p_0. They can be extended smoothly as a partition taking values in [0,1], for example by replacing the linear increment by a smooth odd bounded function equal to it near zero. For two independent edges the full sum is exactly 1. If the graph only allows equal labels, the sum becomes w_+^2+w_-^2=1/2+2L^2 p_0^2 near zero. Its second derivative is 4L^2 even though the full sum's second derivative vanishes. With L=M^(i-alpha) in dimensionless external time momentum this is the precise elongated-slice loss. The restriction is translation invariant in momentum space. It is a counterexample to inference from translation invariance and single-edge partition unity, not an assertion that this diagonal restriction occurs in MRS.

For a general finite label mask W(alpha_1,...,alpha_E) and common factors, write W=W_free+W_res with W_free independent of labels (including zero if no free term has been established). Only W_free times the complete unrestricted tensor product sums by distributivity; W_res must be bounded or cancelled by another argument. A domain-dependent indicator can be placed inside W when the integration domain has a common ambient space. If the ambient chart/measure differs, it must first be mapped to a common one, with its Jacobian. This decomposition is algebraic; it provides no bound for W_res and does not assert a canonical or nonzero free part.

## 3. C0 constructor audit

| Constructor | Marked disposition | Evidence required for actual transfer |
|---|---|---|
| HDEC | Recombine only if the horizontal interpolation/covariance and localization restrictions are common across complete label sets; otherwise residual | common chart and label-domain identity or differentiated localization estimate |
| VDEC | V.D low-leg zero-interpolation removes translated cutoff shifts; other interpolation terms retain ancestor records | complete temporal label sum after all relevant restrictions, or remaining vertical/ancestor reserve |
| MAYER | V.E removes hard-core restriction in local terms; finite fixed Mayer polynomial differentiates by the product rule | exact source graph multiplicities, fixed mask or differentiated mask and uniform marked majorant |
| SUBTRACT | fixed full quadratic jet commutes with differentiation; nested marks remain | actual fixed projector including time/space tensor correspondence, inherited local coefficient response |
| PROJECT_MASS / PROJECT_2LOC | local linear projection; extract bare mass separately | moment estimates on projected kernel, correct action sign |
| LOWER_CT | derivative of running lower-scale input is an additional mark | induction sensitivity estimate, no assumption of t-independence |
| BGDET | exceptional region-associated factor, not ordinary vertical graph | relative determinant derivative, counterterm and FP pairing in a common chart |

This is a classification of the *requirements* of all eight admitted C0 constructors, not a completed enumeration of actual MRS forest terms. The first explicit source-exception is BGDET. Its input stability bound cannot be differentiated as an inequality (Section 5). The earlier C3 dimensionless moment result does not settle the isotropically normalized marked Taylor jet.



## 4. One-mark rooted ancestor charge

Fix output spatial scale i. A connected graph P of size n>=1 has at most K n candidate marked factors and an external-vertex path of at most K n edges. After forest differentiation let F_(P,l) be the nonnegative majorant for the term with mark l; all position and interpolation integrations are dnu. For path edge e with temporal displacement Delta_e and scale alpha_e, assume a designated ancestor a=a(P,l,e) with coupling ell_a in (0,1], satisfying
`M^(i-alpha_e) <= C ell_a^(-p)`, p>=0.
Suppose the rooted, already marked one-edge moment estimate retains
`integral F_(P,l) (1+M^alpha_e |Delta_e|)^2 dnu <= A_P ell_a^(-q)(1+|log ell_a|)^v exp(-c ell_a^(-delta))`,
where c,delta>0 and q,v>=0. A_P includes all remaining graph/scale integrations and correct mass normalization, independent of the designated pair. Assume the root sum `sum_(P rooted) exp(eta n) A_P <= A_i` with eta>0 uniformly in cutoff depth. Any desired coupling order must be present in A_i or separately proved. These are hypotheses about the full marked graph, not just a propagator.

Cauchy–Schwarz on the external-vertex path gives
$$
M^{2i}|x_0-y_0|^2
\le Kn\sum_e M^{2(i-\alpha_e)}(M^{\alpha_e}|\Delta_e|)^2.
$$
For fixed a,v>=0, ell^(-a)(1+|log ell|)^v exp(-c ell^(-delta)/2) is bounded for 0<ell<=1, by substitution X=ell^(-delta). Hence the combined mark and moment cost ell_a^(-(q+2p))(1+|log ell_a|)^v can be paid with half the ancestor exponent, retaining exp(-c ell_a^(-delta)/2). Sum over at most Kn marks and Kn moment edges with path-length factor Kn. The rooted second moment is at most
$$
C\,\sup_{n\ge1}n^3 e^{-\eta n}\, A_i.
$$
Constants are independent of cutoff depth. Each summand retains the residual ancestor exponential. There is no repeated consumption of the same reserve for every edge in a product: the path-square bound is a sum of single-edge charges. Polynomial multiplicity is absorbed by the size reserve. A pair without a designated ancestor needs recombination or another estimate (e.g. the asymmetric finite-window bound). If losses require different ancestors the corresponding joint reserve must be proved. Section VII supplies a reason to look for such factors, not this already-marked one-edge hypothesis. In particular BGDET has no ordinary covariance-edge path to which the argument automatically applies.

## 5. Exceptional determinant sector

Use a common finite supported chart, positive definite Hermitian Q_B,Q_0 and fixed background B. For the Gaussian relative normalization alone, take a common Hermitian mass insertion H (H=k^2 I for a unit dimensionless mass in an ordinary normalized shell):
$$
W_B(t)=\left[\frac{\det(Q_B+tH)}{\det(Q_0+tH)}\right]^{-1/2},
\qquad
\partial_t\log W_B=-\tfrac12\operatorname{Tr}\big[((Q_B+tH)^{-1}-(Q_0+tH)^{-1})H\big].
$$
This includes the denominator mark. The actual MRS combination also needs marked FP normalization, uncancelled counterterms, effective action and any chart/domain derivatives.

**Obstruction.** Let Q_0=I_2, Q_B=diag(a,a^(-1)), 0<a<1, H=I_2. W_B(0)=1 and W_B(t)<=1 for every t>=0, since (a+t)(a^(-1)+t)>=(1+t)^2. Yet
$$
\partial_t\log W_B(0)=-\tfrac12(a+a^{-1}-2)
$$
is unbounded as a decreases to zero. The derivative of W itself at zero equals the log derivative. Thus even one-sided uniform real stability and normalization at zero do not imply a uniform marked bound. This is not a counterexample to MRS VI, whose bound is on a combined factor; it refutes an inference from scalar stability alone. A two-sided admissible interval, inverse spectral bounds or suitable complex analyticity could give additional information.

**Relative trace criterion.** At fixed t write Q=Q_0+tH, R=Q^(-1/2)(Q_B-Q_0)Q^(-1/2), J=Q^(-1/2)HQ^(-1/2). If Q>0 and I+R>=kappa I, kappa>0, cyclicity and (I+R)^(-1)-I=-(I+R)^(-1)R give
$$
|\partial_t\log W_B|\le\frac{\|J\|}{2\kappa}\|R\|_1.
$$
The trace norm must itself be controlled (e.g. localized rank and relative operator estimates). For distinct H_B,H_0 use R=Q^(-1/2)[Q_B+tH_B-Q]Q^(-1/2), Q=Q_0+tH_0, J=Q^(-1/2)H_0Q^(-1/2); the additional term is -Tr((Q_B+tH_B)^(-1)(H_B-H_0))/2. It requires its own bound. Derivatives of other factors in the combined stability product must also be retained. This isolates the exceptional C0 BGDET boundary: neither its finite grammar nor C2 supplies a uniform common supported chart and combined relative trace bound. The next calculation must identify the actual Section VI operators and uncancelled quadratic counterterm in the same chart.

## 6. Trust quartet and typed debt

**Proved:** finite first-jet and complete-label recombination identity, restricted label counterexample, one-mark rooted path charge conditional on its marked inputs, determinant derivative and relative trace bound, scalar stability counterexample. **Checked:** 150 exact finite marked-jet identities, 24 restricted-label examples, 120 determinant inequalities and 720 path inequalities. **Open:** actual full ordinary source label-domain identity, marked rooted ancestor inputs, exceptional determinant and counterterm relative trace, MRS asymmetric Jacobian and nonlinear tuning. **External verification:** primary-source semantic and independent analytic scrutiny before promotion.

| Debt class | Node | Discharge criterion |
|---|---|---|
| SEMANTIC_CORRESPONDENCE | C4-MARK | actual post-Mayer complete label domains, support charts, local tensor projector and mass convention |
| ANALYTIC_ESTIMATE | C4-MARK | rooted already-marked one-edge bound and reserve allocation, with coupling and multiplicity budget |
| MISSING_LEMMA | C4-MARK/BGDET | actual relative determinant and counterterm derivative, inverse and trace control or exact cancellation |
| MISSING_LEMMA | C4-FLOW | actual weighted blocks, marginal reference stability and path-independent diagonal normalization |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | admissible mass interval and root bracket, exact bare map and combined background stability |
| FOUNDATIONAL_PROFILE_GAP | C4-BRIDGE | differentiation of actual source measures and domains |
| EXTERNAL_SOURCE | C4-MARK | independent source inspection and exact equation/convention identification |

Reader exercise: for w_+=1/2+Lp and w_-=1/2-Lp the unrestricted pair sum is constant but retaining only equal labels produces 4L^2 as a second derivative. Next take a=1/100 in the determinant example: stability at t>=0 still holds while the initial log derivative is -49.005. These examples explain why label completeness and derivative stability are distinct prerequisites.

Replay CONTROL capture 66e8f75d5a504773a48929ea6926e05c, output SHA256 c0218c3055fc8c551ce27bc4d33eb33fd457049977a7222fd90225162ea739ff. Exact Fraction arithmetic, finite polynomial jets through momentum degree two and mass degree one, positive determinant products and path-square inequalities. No actual MRS graph replay or independent certification. One bounded CPU run.

First executable step: isolate Section VI relative Gaussian and nondominable FP determinant factors, mass dependence and uncancelled quadratic counterterm in exact source conventions. Derive their combined marked trace in a common supported finite chart, prove normalized localized trace control or identify a precise spectral/normalization failure. Ordinary branch requires the complete label identity or the rooted marked input above. C4/C5 open; no continuum, OS, infrared removal or physical mass gap claim.
