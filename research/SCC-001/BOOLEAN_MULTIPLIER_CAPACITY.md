# SCC-001: Boolean multiplier reduction and higher-deficit capacity

Status: author-derived exploratory mathematics and finite exact regression, not independent adjudication, Lean certification, or novelty assessment. Extends [partition moment capacity](PARTITION_MOMENT_CAPACITY.md), [prefix fibre annihilator capacity](PREFIX_FIBRE_ANNIHILATOR.md), and [ordered feedback capacity](ORDERED_FEEDBACK_CAPACITY.md). Exact research base 6f2d8bed38271aa0d14244ef19f947a55a782e6f. One Boolean output, free affine operations, charged ANDs, unrestricted nonlinear reuse. No SAT separation or superlinear lower bound.

## 1. A Boolean normal form from exterior homology

Let f have degree d>=4 and highest exterior symbol H=sum of b disjoint degree-d volumes, with b>=2d. Additional independent coordinates and arbitrary lower-degree terms of f are permitted. Denote the exterior algebra by A. The sector contraction theorem of PARTITION_MOMENT_CAPACITY.md gives ker(H wedge -) in degree j<b equal to H wedge A_(j-d), with negative degrees zero. In particular H multiplication is injective on every degree below d. For a nonzero Boolean polynomial r of degree <d it follows that deg(fr)=d+deg(r), by taking the highest product symbol. The zero polynomial has degree minus infinity in all bounds below.

Fix an integer c with 1<=c and c+1<d. Suppose a Boolean polynomial g satisfies deg(g)<=2c and deg(fg)<=d+c+1. If deg(g)>c+1, put j=deg(g), G=[g]_j. The joint degree bound forces H wedge G=0 because d+j>d+c+1. Also j<=2c<b. By the homology identity, j>=d and G=H wedge R with R in A_(j-d). Lift R to a square-free homogeneous Boolean polynomial r_j of degree j-d. The replacement g -> g+fr_j strictly lowers degree; deg(fr_j)<=j and f^2=f, so the new f-product still has degree <=d+c+1 (since j<=2c<=d+c+1). The procedure terminates by strict decrease, giving the exact Boolean identity

$$
g=fr+s,\qquad \deg r\le 2c-d,\quad \deg s\le c+1.
$$

For 2c<d the r term is zero. If g originally has degree j>=d, the first cancellation has nonzero multiplier of degree j-d and all subsequent corrections have strictly lower degree. Thus deg r=j-d exactly. The pair is unique in the stated bounds: if f(r+r')=s+s' with nonzero r+r', its degree is d+deg(r+r')>=d by injectivity below d (2c-d<d), whereas the right side has degree <d. This holds for f+1 as well, which has the same leading symbol. In particular if g is supported on the one-fibre of f (fg=g), the remainder s vanishes: fs=s, and any nonzero such s of degree <d would contradict injectivity. The normal form is an exact Boolean lifting of the exterior annihilator relation; it does not require a general classification of higher-degree R. It is a mathematical characterization of the stated filtered space, not an efficient algorithm for succinct targets. Conversely any pair satisfying the bounds produces deg(g)<=max(2c,c+1)=2c and deg(fg)<=d+c+1, by idempotence. This is an equality of spaces, not just a one-sided approximation.

## 2. Absorption of a Boolean multiplier excludes high-degree gates

Assume additionally 3c<2d. Let u,v be Boolean polynomials of degree <=c and g=uv satisfy deg(fg)<=d+c+1. We prove deg(g)<d. Suppose otherwise. Section 1 gives g=fr+s with r nonzero, e=deg(r)=deg(g)-d<=2c-d. Boolean absorption gu=g gives

$$
f r(1+u)=s(1+u).
$$

The multiplier r(1+u) has degree <=e+c<=3c-d<d. If nonzero, multiplication by f raises its degree by exactly d, while the right side has degree <=2c+1. Therefore deg(r(1+u))<=2c+1-d, also valid if it vanishes. Since ru=r+r(1+u), deg(ru)<=2c+1-d. The same holds for rv. Idempotence of r now gives a second exact identity

$$
(ru)(rv)=rg=fr+rs.
$$

The left side has degree <=4c+2-2d. The right side has degree exactly d+e because deg(fr)=d+e and deg(rs)<=e+c+1<d+e. For d>=4 and integral c with 3c<2d we have c+1<d and 4c+2<3d: for d>=6 the latter follows from 4c+2<8d/3+2<=3d; for d=4,5 check c<=2,3 respectively. Thus the left side has degree <d, a contradiction. This uses actual Boolean absorption and idempotence, not a maximal-degree exterior product assumption for a gate with overlaps. No lower-degree corrections are omitted. If 2c<d the gate is already low by the elementary degree bound.

## 3. Eliminate the circuit and improve the rank bound

In the triangular representation of COMMON_FEEDBACK_RANK.md let kappa be the actual feedback rank and c=kappa+3-d. Elementary degree implies c>=1. The common moment inequality of PARTITION_MOMENT_CAPACITY.md gives deg(fh_i)<=kappa+3=d+c and deg(fg_j)<=kappa+4=d+c+1 for every feedback feature and actual multiplication gate. If c<ceil(2d/3), then 3c<2d. Injectivity of H multiplication below d implies each h_i has degree <=c or >=d: a degree e with c<e<d would force deg(fh_i)=d+e>d+c.

Use the largest-pivot ordered basis of the common feedback space. If a first h_i of degree >=d occurs, all earlier h have degree <=c. Every gate up through its pivot uses only earlier feedback features in its affine operands, so the operands have degree <=c. Section 2 and the gate moment bound force all these gates to have degree <d. Their affine combination h_i then has degree <d, contradiction. If no high feedback occurs, section 2 applies to every gate and the affine output has degree <d, again impossible. Hence

$$
\kappa\ge d-3+\left\lceil\frac{2d}{3}\right\rceil,
\qquad d\ge4,\quad b\ge2d.
$$

The bound approaches 5d/3 rather than the preceding 3d/2, with a growing additive difference. It concerns the actual shared feedback rank in arbitrary circuits computing f, not a separately optimized representation. This proof does not enumerate possible multipliers or circuits. It is still only a linear bound in d and thus in the number of input bits. It does not assert a general conservation law for cumulative acquisition cost.

## 4. Strict ordered spectral exclusions

Use the bent family f(x,y)=x dot y + sum of b disjoint degree-d monomials in y, x,y each m bits, m>=bd. Summing over x proves normalized Walsh coefficients have magnitude 2^(-m), and the leading symbol is the required disjoint-volume H (spectators in its exterior algebra are permitted). At t=m+s gates, the ordered spectral threshold K_ord(s) of PREFIX_FIBRE_ANNIHILATOR.md bounds kappa above. For d=15,b=30,m>=450,s=5 the old rank demand 21 is compatible with K_ord(5)=21, but the new demand 22 is not. Thus C_times(f)>=m+6. For d=18,b=36,m>=648,s=6 the old rank demand 25 is compatible with K_ord(6)=26, but the new demand 27 is not. Thus C_times(f)>=m+7. These are strict improvements over the specified previous ordered-spectral plus rank tests, not over every known lower bound. Exact rational threshold arithmetic in replay also finds further separating pairs for s=7..12. Pad smaller circuits with zero products to exclude them at the same budget. A direct implementation uses at most m+b(d-1)<=2m gates, so the examples are linear lower bounds. No error-tolerance claim is made for this new absorption argument.

## 5. Local boundary and next mathematical obligation

The cutoff 3c<2d arises because r(1+u) can have degree >=d at larger c, so the exact degree increase under multiplication by f is no longer guaranteed. This is a limitation of the proof, not evidence that an implementation exists at that cutoff. A genuine local compatibility fixture is available at c=d-1: choose u as a product of the first d-1 variables of one block and v as its remaining variable. Then deg(g)=d, deg(fg)<=2d=d+c+1, and both operands satisfy deg(fu),deg(fv)<=d+c. Thus the low-degree gate and moment hypotheses alone do not exclude every high gate all the way to c=d-1. This is not a global realization of the target at the corresponding rank budget.

Section 1 also gives a two-sided division principle. For w of degree j< b supported on either Boolean fibre of f, the same homology reduction yields w=q r with q=f or q=1+f respectively, deg(r)<=j-d (zero if j<d): every supported remainder remains supported, its leading symbol is annihilated by H, and no nonzero supported polynomial of degree <d is possible. For j<2d the multiplier is unique by injectivity below d. In the higher-deficit case the absorption multiplier r(1+u) may no longer have degree <d; instead the equation f r(1+u)=s(1+u) can be reduced on both fibres, with a complementary correction in (1+f). The next substantive task is to retain and charge these complementary corrections in a simultaneous filtration across gates, or prove a precise ceiling for that relaxation. No extension of the degree-injectivity argument beyond its stated range is implied. The current bound grows linearly with d and cannot supply a superlinear SAT demand by itself.

## 6. Exact finite replay

Run python3 research/SCC-001/boolean_multiplier_replay.py (standard library, seeds 202612035..202612037). Sparse square-free Boolean ANF arithmetic retains all overlap terms, while exterior multiplication and sector contraction are separate operations. Includes 1,350 normal-form and supported-fibre cases with arbitrary seeded lower terms, 3,495 degree-reduction steps, 450 exact unique-pair recoveries, 9,383 actual Boolean product checks (1,095 high-degree rejections and 8,288 low-degree cases), 13 local boundary fixtures, 1,188 sparse exterior injectivity checks, 12 exact ordered spectral thresholds and 17 separating parameter pairs. The sparse regression is not a random search for a proof or enumeration of the full large input cubes. Final preflight capture fbe8be49548843b89988bc28df31e5a2; script SHA-256 cc26df3d1abd8a53c1d913d232b1dc542f413877a1b14c5af2159b92a8d2812c. An initial replay passed; the final replay explicitly asserts the normal-form input degree cap as well. The general proof uses the displayed homology and exact Boolean identities. No independent adjudication, Lean certification, novelty assessment, unrestricted SAT separation or efficient general evaluator.

Boundary: EXACT_BOOLEAN_MULTIPLIER_NORMAL_FORM__DOUBLE_ABSORPTION_HIGHER_DEFICIT_EXCLUSION__FIVE_THIRDS_FEEDBACK_DEGREE_BOUND__TWO_SIDED_COMPLEMENTARY_CORRECTION_OPEN.
