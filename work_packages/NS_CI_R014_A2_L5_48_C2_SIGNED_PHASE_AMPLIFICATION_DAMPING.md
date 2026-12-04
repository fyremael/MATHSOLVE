# NS-CI-R014-A2-L5-48 — Signed phase amplification and occupation-damping separation

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-47 merge 7a0abf0788ba1804c4033e74c1393b9a366afcc4, proof blob 51c989d6fc9916eec84548d6de711e60bfb2f3ae; L5-46 proof blob 475b79cac741fdefabc6f946882e4effac550f3d. Integration base 701ce74bc8548d21109f4213af4dd4b95e4874ba. Inputs are the protected L5-35 limiting frame, L5-46 moment reconstruction, and L5-47 carrier/occupation model. Conditional internal research, not independent blind work or certification.

## 1. Exact damping-envelope bound

Use the smooth limiting characteristic system on the periodic label circle:
J=chi_Z>0, H=F_Z, xi=H/J, R=|A|^2, rho=JR, H(0)=0, R(0)=R0>=0. Write alpha=v_Y o chi, g=G_Y o chi. Then H_s=Jg, J_s=alpha J and R_s=-2 xi^2 R. Define the nonnegative geometric/source envelope

    V(Z)=sup_{0<=s<=S} J(s,Z)|xi(s,Z)|^4
        =sup_{0<=s<=S} J(s,Z)^(-3)|H(s,Z)|^4.

For each label, 2 rho |xi|^6=-(J|xi|^4)R_s. Since R is nonincreasing,

    2 integral_0^S rho |xi|^6 ds <= V(Z)(R0(Z)-R(S,Z)),
    rho(S,Z)|xi(S,Z)|^4 <= V(Z)R(S,Z).

Add and integrate by Tonelli to obtain

    Q4(S)+2D6 <= integral_T R0(Z)V(Z) dZ.

The same estimate holds at every terminal s<=S with the envelope on [0,s] (or the larger envelope above). No division by amplitude, time derivative of strain, or absolute cubic strain integral occurs. The envelope excludes R(s), depending only on phase and frame geometry. It is a sufficient condition, not claimed necessary. Damping does not directly bound V.

With H(0)=0, the signed expression is exactly

    V(Z)=sup_s J(s,Z)^(-3) |integral_0^s J(t,Z)g(t,Z) dt|^4.

An unsigned-source sufficient envelope is

    V(Z)<= sup_s [integral_0^s J(t,Z)^(1/4)
                        exp(-3/4 integral_t^s alpha(r,Z) dr)
                        |g(t,Z)| dt]^4.

Indeed J(s)^(-3/4)J(t)=J(t)^(1/4)(J(t)/J(s))^(3/4).
The signed compression/expansion history is preserved in the integrating factor, even if the source is replaced by its absolute value. For a family with common S, uniform integral R0 V, upper M0 and lower D4>0, L5-46 Section 2 yields positive-measure annular reconstruction under its same finite-h and physical LP hypotheses. This alternative D6 estimate does not require the L5-47 occupation excess E_C, nor the L5-46 absolute cubic strain/squared source budget. It does not derive the needed uniform envelope from whole-space NSE.

## 2. Nondegenerate, reversible-compression separator

Let 0<epsilon<=1, b_e=(epsilon cos Y,sin Y), r_e=|b_e|, B_e=sin Y/r_e. Reuse the smooth nonvanishing degree-one carrier profile from L5-47, and set on the scalar normal form

    v_e(s,Y)=sin(omega_e s) B_e(Y), G_e(s,Y)=sin Y,
    F_e(0,Z)=0, R_e(0,Z)=1.

Here omega_e>0 will tend to infinity. This is a freely specified normal-form family, not an actual selected velocity transport from the periodic NSE shear.

For each epsilon let psi_e(t,Z) be the smooth autonomous circle flow of B_e, globally defined since B_e is smooth on the compact circle. Then exactly

    chi_e(s,Z)=psi_e(T_e(s),Z),
    T_e(s)=(1-cos(omega_e s))/omega_e.

For fixed epsilon, psi_e(t,.) tends to the identity in C^4 as t->0, by smooth dependence of the ODE flow (using lifts on the circle). Choose delta_e>0 such that for |t|<=delta_e, ||psi_e(t,.)-id||_{C^4}<=epsilon/4. Choose omega_e>=max(2/delta_e,epsilon^(-1)). Thus uniformly in s in [0,S], chi_e-id->0 in C^4, and J_e->1 in C^3; 3/4<=J_e<=5/4. This choice imposes no uniform bound on v_s. Since G_e=sin Y,

    F_e(s,Z)=integral_0^s sin(chi_e(t,Z))dt -> s sin Z in C^4
    H_e(s,Z)->s cos Z uniformly,
    xi_e(s,Z)->s cos Z uniformly.

All convergence here is as epsilon->0, not the physical semiclassical h limit. Define R_e=exp(-2 integral_0^s xi_e^2 dt) exactly. Then R_e->R_*=exp(-2s^3 cos^2 Z/3) uniformly, with R_e>=r_*>0 depending only on S (for example |xi_e|<=5S/3 from |H|<=5S/4 and J>=3/4, so r_*=exp(-2(5S/3)^2 S)). In Eulerian coordinates w_e=R_e o chi_e^(-1)>=r_*. M0<=5pi/2; all Q2,Q4,Q6 are uniformly bounded. In fact

    D4_e -> integral_0^S integral_T s^4 cos^4 Z
                        exp(-2s^3 cos^2 Z/3) dZ ds >0

for every S>0 by dominated convergence. V_e is uniformly bounded as well. Thus this family has genuine nondegenerate phase mixing, bounded smooth spatial frame and phase norms, and a strictly positive uniform lower D4 for small epsilon. No uniform finite-h PDE transfer is inferred solely from this family.

On the fixed Eulerian arc |Y-pi|<=epsilon, L5-47 gives r_e^2<=2epsilon^2 and (-B_e')_+>=2^(-5/2)/epsilon. On the time set T={s in [0,S]: sin(omega_e s)>=1/2}, the compressive strain satisfies (-v_{e,Y})_+>=2^(-7/2)/epsilon. Each full oscillation period has T fraction 1/3, so |T|>=S/6 once omega_e>=4pi/S. For any fixed C>=0 and sufficiently small epsilon, w_e-C r_e^2>=r_*/2 on that arc. Therefore

    E_C >= (r_*/2)(2epsilon)(S/6) 2^(-21/2) epsilon^(-3)
         = (r_* S/6) 2^(-21/2) epsilon^(-2) -> infinity.

The absolute cubic strain integral diverges too because w>=r_*. The source norm is bounded since |G_Y|<=1 and w<=1 on the fixed cylinder. This refutes the implication from the smooth limiting amplitude law plus nonzero phase mixing, bounded spatial frame/phase norms and fixed finite-band carrier to uniform E_C. It also shows absolute occupation control is not necessary for bounded D6 and positive D4 at this interface. It does NOT refute a stronger, explicitly equation-constrained occupation theorem, or demonstrate failure of selected whole-space NSE charge. Fast time oscillation of the scalar extraction is imposed, not derived from the heat-shear solution. Uniform h-transfer and selected packet extraction remain separate.

## 3. Consequence and frontier

The L5-47 absolute budget is a sufficient branch only. The correct next question is whether selected whole-space dynamics control the signed, amplitude-free, initial-label phase-amplification envelope integral R0 V, or whether large envelope on relevant packet mass forces another physical charge. This avoids requiring cancellation-free angular occupation even on reversible trajectories. Nonzero D4 is still a separate requirement; the compression ledger may have competing channels. Uniform finite-h transfer, measurable-time LP reconstruction, and disjointness/packing remain open. A2 unproved; L5 active; L3/L4 closed; MATHCERT interface-only; blind assignments #424/#425 untouched.

Candidate disposition:
SIGNED_PHASE_AMPLIFICATION_ENVELOPE_CONTROLS_D6__ABSOLUTE_OCCUPATION_FAILS_EVEN_WITH_NONDEGENERATE_MIXING__SELECTED_NSE_BRIDGE_OPEN.
