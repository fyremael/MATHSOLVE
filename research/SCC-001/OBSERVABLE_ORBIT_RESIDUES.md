# SCC-001: observable orbit residues and signed response support

Status: author-derived propositions and exact finite regression, not independent adjudication, Lean certification or novelty assessment. Protected base a0c9aa318ed76f9504132360108d8c0160be00c1 (#1562). Continues SHIFT_ORBIT_CANCELLATION.md and MULTISHIFT_INTERACTION_DEMAND.md. All Boolean AND histories, arbitrary affine input maps and arbitrary reuse. The target is the same switched-bent block sum. This strengthens the existential orbit demand to a target-conditioned distribution and signed residue law. It does not improve the unrestricted gate-only lower bound.

## 1. Signed orbit conservation

Use a full shift subspace L and actual transcript orbits O as in #1562. Put q(O)=t+r2(O)-k(O), with r2 the rank-two gate count and k the orbit log size. Write J_O for the orbit indicator. Suppose the one output f is affine on every L-coset; its slope c in L* is determined by the actual transcript and constant on each orbit. Choose an affine-linear phase ell_c extending c to the input space (take constant zero). Define
    Z_O = J_O (-1)^(f+ell_c).
Both J_O and Z_O are invariant under L. We prove the same real normalized Fourier grid 2^(-q(O)) Z for BOTH, not just the unsigned J_O.

Fix one transcript label D. Use the exact modified history of MULTISHIFT_INTERACTION_DEMAND: a nonzero local rank replaces a product by an affine expression valid on the fibre, rank zero retains the original product. Let a count nonzero ranks and R=a+r2. The fibre indicator is a product of R affine tests in the modified history with t-a ANDs. On that fibre f agrees with an affine combination of its modified gate values and original inputs. Multiplying the indicator by the demodulated sign phase merely changes each affine phase in its real sign expansion; no new AND is used. Its Fourier grid is therefore 2^(-(t+r2)) Z, by the common Fourier lift. Translation by s in L bijects the signed fibre with the signed fibre of T_s D because the demodulated phase is invariant there. Sum over 2^k distinct orbit labels. At frequencies annihilating L, all translates have the same coefficient, so the denominator exponent decreases by k. Other frequencies vanish. This proves the signed orbit law. Affine restriction preserves the grid: substitute in the finite real Fourier expansion and combine terms that become the same character. No assertion of independent raw operand pairs is necessary.

## 2. Observable threshold residues

For a response class c write Phi_c for its indicator, Z_c=Phi_c (-1)^(f+ell_c). Select a positive integer threshold B. Partition its actual orbits into coarse (q<B) and fine (q>=B). Denote their unsigned unions by C,H and their signed unions by Z_C,Z_H. All of these are supported within the one response class. Then on ANY affine restriction,
    Fourier(H) = Fourier(Phi_c) mod 2^(-(B-1)) Z,
    Fourier(Z_H) = Fourier(Z_c) mod 2^(-(B-1)) Z.
These are exact real congruences at every frequency. In particular the residue of the target at that scale is supplied by the actual fine union even if some finer individual orbit coefficients cancel. If the target unsigned grid is 2^-B, the fine union is itself on that grid, independently of the largest actual q. Let p be its relative mass on the affine restriction and M the number of nonzero frequencies where 2^B Fourier(Phi_c) is odd. Parseval for the Boolean indicator H gives
    p >= p^2 + M 2^(-2B).
If the mean of Phi_c has odd numerator at this grid, then p 2^B is a positive odd integer. These inequalities control the distribution of fine orbits, not only the maximum of their capacities.

When Z_c has the coarser grid 2^(-(B-1)) Z, Z_H also has that grid. Split H into the two demodulated output signs H_plus=(H+Z_H)/2, H_minus=(H-Z_H)/2, disjoint Boolean indicators. At each frequency where the unsigned target numerator is odd, BOTH 2^(B+1) Fourier(H_plus) and 2^(B+1) Fourier(H_minus) are odd. Thus both signs must supply fine unsigned residues, while their difference is coarse. The finer threshold applies to these SIGN SUBSETS, not to individual transcript orbits: it would be incorrect to infer q>=B+1 from their denominator. The sign split need not be a function of the transcript, and this proof does not claim it is. This is the precise observable signed-cancellation requirement.

## 3. A distribution law on every affine phase graph of the switched-bent target

For b blocks of m pairs, m>=4, write s_i=y_(i,1) for the shift coordinates, w_i=x_(i,1), and z for the remaining D=2b(m-1) bits. Put L=span of the s directions, B=b(2m-3), and G=B-b=b(2m-4). The target has the exact form
    f(z,w,s)=a(z)+sum_i s_i d_i(z,w),
    a(z)=sum_i (x_i' dot y_i'+U_i),
    d_i=w_i+U_i+V_i,
where primes omit the first coordinates and U_i,V_i are the respective singleton indicators on m-1 bits. All operations in this formula are binary.

For ANY affine map W:F2^D->F2^b restrict to w=W(z), keeping all s, then evaluate the invariant orbit functions on s=0. This is an affine restriction of the original input cube preserving the shift action. The actual q(O) on this restriction is unchanged for every nonempty orbit that occurs: all points of every retained L-coset remain present, and profiles and ranks are the same.

Expand the target response indicator on this graph:
    Phi_c(z)=2^-b sum_(S subset [b]) (-1)^(sum_(i in S) (c_i+d_i(z,W(z)))).
The sign of a singleton indicator on m-1 bits has normalized coefficients (2^(m-2)-1)/2^(m-2) at zero and +/-1/2^(m-2) elsewhere. Every numerator at that grid is odd. For S=[b] the product on disjoint x',y' blocks therefore has EVERY Fourier coefficient an odd numerator at grid 2^-G. The affine W phase only permutes frequencies and changes an overall sign. For every proper S the exponent is at most |S|(2m-4)<G, even after the affine phase. Hence at ALL 2^D frequencies, including zero,
    2^B Fourier(Phi_c)(omega) is an odd integer.          (1)
This holds on every affine graph and in every response class, not just for a single convenient frequency or a balanced full-domain mean.

The demodulated signed response Z_c on the graph equals Phi_c (-1)^a. In each term of its expansion, multiplying the sign by (-1)^a swaps U_i to V_i on the chosen S blocks, and leaves U_i elsewhere, with an additional affine phase from W. Each block is an inner product on m-1 pairs plus a function of only one side; each sign spectrum has constant magnitude 2^(-(m-1)). The combined term has normalized coefficients +/-2^(-b(m-1)). Thus Z_c has grid 2^(-bm) Z, which is coarser than 2^(-(B-1)) Z because B-bm=b(m-3)>=1. This proof allows arbitrary cross-block affine W.

Apply section 2 on the graph, selecting actual orbits with q>=B. Every coefficient of H is an odd integer multiple of 2^-B. In particular p=zeta/2^B with zeta positive odd. Parseval gives
    zeta 2^B >= zeta^2 + 2^D - 1.
As D=B+b, this implies zeta>=2^b (if zeta<2^b the left side is <=2^D-2^B, less than the right side). Since 2^b is even, zeta>=2^b+1. Therefore in EACH response class on EACH affine graph,
    mass(H) >= (2^b+1) 2^-B,
    |supp H| >= 2^b (2^b+1)                             (2)
where the latter counts distinct z points (equivalently L-cosets), not all s assignments. Across all 2^b classes, the union of fine orbits has relative mass at least 2^b(2^b+1)2^-B on EVERY such graph. These are explicit necessary distribution constraints over actual computations, not counts of distinct gates. The bounds decay exponentially in b for fixed m>=4; no constant-error or superlinear claim follows.

Furthermore EVERY coefficient of each of H_plus,H_minus, the two demodulated sign subsets of the same actual fine contribution, is an odd integer multiple of 2^(-(B+1)). At zero this implies that each subset has positive size congruent to 2^(b-1) modulo 2^b on the graph. In particular both signs are present; neither can supply the required unsigned fine residue alone. Their fine residues disappear in the signed projection. This is target-specific and is not implied by an arbitrary large r2-k, as the optimal quadratic cancellation example in #1562 illustrates (its response indicators have only denominator 4).

At the scalar threshold t=B-b+1 and b>=2, all points counted in (2) lie in orbits with r2-k>=b-1, so r2>=b+1 and N_0>=b by #1562. More generally at t<B they obey r2>=B-t+2 and N_0>=B-t+1. This upgrades the earlier one-orbit witness to a distributed necessary reuse demand. It does NOT prove that the counted cosets have distinct histories or gate indices, or that all of the allowed capacity of each fine orbit contributes. The signed law concerns the output projection of their union, not the sign of each raw gate.

## 4. Exact regression

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/observable_orbit_residues_replay.py. Seeds 2026121001/02. Initial PASS capture 5b5931198faa4594a3f66ef2268c49b2: 84 actual histories with 240 shift groups, 1,413 affine-response orbits, 179,016 signed Fourier entries, affine restriction for every such orbit and 3,344 threshold congruences. The target regression checks 46 affine graphs (including cross-block maps), 112 response classes, 173,056 target Fourier entries with their exact odd residues, both sign subsets, and 400 exhaustive small-indicator mass controls. The all-fine target partition is a calibration of the necessary inequalities, not an exhibited low-budget circuit. The general proofs do not rely on these finite tests.

## 5. Scope and next obligation

The exact fine residue is preserved after grouping actual orbits; Parseval and affine restrictions turn it into a lower bound on the measure and placement of the required internal interactions. The two signed subsets must simultaneously have still finer residues although their signed difference is coarse. This makes cancellation at the observable projection a measurable target condition, rather than a universal cost of any nonaffine profile. A stronger gate-only bound still requires controlling which orbit Fourier patterns and signed subsets are jointly attainable by the same triangular history. The present bounds do not supply that control. The unrestricted five-versus-six problem and superlinear acquisition remain open.

Boundary: SIGNED_ORBIT_GRID__EXACT_THRESHOLD_RESIDUES__EVERY_AFFINE_GRAPH_FINE_SUPPORT_DEMAND__TWO_SIGN_RESIDUE_CANCELLATION__JOINT_ATTAINABILITY_OPEN.
