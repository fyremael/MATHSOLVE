# CURVE-122–125 — base-only universal residual norm test and a second nonunit regulator correction

Bounded continuation #1396, entering protected main 978549d023fb758f6bbb477ecbfb46b63cc1856b. Protected inputs: #1622 merge 451fb5c1864af0c3f3145b569b21b41860dd49b7 proof 601bc854386f2c752b2710a2d3058731db26ff5c (first nonunit regulator correction); #1618 merge 559f55e87f05b9f7988af96ba86ef9420ec71fe2 (canonical height normalization); #1614 merge 2395ebfc0234f412cbddf95a296b04f0d8529118 (degree conservation and finite corestriction detector); #1579 (actual integral fine boundaries); earlier exact classical and local comparison interfaces. No new independent source adjudication, general BSD proof or independent certification.

## 122. Eliminate finite-layer searches when strict residual joint detection holds

Let V=E[2], T=T2(E), S={2,bad primes,infinity}, Q_infty the real cyclotomic tower, A=F2[[U]], U=[5]-1, J=H1_Iw(V), H_V=H2_Iw(V), and M_V the direct sum of actual local residual H2_Iw(V), including the induced modules at places with decomposition delay. Work in the protected semistable, odd-conductor, ordinary rank-one S3 lane with induced real conjugation and finite Sha. Assume the strict residual fine kernel over Q_infty is zero. This is a condition on V, with zero local conditions, not the vanishing of the integral fine kernel K. Finite Poitou–Tate and exact limits then give H_V≅M_V, since global V invariants vanish over Q_infty. Real Tate terms vanish by the induced representation.

The derived augmentation sequence, used already in CURVE-111, is
    0→J/UJ→H1(G_Q,S,V)→H_V[U]→0.
There is the identical exact sequence for the total local induced Iwasawa complex, whose base H1 is the sum over the original base places. Naturality gives the commuting square of connecting maps; the right vertical map H_V[U]→M_V[U] is an isomorphism, not just an injection after localization. Hence
    image(J/UJ) =
    {a ∈ H1(G_Q,S,V): every a_v lies in the actual local residual universal-norm image}.
This is a base-only test. It follows from exactness of specialization and joint H2 localization, not from equating finite-level Selmer ranks or assuming an odd prime has no decomposition delay.

For each place, the local norm image is the annihilator of the kernel of restriction H1(Q_v,V)→H1(F_v,infty,V). Indeed at finite layers, finite self-dual local Tate duality makes corestriction the adjoint of restriction; take the intersection of the decreasing images and use compactness of finite inverse systems. Summing corestrictions over the finitely many primes above v does not change this annihilator, because an invariant base class restricts to zero at one place exactly when it restricts to zero at all. Equivalently use the induced local complex, or Shapiro, with the full local decomposition group. This argument is valid when the first nontrivial local extension occurs several global layers later.

Two explicit local tests suffice for the examples below:
- At 2 when E[2] is rational locally, the restriction kernel is H1(Z2,V), the two-dimensional subspace chi_2⊗V. In the norm-one cubic square-class model Q2³ with product square, the Weil pairing is the product Hilbert pairing. An element is in the annihilator iff its Hilbert symbol with 2 in every coordinate is the same; their product is 1, and three coordinates is odd, so every symbol is 1. In bits (valuation parity, sign bit, 5-bit) for Q2 square classes, this means each 5-bit is zero (only two are independent).
- At an odd multiplicative bad prime of odd discriminant depth, the residual inertia is a nontrivial transvection, its invariant line persists throughout the unramified local tower, and Frobenius acts trivially on that line. The restriction kernel is the one-dimensional unramified line by inflation-restriction, including the full local tower even with a decomposition delay. Its pairing with itself is zero by unramified cup product, and the local Euler characteristic gives H1 dimension two, so it is its own annihilator. In the cubic ratio model Q_l × M_l with M_l ramified quadratic, the line is exactly the unit square classes in M_l (ramified valuation even).

These statements retain all bad local places. Without the hypothesis of strict residual joint detection, H_V→M_V can have a kernel; in that case the intersection is only a necessary condition and must not be substituted for the actual norm image. In particular this theorem does NOT eliminate the earlier octic witness for 4983, whose strict residual fine kernel was nonzero.

As a check on the protected 1607 example, its three surviving global rows after the odd-place valuation test are in CURVE-119. Their first two 5-bits are respectively (1,0),(0,1),(1,0); the kernel is the product of the unit and the second dyadic generator. Its connected simple-coordinate square class is −2, outside the cyclotomic torsion line <2>. Thus q=0 follows already from the base-only test, agreeing with the explicit quartic witness of #1622 without using that witness. This is a theorem that removes an entire class of extension-field searches, not an inference from the equality of analytic and algebraic degrees.

## 123. Conductor 1439: actual rank, primitive generator and classical quotient

Take E:y²+xy=x³+x²+2x−1, P=(2,3). The actual invariants are b2=5,b4=4,b6=−4,b8=−9, c4=−71, Delta=−1439. The prime 1439 is verified by trial division; gcd(c4,Delta)=1 gives globally minimal semistable odd conductor 1439. The exact local root number is −1, and a2=1, #E(F2)=2 (t=1). The cubic in X=4x is f=X³+5X²+32X−64, irreducible with field discriminant −1439. Thus residual image S3, with transposition complex conjugation and induced integral real lattice as in protected controls. Rational torsion trivial and unique rational isogeny class are verified by exact PARI arithmetic. The absence of rational 2-torsion also follows from the irreducible cubic. The Neron modular-symbol normalization is the one of CURVE-106 and CURVE-119: unique isogeny class, optimal curve and semistable Manin constant one.

The companion Python proves analytic rank one and primitive P without a rank or height oracle. Duplication polynomials are
    F=A^4−4A²B²+8AB³+9B^4,
    G=4A³B+5A²B²+8AB³−4B^4.
The two polynomial Bezout identities in the replay, homogenized to degree seven in the two charts, give gcd(F,G)|1439 for coprime A,B and
    H^4/12978≤H_new≤22H^4
for H=max(|A|,|B|): in the chart of the larger coordinate use the corresponding identity with coefficient sum at most12978, then divide the output by its gcd (at most1439). The upper bound follows from the coefficient sums. Telescoping and five exact doublings prove 1.18<h(P)<1.21 in the divisor 2(O) convention. P reduces to the nonidentity point at2 and 2P is formal, so P is not twice a rational point. If P=nQ for odd |n|≥3, h(Q)=h(P)/n² and the same height lower bound force H(x(Q))<28. Exact coprime numerator/denominator enumeration gives only x=2, excluding proper division. This uses the rank-one conclusion below and trivial torsion.

For the real cubic 4x³+5x²+8x−4 its unique root r lies in (0,1); the derivative has negative discriminant and positive leading coefficient. The period identity of CURVE-107 with a=12r+5,b=12r²+10r+8 gives the exact monotone rectangle bounds 2.42<Omega<2.44. The sign-minus Mellin formula with 160 actual Hecke coefficients, c0=.1656<2pi/sqrt(1439)<.1657, outward-rounded rational exponential/rectangle bounds (step1/1024), and Hasse-divisor tail 4*.85^161/(161*c0*(1−.85)) proves 2.8<L'(E,1)<3.0. Therefore analytic rank exactly one and rational rank one and finite Sha by Gross–Zagier–Kolyvagin. Combining the actual sharper rational endpoints gives .9<L'/(Omega h(P))<1.1.

The negative fundamental discriminant D=−7 splits at2 and1439. Exact Neron-normalized minus modular-symbol sum gives twist central ratio 2, by the same Fourier and quadratic twist period convention as CURVE-119. The twist has rank zero; the free Mordell–Weil lattice over the quadratic field descends to Q by the odd-torsion conjugation argument of CURVE-80. The Gross–Zagier real trace formula thus gives L'/(Omega Reg)=m_H² with integer m_H, and the certified interval forces |m_H|=1. Hence the exact classical quotient is 1. The proof uses actual rank-one and twist inputs, not a numerical Sha prediction.

## 124. Base descent and base-only ordinary norm detector

The cubic field has class number one certified unconditionally by PARI bnfcertify. A basis modulo rational diagonal consists of the fundamental unit epsilon and the following three S-prime generators in X:
    epsilon=−69 X²/4−233 X/4+129,
    g2=−21 X²/8−137 X/8−110,
    g2'=5 X²/16+33 X/16+27/2,
    gN=−373 X²/8−2433 X/8−1956.
Their norms are 1,−2,2,−1439. The two dyadic generators are distinct degree-one primes, and gN generates the ramified prime at1439 (all checked). The cubic splits at2, with roots in order congruent to 72,216,219 modulo256. The final odd root corresponds to the connected rational point R: x=X/4 has valuation −2 and formal parameter −x/y=2 for a nonzero 2-torsion point. In bits (2,−1,5) on each branch, the actual normalized rows of the four global classes are
    [0,1,0 | 0,1,1 | 0,0,1]
    [1,1,0 | 1,0,0 | 0,1,0]
    [0,1,1 | 1,1,0 | 1,0,1]
    [0,1,1 | 0,0,0 | 0,1,1].
The ordinary descent at the odd I1 prime removes gN by its odd ramified valuation. Exact 2P=(25/64,−191/512) has parameter of valuation3, so v2(log_E(P))=2 and delta_loc=2 by CURVE-94. The full local 2-torsion has order4, hence base torsion has length exactly2 (it is bounded by delta_loc); P generates the free local quotient. Thus P and the two independent 2-torsion points generate the local Kummer group modulo2. Their rows (using the extended cubic Kummer formula) are respectively
    [0,1,0 | 0,1,1 | 0,0,1]
    [0,1,1 | 0,1,0 | 0,0,1]
    [0,0,0 | 0,0,1 | 0,0,1].
All have zero valuation bits and are independent. The two surviving global dyadic generators have independent valuation bits, so local Kummer membership removes both. The nondivisible P already supplies the remaining unit line. Hence dim Sel2=1 and Sha[2∞]=0 by the Kummer exact sequence, independently of the real quotient. c_1439=1, torsion trivial; classical 2-primary equality follows.

For strict residual joint detection over Q_infty, the odd place kills the ramified valuation bit of gN. At2 restriction kills exactly the class 2 in each branch, since the local cubic splits and the unique first quadratic layer is Q2(sqrt2). Delete the valuation bits of the three remaining global rows. On the first two branches the resulting sign and 5-bit matrix has rank three. Thus the base kernel of joint restriction is zero, and the pro-2 invariant argument with global residual invariants zero gives the infinite strict residual fine kernel zero. Consequently H_V=M_V is finite, and mu(K)=0 by coefficient reduction and compact Nakayama, as in CURVE-120. The actual dyadic invariant torsion is exactly V: ordinary sign and etale invariant bound in CURVE-88 give order at most 2^(t+1)=4, and all V already rational locally. Thus b=2, z=0 in CURVE-110; odd multiplicative depth1 supplies no torsion direction. No assertion that the integral fine kernel vanishes is made.

The base-only theorem of section122 now applies. At 1439 it removes gN by the ramified valuation row, regardless of the decomposition delay (v2(1440)−2=3). At2 the first two 5-bit rows are read directly from the displayed matrix: first branch (0,0,1), second branch (1,0,0). The common kernel is precisely the line of g2. Its ordinary simple-coordinate square class on the odd third root is −1, outside <2>. Therefore q=0 by CURVE-111, with no arithmetic in any nontrivial global cyclotomic layer. Degree conservation gives mu_alg=0, lambda_alg=b+z+q=2. This is independent of the analytic modular symbols.

## 125. Nonunit canonical height in the t=1 type and complete leading comparison

With Q=2P and m=v2(z)=3,k=1, d0=8, z=200/191, the exact residue z/d0=25/191 modulo16 is 7 and z/2 modulo16 is 12; log of 7 equals log of −7≡9, hence log≡8 mod16. Sum R≡4 mod16. The formal tail of CURVE-118 is divisible by 2^(2m−2)=16; thus the canonical literal divisor height satisfies v2(H_log(Q,Q))=3 and
    v2(H_log(P,P))=3−2=1.
The ordinary unit-root computation is unnecessary; this is the same integral-complement height convention as #1618. Therefore eta_ord=2t−2+v2(H_log)=1. In particular the t=1 and t=2 cases can have the same nonunit correction even though the canonical logarithmic height valuations differ by two. On the actual free global Iwasawa lattice given by CURVE-110, the nonzero height establishes the simple zero and the leading valuation formula CURVE-114 yields
    e_X=w+c+2t−2+v2(H_log)=1.
The exact Neron-normalized Hecke-stabilized ordinary measure with alpha²−alpha+2=0, alpha odd, full unaveraged sign pushforward has augmentation zero; at real quotient degree4 its reduction is U²+U³ and derivative is 2 modulo4. Therefore mu_an=0,lambda_an=2,e_an=1. The real quotient is 1, so
    (f_X'(0))=(F_E'(0))=(2),   (L'(E,1)/(Omega Reg))=(1),
    e_an−e_real=eta_ord=1.
Coordinate change adds v2(log5)=2, and removing the ordinary Euler factor subtracts 2t=2; the derivative valuation remains1 in the logarithmic coordinate after removal, unlike the t=2 examples.

We have now demonstrated exact nonunit correction in both ordinary types, and replaced extension-field residual norm witness searches on the strict-residual-injective lane by base-only arithmetic. No claim of exact integral fine kernel, full distinguished polynomial equality, full main conjecture, uniform real comparison, novelty or independent certification. The conditional source transport multiplier of #1622 remains open. A next substantive target is a curve with correction at least two, or the actual normalized analytic transport factor. Do not reconstruct global tower fields on the lane of section122 merely to compute q.

Evidence: exploratory bounded screening (negative first scan cf6bf563a0894d0a94b64df05f824a68 used a restricted model family not covering the t=1 case); candidate exact GP capture cb2fc7e0a7654d4881540d54b35fbcf8; exact base local matrix capture f3c920d42c8b43ee90b4c85d924cb9e5. Companion consolidated arithmetic replays bind the actual final basis, height residues and normalization. No independent certification.