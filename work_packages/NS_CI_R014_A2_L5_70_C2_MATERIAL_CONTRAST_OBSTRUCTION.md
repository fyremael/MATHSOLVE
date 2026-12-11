# NS-CI-R014-A2-L5-70 — Finite-energy material contrasts, compression and directional escape

## Scope

Tracker MATHSOLVE#59. Integration base 30aa2357a9fd9d7a27f4d20522a57adecacface9. L5-69 protected merge a856a64ee12e701409d83b54c2d6c456ecbd20ea, proof blob 3d3f261ec85e8253655cf162d7abf1fd410861bb. Follow the actual buffered low trajectory, not another initial-data construction. Prove a direction-uniform finite-energy contrast distance; an exact material-line constraint for surviving contrasts, including deformation heterogeneity; and a directional pullback inequality that detects when compressed material normals cannot all avoid the central vorticity direction. Distinguish these conditional necessary constraints from an unconditional theorem that repeated stretching forces fine active scales. No threshold change, autonomous Euler limit, A2 closure or independent certification.

## 1. Finite-energy contrasts in every initial direction

Use the L5-69 fixed buffered low field ell=S_(j+d)v of an actual classical finite-energy solution on [a,b]. Write R for its frequency bound up to fixed LP factors (enlarge R by a fixed factor so support is in |xi|<=R), omega=curl ell, m=||grad v||inf, m_ell=||grad ell||inf<=Cm. It obeys the exact forced Euler equation with force F_E and grad F_E bound in L5-69. All filters in this tranche are fixed over the interval. Put E_a=||ell(a)||2. We will work with any such actual interval, then specialize to A2 record slabs.

For every t, every point x, every unit vector e, and every component or the full vector,

    int_R |omega(t,x+r e)|² dr <= C R² ||omega(t)||2²
                               <= C R⁴ ||ell(t)||2².       (1)

Proof: rotate coordinates to make e the first axis. The one-dimensional Fourier transform of the restricted omega equals, up to Fourier normalization and phases, the integral of its full Fourier transform over the two perpendicular frequency coordinates. Each such cross-section has area <=pi R². Cauchy-Schwarz in these two coordinates and one-dimensional Plancherel give the first inequality; three-dimensional Plancherel and the frequency support give the second. Compact Fourier support and L2 ensure the continuous restriction is well-defined by Fourier inversion; the proof holds for every base point and direction, not just almost every line. Constants are rotation independent.

In particular for any beta_0>0, each half-line starting at a given point contains a point with |omega|<=beta_0 within distance 2 C R⁴||ell||2²/beta_0² (increase the constant if necessary). Otherwise (1) fails by integrating on that half-line segment. If the starting magnitude is >=2 beta_0, this is a vector contrast >=beta_0 as well. This establishes existence, not proximity on a prescribed normalized scale. For beta comparable to m_ell the dimensionless squared energy parameter R⁵ E_a²/beta² can be large; (1) permits the distance in units R^-1 to diverge.

## 2. Actual material transport, contrast survival and weighted length

Let Phi_s(y) denote the low-field flow map from time a to s, D_s(y)=grad_y Phi_s(y), and D(b,s;y)=D_b(y)D_s(y)^-1. The individual smooth bounded velocity gives a global diffeomorphism on the compact interval; det D_s=1. The exact Cauchy formula from L5-69 gives

    omega(b,Phi_b(y)) = D_b(y) omega(a,y)+e_b(y),
    e_b(y)=int_a^b D(b,s;y) curl F_E(s,Phi_s(y)) ds.

Define

    Sigma=int_a^b m_ell(s)ds,
    Q=int_a^b exp(int_s^b m_ell(t)dt) ||curl F_E(s)||inf ds.

Then ||D_b||op<=exp(Sigma) and |e_b|<=Q; the same estimates hold on subintervals. These estimates follow by the linear variational equation and Gronwall. At fixed A2 record slabs L5-69 bounds Q by C_B(sqrt(c0)+epsilon+o(1)); this is small relative to fixed positive beta only under a sufficient threshold/tolerance comparison depending on B,beta. It need not be small on diverging strain intervals.

Fix a label x with beta=|omega(b,Phi_b(x))|>0. Let y_r=x+r e, 0<=r<=L. Assume Q<beta/4. The finite-energy trace and the actual Cauchy formula imply

    int_{ {r: |omega(b,Phi_b(y_r))|>=beta/2} }
                      ||D_b(y_r)||op^-2 dr
       <= C R⁴ E_a²/(beta/2-Q)².                           (2)

Indeed on this set, the initial magnitude must be at least (beta/2-Q)/||D_b(y_r)||op, and its squared integral is bounded by (1). Thus if the integral of ||D_b||op^-2 over the whole initial segment exceeds the right side, some point on the segment has final magnitude less than beta/2. The central and that final point then differ in vorticity by at least beta/2. The strict inequality can equally be used with a closed threshold and a slightly enlarged constant.

A simpler sufficient choice is L> C R⁴ E_a² exp(2Sigma)/(beta/2-Q)², or using any actual bound A_* on ||D_b||op along the segment instead of exp(Sigma). This is a material contrast-survival criterion: a weak enough initial point cannot be amplified or filled by the forcing enough to match the terminal center.

Write d_*=sup_(0<=r<=L)|Phi_b(y_r)-Phi_b(x)|. Band limitation gives ||grad omega(b)||inf<=C R m_ell(b) by the smooth low frequency derivative kernel. Therefore if a contrast survives on the segment,

    C R m_ell(b) d_* >= beta/2.                            (3)

More generally at any dyadic k=2^q, splitting omega(b)=S_q omega+(1-S_q)omega bounds its variation by C k m(b) d_*+C G_(q-C0)(b) in L5-69 notation. The first bound uses one derivative on the low kernel and ||omega||inf<=Cm, the second the commuting low filter ell=S_(j+d)v and the absolute gradient block sum of the actual v. Consequently

    G_(q-C0)(b) >= c beta-C k m(b) d_*.                    (4)

This is a necessary actual fine-gradient demand when k m(b)d_* is small compared to beta. It is not an unconditional statement that such a material segment occurs. If k is above the support of ell, the high part of ell itself vanishes, and the geometry of (3) already excludes the compressed contrast. At a normalized A2 record slab with R->0 and beta bounded below, the contrast cannot lie at an order-one normalized separation in the escaping low field. A2's high-gradient bound also prevents the demand (4) near a fixed normalized viscous scale when the locked threshold is sufficiently small.

There is an exact distinction between infinitesimal and finite compression. Set s_*=|D_b(x)e| and define the image arclength

    L_img=int_0^L |D_b(y_r)e|dr.

Then d_*<=L_img, but the single central number s_* does not bound L_img. If (2) ensures a surviving contrast, (3) implies

    int_0^L |(D_b(y_r)-D_b(x))e| dr
                >= beta/(C R m_ell(b))-s_* L,             (5)

with C increased to absorb the factor 2, whenever the right hand side is positive. A small central contraction with no compressed contrast must fail to extend coherently over a long enough material line. The matrix difference has the exact variation-of-constants representation

    D_b(y)-D_b(x)
      =int_a^b D(b,s;y)
           [grad ell(s,Phi_s(y))-grad ell(s,Phi_s(x))]
                  D_s(x) ds.

Hence its norm is <= exp(Sigma) times the integral of the actual strain-matrix difference. This identifies the geometric escape in terms of strain variation along the same trajectories; it does not force that variation to be at a fine frequency. If m_ell(b)=0 then beta=0, contrary to the premise.

## 3. A sharper directional obstruction: compressed material normals

The operator-norm weight in (2) discards vorticity orientation. Recover orientation by pulling a material covector through the exact Cauchy formula. With y_r=x+r e define

    n_r=D_b(y_r)^(-T)e / |D_b(y_r)^(-T)e|,
    h_r=|D_b(y_r)e|.

Here n_r is the unit normal of the transported initial plane at label y_r having normal e. It is not assumed to equal the tangent of the transported line. The identity (D_b e) dot (D_b^(-T)e)=1 gives |D_b^(-T)e|>=1/h_r. From the Cauchy formula,

    (omega(b,Phi_b(y_r))-e_b(y_r)) dot D_b(y_r)^(-T)e
                      = omega(a,y_r) dot e.

Thus for every r,

    (|omega(b,Phi_b(y_r)) dot n_r|-Q)_+
                   <= h_r |omega(a,y_r) dot e|,

where the absolute value on the left denotes the absolute scalar product, and z_+=max(z,0). Dividing by h_r>0 and using the component version of (1) proves the directional compressed-line constraint

    int_0^L (|omega(b,Phi_b(y_r)) dot n_r|-Q)_+²/h_r² dr
                          <= C R⁴ E_a².                    (6)

Unlike (2), this uses a compressed directional component, not the largest stretch of the deformation matrix. If h_r<=chi on the segment then

    (1/L int_0^L |omega(b,Phi_b(y_r)) dot n_r|² dr)^(1/2)
                          <= C chi R² E_a/sqrt(L)+Q.       (7)

To obtain (7), use |z|<=(|z|-Q)_++Q and Minkowski. There is no implicit alignment assumption. Large vorticity can evade this constraint by becoming tangent to the transported planes; the resulting vorticity need not be small.

Let xi=omega(b,Phi_b(x))/beta. Set

    gamma_xi=(1/L) int_0^L |xi dot n_r|² dr in [0,1].

If the normals are directionally diverse, gamma_xi need not be small. For instance the normalized matrix (1/L)int n_r tensor n_r dr >=gamma I as a quadratic form implies gamma_xi>=gamma. We do not assert such a lower bound for actual singular trajectories. The actual final vector variation and (7) give by Minkowski

    beta sqrt(gamma_xi)
      <= C chi R² E_a/sqrt(L)+Q
                       + sup_r |omega(b,Phi_b(y_r))-beta xi|.

Using the same spectral split as in (4), this proves

    beta sqrt(gamma_xi)
      <= C chi R² E_a/sqrt(L)+Q
                           + C k m(b)d_*+C G_(q-C0)(b).     (8)

The same bound with last two terms replaced by C R m_ell(b)d_* also holds. This is a conditional necessary fine-gradient demand from directional compression and normal diversity, with no assumption of small initial magnitude at a selected endpoint. If the first three terms on the right of (8) are less than half the left, a fixed fraction of beta sqrt(gamma_xi) must occur in actual block gradients above k. Otherwise the alternatives are a large initial line allowance, a forcing contribution, spatial escape of the segment, or avoidance of the central vortex direction by the compressed material normals. Formula (8) can be used on several initial directions, but each has its own finite-energy line bound; no duplicate independent resource claim is made.

## 4. A2 calibration and the exact obstruction to an unconditional theorem

On the L5-68/69 normalized gradient-record slabs R=R_n->0, m<=1, and the omitted gradient and force-gradient defect are <=C sqrt(c0)+epsilon+o(1). The low vorticity is not necessarily substantial at a gradient record; the following application is conditional on a terminal beta bounded below. Fixed slab length and sufficient threshold/tolerance make Q small. A2 bounds G_(q-C0) by C sqrt(c0)+o(1) at each fixed q, with a positive uniform summable high tail, as in L5-68. Thus (8) excludes the joint conditions of a material segment compressed to a sufficiently small normalized diameter, nondegenerate gamma_xi, small chi R² E_a/sqrt(L), and small Q. If the normals do not see xi, then that directional constraint says nothing about the magnitude of vorticity.

There are two quantitative reasons why the desired unconditional theorem remains open. First the finite-energy line allowance in the low field's own spatial units is proportional to R⁵ E_a²/beta². In normalized coordinates E_a²<=C K_n E_phys²/nu², but A2 does not make R_n⁵ K_n E_phys²/nu² uniformly bounded. Finite energy therefore does not put the guaranteed weak point within the region of known coherent compression. Second, incompressibility gives only det D=1. Indeed for singular values s1>=s2>=s3>0 with product one, s3>=s1^-2, so ||D||op^-2<=|De| for every unit e. Hence the weighted length in (2) is at most the image arclength. In the usual expanding vortex direction the inverse-deformation weight becomes small at precisely the time compression is strong. Also a common family of compressed normals can be perpendicular to the stretching vorticity, so gamma_xi can vanish. This is a linear algebra observation about the necessary conditions, not an assertion that such a pattern occurs indefinitely in a finite-energy NSE solution. No new initial-data example is constructed. Uniform energy and the determinant alone do not force a positive lower bound in (8); even the initial trace budget is not a uniform per-record A2 charge.

The new mathematical frontier is to establish, within the actual escaping-field evolution, that recurring vortex amplification either brings a sufficiently weak material label into the compressed region, or forces compressed normals to sample the central vorticity direction with a sufficiently large weighted length. The alternative of tangential alignment with near-uniform transverse vorticity must be addressed by the equation, not ruled out by assuming generic orientation. A possible narrower route is to analyze evolution of the material covector and the curvature/spatial width of an actual vortex tube, together with finite-energy restrictions; any proposed estimate must control the actual line allowance and the accumulated defect on its time interval. No general lower cascade theorem, threshold comparison, or A2 closure. L5 remains active, independent certification not claimed.

Disposition:
DIRECTION_UNIFORM_FINITE_ENERGY_VORTICITY_LINE_TRACE__ACTUAL_WEIGHTED_CONTRAST_SURVIVAL_AND_DEFORMATION_HETEROGENEITY__COMPRESSED_MATERIAL_COVECTOR_DIRECTIONAL_CONSTRAINT__TANGENTIAL_ALIGNMENT_AND_CONTRAST_PROXIMITY_OPEN.
