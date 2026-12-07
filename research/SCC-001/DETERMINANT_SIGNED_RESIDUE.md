# SCC-001 M3: exact determinant signed residue and Boolean-output necessity

Steward-directed continuation of CANONICAL_PROOF_SPINE.md (#1501) and DETERMINANT_JOINT_DEMAND.md (#1506, protected 7437b7500a15687fc5060a460bfb3f015d5d5f37). Source inspection base d959a388be6da88c44851a1c24e88313cac0c087; also use SPECTRAL_STRATA.md and COMMON_PACKET_INCIDENCE.md at that base. Author-derived exploratory mathematics, not independent certification or novelty assessment. Fixed target f(A)=det over F2, m>=2, N=m^2, M=m(m-1)/2, gamma=N-M-1. Write unnormalized transform S_h(B)=sum_A h(A)(-1)^(<A,B>), and normalized sign Walsh W_h=2^(-N)S_(1-2h) for Boolean h. The target's full normalized residue is Z=2^gamma W_f modulo 4; at t=gamma+s its equivalent form is 2^t W_f modulo 2^(s+2).

## 1. A real cheap common gate history reveals the entire rank filtration

Let h(A)=1 if rank(A)=1, and p(A)=1 if A=0. A shared actual triangular AND/XOR history computes both in <=4N-1 ANDs. Construct row-nonzero bits r_i by products of complements, using m(m-1) ANDs. Compute prefix bits p_i=product_(k<i)(1+r_k), p_1=1, p_2=1+r_1, including p_(m+1)=p, using m-1 ANDs. The first-nonzero-row selectors q_i=p_i+p_(i+1) are free. Select its entries v_j=sum_i q_i a_ij using N ANDs. Compare every entry to r_i v_j (N ANDs), combine equality bits by N-1 ANDs, and multiply by 1+p (one AND). All operations are acyclic and actual Boolean gates. If no nonzero row exists, p=1 and h=0; otherwise equality is precisely the rank-one condition. Thus h,p are two available affine outputs of ONE bank, on the same N input bits.

Over F2 every rank-one matrix has a unique presentation uv^T with both u,v nonzero. Writing k=nullity B,

    S_h(B)=sum_(u,v != 0) (-1)^(u^T B v)
          = 2^(m+k)-2^(m+1)+1.

Indeed sum over all u,v counts 2^m times the kernel cardinality; remove zero u or v by inclusion-exclusion. The spectrum is odd everywhere. Hence h has granularity N-1 and

    2^(N-1) W_h(B)=2^(N-1)1_(B=0)-2^(m+k)+2^(m+1)-1.

Bit m of this integer is 1+det(B) over F2 (m>=2), and for m>=3 the difference of its values on two nullity strata k<l has valuation m+k; the exceptional zero-frequency correction has higher valuation. Thus even the exact rank filtration of determinant is already revealed by a real linear-cost Boolean circuit on exactly the same input variables. The bit location and normalization differ from the determinant's own bit 1 at gamma. This does NOT give a cheap Boolean surrogate satisfying the latter congruence.

## 2. Exact normalized residue with a common triangular history: weighted-output no-go

Define integer-valued T(A)=c[h(A)+(2^(m-1)-1)p(A)] with c=(-1)^(m-1)2^((m-1)(m-2)/2). Its formal sign amplitude 1-2T is not Boolean. Nevertheless it is a linear combination with integer weights of 1, 1-2h and 1-2p, all obtained from the SAME triangular bank above. With delta(B)=1_(B=0), define

    R(B)=2^(gamma-N) S_(1-2T)(B)
        =2^gamma delta(B)+(-1)^m(2^(k+1)-3).

This follows from S_p=1, the formula for S_h, and c/2^M=(-1)^(m-1)/2^(m-1). R is integral. The exact target formula from #1506 is

    Z(B)=2^gamma delta(B)+(-1)^(m+1) product_(i=1)^k(1-2^i).

For k=0 the empty product is 1; for k>=1 the product is -1 modulo 4, since every factor after the first is 1 mod 4. Thus R(B)=Z(B) mod 4 on the ENTIRE frequency cube. At any padded budget t>=4N-1 the same actual bank and the same weighted output reproduce the exact requested congruence 2^s R = 2^s Z mod 2^(s+2), with every sign and carry included. Equivalently T is the truncated kernel-subspace Mobius sum keeping only dimensions m-1 and m. All omitted terms have transformed coefficients divisible by 2^(M+3), so cannot affect the congruence.

For each individual Boolean readout h,p,0, the actual common operand projection M_lift and feedback matrix D of that bank can be retained, with the legitimate output-dependent affine flag offset c_readout and phase; the exact fibre formula from SPECTRAL_STRATA applies. Padding is with zero ANDs. Taking the integer linear combination of these exact fibre sums preserves their signs and carries. This is NOT one legal output flag vector and NOT a single normalized Boolean inverse; the relaxed carrier explicitly permits integer-weighted readouts of a common bank. Therefore no infeasibility argument for this relaxation can prove a superlinear determinant bound: it has a witness at 4N-1 for every m. This complements, rather than repeats, COMMON_PACKET_INCIDENCE: that earlier barrier retains Boolean inverse but drops common affine flag incidence; this one retains actual triangular histories for each readout and drops the single Boolean output requirement.

## 3. Exact Boolean rigidity under target symmetry

There is no rank-invariant Boolean substitute for the target satisfying this same congruence. In fact a single invertible frequency suffices under that output symmetry. Proof follows in section 4. No symmetry or multilinearity is assumed for intermediate gates.

## 4. Proof of rigidity

Suppose g is Boolean and invariant under invertible left and right multiplication, so g depends only on nullity j. Suppose 2^gamma W_g(B)=Z(B) mod 4 at ONE invertible B (in particular the scaled value is integral). Set u(j)=g(j)-f(j) as an integer, with u(0) in {-1,0} and u(j) in {0,1} for j>=1. The congruence implies S_u(B)=0 mod 2^(M+2).

For any integer-valued rank-invariant u, expand in the kernel subspace counting basis

    u(j)=sum_(d=0)^j [j d]_2 a_d

where brackets denote Gaussian binomial coefficients. The triangular system has integral coefficients a_d. By subspace Mobius inversion,

    a_m=sum_(i=0)^m (-1)^i 2^(i(i-1)/2) [m i]_2 u(m-i).

For invertible B, the Fourier transform of the d-subspace count is zero unless d=m: sum over A killing a fixed U yields zero unless rowspace B<=U. For d=m the transform equals one. Thus S_u(B)=a_m, independent of the chosen invertible frequency.

The partial sums of the above Mobius coefficients satisfy

    C_k=sum_(i=0)^k (-1)^i 2^(i(i-1)/2) [m i]_2
       =(-1)^k 2^(k(k+1)/2) [m-1 k]_2   (0<=k<m),
    C_m=0.

The formula follows by telescoping the Gaussian recurrence [m i]_2=[m-1 i-1]_2+2^i[m-1 i]_2, with out-of-range terms zero. Every nonzero Gaussian coefficient is odd, by its product formula as a ratio of odd integers. Summation by parts therefore gives

    a_m=sum_(k=0)^(m-1) C_k (u(m-k)-u(m-k-1)).

For k<m-1 each difference is 0 or +/-1. For k=m-1 it is 0,1,2. If any early difference is nonzero, take the least such k. Its valuation k(k+1)/2 is strictly smaller than every later nonzero term, so v2(a_m)=k(k+1)/2 < M+2. If all early differences vanish but the last is nonzero, the valuation is M or M+1, again < M+2. Hence the congruence implies every difference is zero. Since u(0)<=0 and u(j)>=0 for j>=1, their common value must be zero. Thus g=f.

Conversely rank symmetry is essential to this rigidity conclusion. For m>=3 let L be the subspace of matrices with first row zero, dimension N-m=2M, and let g=f+1_L over F2. On L, f=0, so the sign change is -2 times the indicator. Its unnormalized transform is zero or -2^(2M+1), and the change at scale gamma is zero or -2^M, divisible by 4. Thus g is a genuinely different Boolean function satisfying the full residue congruence and the same degree m (the degree-m row-zero indicator has a same-row monomial absent from f). It is not rank-invariant; no cheap implementation of g independent of f is claimed.

More generally if an arbitrary Boolean g satisfies the full congruence and differs from f, then every Fourier coefficient of the nonzero integer difference g-f is divisible by 2^(M+2); at least one is nonzero by invertibility. Its absolute value is bounded by the support size, giving at least 2^(M+2) disagreements. This does not exclude a low-cost surrogate, and the bound is not a constant fraction asymptotically.

## 5. Canonical disposition

The stipulated signed-residue obligation has exposed two precise distinctions:

* Actual linear-cost gates can reveal the complete rank filtration. Even correctly normalized signed residue, on the entire original frequency cube, has a linear-cost witness if integer-weighted readout is permitted from one genuine common gate bank. Retire this relaxation as a superlinear route. No independent Fourier evaluator or materialized target is required by its construction.
* When one insists on Boolean output and the target's exact rank symmetry, the residue test at one invertible frequency is equivalent to determinant correctness. This is target-side rigidity, not a capacity law: the symmetry hypothesis itself is a full output condition. It is not legitimate to require every intermediate gate to share it. Full residues without symmetry are not equivalent to correctness.

The exact single-output triangular signed-fibre condition is NOT falsified. No bound beyond #1506, no superlinear result, no cheaper exact Boolean determinant circuit. M3 remains open. The next bounded attempt must exploit simultaneous single-Boolean-output consistency AND actual shared triangular gate incidence, with the target's rank symmetry as an exact terminal constraint. In particular, test whether any budget-dependent restriction on rank-invariant Boolean outputs follows from common gate dependencies that cannot be reproduced by the weighted bank (section 2), or by the arbitrary-flag Boolean relaxation of COMMON_PACKET_INCIDENCE. A proof must constrain actual histories without imposing symmetry on intermediates. If a proposed relaxation admits either known linear witness, retire it immediately. No further scalar residue or weighted spectral-readout expansion. A generic equivalent circuit-existence restatement is not a capacity result.

## 6. Evidence

Run python3 research/SCC-001/determinant_signed_residue_replay.py. Direct counted AND-bank simulation on all 66,064 matrices of orders 2,3,4; independent elimination ranks and full integer Walsh transforms; exact normalization and residue for every frequency; all 56 rank-invariant Boolean truth profiles at those orders, with sole congruent profile det; explicit nonsymmetric Boolean perturbations at orders 3,4; integer Gaussian partial sums, rank filtration valuation and modular identities at orders 2..64. The symbolic arguments, not finite replay, justify the asymptotic claims. Capture b43ce5b09dbb4da7ac89f4ec51b7679c; script SHA256 4f58a8dc3c4dafc2ebbe26f52cd0f90085b4d4e96416c25e35d4135002ee3361. Author-side evidence only.

Boundary: ACTUAL_LINEAR_RANK_FILTRATION_REVELATION__EXACT_NORMALIZED_WEIGHTED_COMMON_BANK_RESIDUE_CEILING__SINGLE_FREQUENCY_RANK_SYMMETRIC_BOOLEAN_RIGIDITY__JOINT_SINGLE_OUTPUT_TRIANGULAR_CAPACITY_OPEN.
