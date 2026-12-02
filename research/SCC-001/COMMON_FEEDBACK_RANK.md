# SCC-001: common feedback rank and dense spectral residues

Status: exploratory author-derived propositions and exact finite regression, not independent adjudication, Lean certification or novelty claim. Continues ROBUST_PACKET_RESIDUE.md (#1387), COMMON_PACKET_INCIDENCE.md (#1361), SPECTRAL_STRATA.md (#1357). Protected base d26027cdd73d17e1c4498e2ae2716883476a2aec. One Boolean output, unrestricted AND reuse, free affine operations. The joint constraint below uses the common triangular flag matrix itself; independently assigned packets need not obey it.

## 1. Feedback rank controls degree

Write a t-AND circuit as g_j=(a_j(x)+alpha_j dot g)(b_j(x)+beta_j dot g), where a_j,b_j affine and alpha_j,beta_j in F2^t supported strictly before j. Output F=l(x)+c dot g, l affine. Define D as the t-by-2t matrix with columns alpha_j,beta_j (equivalently the common spectral flag equation a(b)=c+Db, using b for lifted frequency). Put U=im D, kappa=dim U. Choose an echelon basis u_1,...,u_kappa with strictly increasing largest nonzero indices p_i. Such a basis is obtained by binary elimination with largest-index pivots. Any element of U supported strictly before j has expansion using only basis vectors with p_i<j: the largest pivot among nonzero summands cannot cancel.

Define h_i=u_i dot g. Each g_j is a quadratic polynomial in x and h_i with p_i<j. Hence h_i, a sum of gates with indices <=p_i, is a quadratic polynomial H_i(x,h_<i). Output F is a quadratic polynomial R(x,h_1,...,h_kappa). Both statements concern total degree, with repeated Boolean variables reduced using z^2=z. This is an exact triangular representation, not a freely chosen quadratic system.

Eliminate h_kappa,...,h_1 in reverse order. Each polynomial is multilinearized before substitution, so substituting a degree<=2 expression for one variable increases total degree by at most one: every monomial involving that variable loses one factor and gains at most two. Therefore
    deg F <= kappa+2.
This proof allows affine output and arbitrary fan-out. It also gives degree<=2 for no feedback. The bound is sharp for a chain of t products computing a monomial on t+1 distinct inputs: kappa=t-1, degree=t+1. It is the same D that appears in the reverse spectral recursion, not a separately optimized feedback graph. A smaller feedback representation for the same target need not be available at a given gate budget.

## 2. Dense low-order residues constrain the SAME rank

Let the input dimension be r>=1, and M:F2^(2t)->F2^r the transpose common operand projection, with rank q (not assumed surjective). Let K=ker M, J=D(K), and e=rank D-dim J. The map b->Db+J descends to a rank-e linear map on im M. Every label A with packet exponent <=s satisfies |A|>=t-s; by the common incidence equations its projected support lies in the syndrome class A+c+J, shifted by the affine output frequency. The number of candidate labels is at most
    Mts=sum_(j=0)^min(t,s) binomial(t,j).
All these classes are in the single affine image of M. Each possible class has exactly 2^(q-e) points in that image. Consequently the support of bit s of Z=2^t W_F is contained in the union of at most Mts such classes. Higher exponent packets do not contribute to the residue modulo 2^(s+1), including negative signs. If rho_F is the uniform density of that bit,
    rho_F <= min(1, Mts * 2^(q-e-r)).
The formula remains valid for noninjective operand maps, cancellations, vanishing packets and affine shifts. For rho_F>0 it follows that e<=q-r+log2(Mts/rho_F). Since dim J<=2t-q,
    kappa <= 2t-r+log2(Mts/rho_F).                 (1)
The unknown q cancels: missing control dimensions cannot evade the bound. This uses a shared quotient of the active labels, not merely independent packet shape or the sum of packet support sizes. In particular combining (1) with section 1 eliminates D and M:
    deg F <= 2t-r+2+log2(Mts/rho_F).              (2)
A stronger label count follows because all actual flags belong to c+U, an affine kappa-dimensional subspace of F2^t. Select kappa coordinate positions giving an injective projection on U (a full-rank minor of any basis matrix). Labels with <=s inactive bits project to strings with <=s inactive bits on those positions. Thus there are at most B(kappa,s)=sum_(j=0)^min(kappa,s) binomial(kappa,j) such labels. Each fibre of D has 2^(2t-kappa) lifted points. Every frequency with a nonzero bit s is the image (plus the affine shift) of at least one point with such a label, so
    rho_F <= min(1, 2^(2t-r-kappa) B(kappa,s)).       (3)
This also follows by replacing Mts by B(kappa,s) in the quotient-syndrome estimate. It is valid even if the affine label space does not contain the all-active label. The function 2^(-kappa)B(kappa,s) is nonincreasing in kappa: by Pascal's identity the next value is the average of the present binomial lower-tail probabilities at s and s-1 (zero at negative cutoff). In particular combining with section 1, for any independent degree demand d0>=2, kappa>=d0-2 forces rho_F<=2^(2t-r-d0+2)B(d0-2,s). This is a further target-only bound, eliminating the unknown rank without solving for it. No claim that these necessary inequalities are sufficient. At s=0, a dense odd residue severely limits feedback and hence degree, even if all individual coefficient magnitudes meet their allowed dyadic precision.

## 3. Robust target-only inequality

Let f have Walsh granularity gamma, r inputs, odd-mask density rho, and let an ideal t-gate circuit F disagree with f with probability <=E (also the local residual model of #1385). Require t>=gamma and set s=t-gamma. From #1387 the frequency disagreement between the target odd mask and bit s of 2^t W_F is <=4E*2^(2t-r). Thus set
    rho0 = rho - 4E*2^(2t-r).
When rho0>0, equation (2) forces
    deg F <= H=floor(2t-r+2+log2(Mts/rho0)).
In particular D_H(f)<=E, where D_H now denotes distance of the ORIGINAL target truth function to binary degree-H polynomials on its input domain, not distance of its spectral residue. If H<0 no circuit can have rho_F>0; if H>=r the degree test is vacuous. Certified lower bounds on the target odd density and on its original polynomial-approximation distance suffice, independently of any hidden decomposition. A lower bound on rho can be obtained by counting certified odd entries and dividing by 2^r; all unmeasured entries may be ignored. This method may be inefficient for a general succinct target, and no such efficiency is asserted. The two tests constrain opposite sides of the Walsh transform through the same common D.

## 4. Linear additive improvement for the MOD3 family (self-contained)

Reuse the explicit family f_m(x,z;u,b)=x dot u+zb S(u) of #1357 and #1387, S(u)=1_(wt(u) not 0 mod 3), r=2m+2, gamma=m+1, and odd mask O_f(a,v)=S(a's first m coordinates). Its density rho>=1/2 (pair the inputs differing in the first bit; at most one of each pair has weight 0 mod 3). Its elementary maximum lower bound is gamma, and the family has a uniform <=4m+2 gate implementation, as proved in #1357.

The exact algebraic degree of S is the largest j<=m not divisible by 3. For j>=1 the ANF coefficient of each j-element support is the parity of S on that coordinate subcube. Work over F4 with a primitive cube root omega. The indicator of a weight w divisible by 3 is 1+omega^w+omega^(2w) in F4, taking values in F2. The parity of the constant function on a j-cube is zero. Summing the indicator gives (1+omega)^j+(1+omega^2)^j=omega^(2j)+omega^j, equal to zero precisely when j is divisible by 3 and one otherwise. The constant coefficient of S is zero. Therefore deg S>=m-1, and deg f_m=deg S+2>=m+1 for m>=2, with no cancellation from the disjoint quadratic x dot u.

Take m>=40, s=floor(m/7), t=m+1+s. If a circuit with <=t gates computes f_m, pad it with zero products to t. Equation (2) with rho_F=rho>=1/2 gives
    deg f_m <= 2s+3+log2 Mts.
For x=1/8 the binomial expansion shows Mts <= 8^s (9/8)^t, since x^j>=x^s when j<=s. Since (9/8)^5<2, log2 Mts <3s+t/5. Consequently
    deg f_m < 5s+t/5+3 <= 33m/35+16/5 < m+1   (m>=40).
Contradiction. Hence every exact implementation has
    C_times(f_m) >= m+2+floor(m/7), for m>=40.
For a sharper constant apply (3) instead. Since deg f_m>=m+1 we have kappa>=m-1, and for x=1/5 the binomial bound gives B(kappa,s)<=5^s(6/5)^kappa. At t=m+1+s, rho_F<=20^s(3/5)^kappa<=20^s(3/5)^(m-1). Now m>=132, s=floor(m/6)=a>=22 and m=6a+b, 0<=b<=5. The upper bound is at most (5/3)*(14580/15625)^a<1/2: the ratio is below one and the last strict inequality at a=22 is the integer inequality 10*14580^22<3*15625^22. This contradicts rho>=1/2. Hence the stronger self-contained estimate
    C_times(f_m) >= m+2+floor(m/6), for m>=132.
Both estimates are linear additive improvements over gamma=m+1, rather than the predecessor logarithmic improvement. It does not imply a superlinear lower bound as a function of the total 2m+2 input bits. The explicit constants 1/7 and 1/6 are chosen for short binomial estimates, not asserted optimal. The external approximation theorem is NOT used in this exact result.

## 5. Robust improvement at subexponential loss

For approximate implementations the exact degree of f_m alone is not a robust demand measure. Use the uniform F2 polynomial approximation theorem of Smolensky for MOD3 (as stated in S. Srinivasan, On Improved Degree Lower Bounds for Polynomial Approximation, FSTTCS 2013, DOI 10.4230/LIPIcs.FSTTCS.2013.201, publisher abstract https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2013.201 ; verified statement, not a reconstruction of the external proof). There exist c,delta>0 such that for sufficiently large m every degree<=c sqrt(m) polynomial disagrees with S on >=delta of uniform inputs. Fixing z=b=1 and each x, subtract the affine x dot u (degree bound >=1); hence D_H(f_m)>=delta/4 for 1<=H<=c sqrt(m).

For sufficiently large m let s=floor(c sqrt(m)/(4 log2 m)), t=m+1+s. If E < min(delta/4,4^(-s)/16), the residue bound gives rho0>=1/4. Using Mts<=(s+1)t^s and t<=2m, the degree ceiling of section 3 is at most
    2s+4+log2(s+1)+s(log2 m+1)
      = s(log2 m+3)+log2(s+1)+4 <= c sqrt(m)
for sufficiently large m. The approximation lower bound contradicts E<delta/4. Therefore at this loss threshold at least m+2+s gates are necessary. This uses the primal approximation of the original target instead of approximation of its spectral bit mask. It tolerates subexponentially small error and excludes slack of order sqrt(m)/log m, not the predecessor O(log m) slack. At a fixed inverse-polynomial error threshold, one may instead take s=floor(A log2 m) for any fixed A>0 and E<min(delta/4, m^(-2A)/16), obtaining the corresponding logarithmic slack. Constants/onset of the robust claim depend on the external theorem. No numerical claim for moderate m or arbitrary constant error.

## 6. Exact finite replay

Run python3 research/SCC-001/common_feedback_rank_replay.py. Seed 120226. Verifies 356 projected circuits on one through six gates, 95 rank-deficient maps, 21,036 independently reconstructed feedback evaluations, 1,663 bit-density comparisons and 7,928 candidate label-class counts. Tests the common quotient syndrome, exact Gauss packet reconstruction, information-set counting, eliminated rank inequality and degree bound. Random lossy fixtures give no positive robust density margin; five explicit bent-function perturbations on affine flats supply genuinely nonvacuous lossy tests, including an increase in target degree. Nine chain calibrations attain the feedback degree bound. Checks 15 MOD3 ANF tables, 381 integer linear-exclusion inequalities and 4,096 binomial monotonicity comparisons. Both new replay and predecessor robust packet replay pass, capture 83c65ab1403d4d968a8ac459cc6b380c. Initial combined write exceeded command limit and was recovered by split writes. Finite regression, not independent mathematical attestation or proof of asymptotic statements.

## 7. Boundary

Dense low-order spectral residues force low rank of the SAME triangular feedback space that governs primal degree. Eliminating that rank gives a genuine target-only joint constraint. It is sensitive to common flag incidence, which the independent-packet relaxation of #1361 does not retain. Its slack dependence still becomes vacuous at sufficiently large linear budgets, and its robust version amplifies errors by 4^s in the balanced regime. No superlinear bound, generic efficient estimator, independent adjudication, Lean certification, novelty assessment or SAT separation is claimed. The successor is to constrain richer primal features of low-rank feedback (e.g. coefficient incidence after reverse elimination), and/or exploit the rank/profile across nested triangular suffixes instead of just total rank; an unrestricted superlinear demand would need a bound that survives large slack.

Boundary: COMMON_FLAG_FEEDBACK_RANK__DENSE_RESIDUE_TO_PRIMAL_DEGREE__EXPLICIT_LINEAR_ADDITIVE_GAIN__ROBUST_SQRT_SLACK__LARGE_SLACK_PROFILE_OPEN.
