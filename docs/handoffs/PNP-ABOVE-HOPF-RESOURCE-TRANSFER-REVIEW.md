# PNP-ABOVE external review: Hopf compactification and resource-faithful transfer

Date: 2026-12-09. Steward-authorized bounded external assessment; author-side mathematical derivation, not certified, not a change in campaign lifecycle or claim status. Parent: grandchallenge/MATH-PROGRAMME#162. Related: grandchallenge/MATHSOLVE#1309. Preserve the active SCC constructive SAT objective; this is a supporting false-proof/transfer-barrier case, not a new primary lane.

## Source and claim boundary

Nielsen and Semita, *P = NP in Logic*, public author listing https://philpeople.org/profiles/1102386/publication_attributions?order=viewings&page=2 (section headed P = NP in Logic, accessed 2026-12-09); linked record https://philpapers.org/rec/NIEPND. The public abstract describes StandardTM_compact_discharge as a theorem with parameters and asserts discharge of geometric and boundary hypotheses. The linked full record and https://philarchive.org/rec/NIEPND could not be retrieved in this session. No exact manuscript bytes, Lean source, toolchain or replay acquired; no source-locked adjudication of the concrete encoding is claimed. The supplied abstract is the review target. Do not conflate the earlier Property (T) version with this holonomy version.

## Exact compact transfer criterion

Let X be any set, r:X -> N a finite-valued budget rank, i:X -> F a map with dense image into compact Hausdorff F. Define B_k={a:r(a)<=k}, E_k=closure_F(i(X\\B_k)), V_k=F\\E_k. Then E_k are nested closed and V_k are nested open. If x=i(a) belongs to V_k, necessarily r(a)<=k. V_k is the largest open subset of F with this sound pullback property. Indeed, every sound open W avoids i(X\\B_k), hence avoids its closure. Consequently the following are equivalent:

1. There exists K with r(a)<=K for every a in X.
2. The intersection of all E_k is empty.
3. The V_k cover F.
4. There exists a nested open cover W_k of F with i^{-1}(W_k) subset B_k.

Proof: (1) makes E_K empty. (2) and (3) are complements. Compactness and nesting give a single V_K=F in (3), proving (1). The maximality property gives (4) => (3); V_k supplies (3) => (4). No injectivity is needed. At each x, the local obligation is existence of a neighbourhood and a single finite bound on every encoded instance there, not assignment of a finite rank to x itself.

For a fixed sound universal verified search with budget k(n+1)^k, monotone in k>=1 and uniform effective simulation, bounded rank on satisfiable inputs gives a polynomial SAT decider by truncating search and rejecting if no verified witness is found. Conversely, a polynomial SAT decider gives a polynomial witness finder by self-reduction and an appropriately polynomial-overhead universal search gives bounded rank. The simulation and encoding concordance remain obligations in the concrete paper.

## Explicit Hopf/holonomy countermodel

Let X=N_{>=1}, r(n)=n, and x_n=(cos(1/n),sin(1/n)) in the unit sphere of C^2; let x_*=(1,0). F={x_n:n>=1} union {x_*} is compact, as a convergent sequence with its limit. Use the ordinary Hopf map S^3 -> CP^1. Distinct x_n have distinct base points. The stabilizer in U(2) of the base [1:0] is the diagonal torus T^2.

On H=l2(N_{>=1}), define rho(z,w)e_m=z^m e_m. This is a strongly continuous unitary representation (finite-support approximation); its nonzero-charge invariant space is zero. Choose alpha=arccos(1/3), hence alpha/pi irrational by Niven's theorem. The torus element (exp(i alpha),1) fixes no nonzero vector: each coordinate m>=1 has exp(i m alpha)!=1. If actual Hopf connection holonomy is desired, the standard Hopf connection has nonzero curvature and continuous small-loop holonomy; oriented spherical cap loops realize any prescribed phase modulo 2pi by their enclosed curvature flux, based at [1:0]. The countermodel needs only the irrational rotation property, not the authors' specific incidence-derived loop.

The normalized Haar average of rho is the zero operator: each matrix coefficient on the canonical basis integrates to zero, and boundedness extends the calculation by density. Equivalently all positive integer charges are annihilated, including arbitrarily large charges. Assign the n-th instance to charge n. The boundary representation therefore has zero averaged spectrum and irrational rotation, yet E_k={x_n:n>k} union {x_*} and V_k={x_1,...,x_k}. Every stage is relatively open, nested, and its pullback equals B_k. No sound open stage contains x_*, and the persistent high-rank locus is exactly {x_*}. Even defining boundary charge zero does not make it locally bounded. Thus compact Hopf ambient geometry, integer charge labels, irrational boundary rotation and vanishing Haar average do not imply local boundedness or a sound open cover.

This is an abstract countermodel to the sufficiency of those properties, NOT a construction of superpolynomially hard SAT instances, NOT a refutation of all possible SAT-specific geometric hypotheses, and NOT a proof of P != NP. The countermodel deliberately has a freely chosen rank. The missing transfer must exclude it by a genuinely additional property of the actual SAT encoding, established without importing the desired bound.

## Review obligations and acceptance

A. Retrieve exact manuscript revision and Lean files; hash bytes, lock toolchain/Mathlib revision and source locations. Until obtained, source adjudication is blocked.
B. Print full signatures (including implicit/typeclass parameters), unfold PEqNP, StandardTMModel, SATEncoding, CompactClosure, HopfCharge, ContractionSpectrum, boundary non-escape and stage definitions; audit every field and concrete constructor. Compare with PNP-001 machine/encoding/uniformity lock. Report which arguments remain open after full application. Absence of custom axioms does not discharge explicit hypotheses.
C. Locate the exact proof of sound pullback, relative openness and boundary coverage for the *same* stages; determine whether any premise already entails emptiness of the persistent high-rank locus via the transfer criterion. Specifically test whether a spectral statistic controls all approaching ranks, not only the limit representation or averaged charge.
D. Audit the incidence-to-angle construction for all actual boundary points, continuity/limiting behaviour, irrationality hypotheses, the exact group and representation, and the step from Haar annihilation to finite charge. Annihilation alone is falsified above.
E. Independently replay the source and formalize the abstract criterion and countermodel, preserving their restricted scope. Record exact-head evidence, applicable specialist adjudication and protected admission. Do not advertise an unconditional SAT resolution absent fully discharged premises and model concordance.

## GCL research principle and provisional position

A transformation that simplifies a representation must preserve and demonstrably simplify the original computational obligations, not merely erase their representation. For a purported compression, require a sound resource transfer contract and account for encoding, representation construction, access, precision and extraction costs where applicable. Nonconstructive existence of a fixed polynomial exponent is not itself a defect; the missing proof of its existence is.

The published abstract supports a valid conditional compactness step, but does not establish the necessary local resource bound. Haar annihilation is insufficient in general. GCL does not accept the abstract as an established resolution of P versus NP. Maintain openness to a concrete additional SAT-specific transfer theorem; no source-level allegation beyond the evidence. No certification, novelty, public claim promotion or change to the SCC primary objective is authorized by this record.
