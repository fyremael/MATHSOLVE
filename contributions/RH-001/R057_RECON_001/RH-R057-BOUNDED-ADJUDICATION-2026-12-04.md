# RH-R057 — bounded legacy return adjudication

Status: accepted bounded evidence, with explicit rejections; no certification, theorem activation, or endpoint extension. Reviewer: ChatGPT/GPT-6.2, non-authoring logical pass over the locked returns #1006 and #1007; independence strength not adjudicated. The original worker artifacts and intake receipts remain unchanged. The historical R080 synthesis in PR #1122 is incorporated without re-adjudicating its mathematical claims.

## Verifier

Recomputed the four sextic polynomials by exact symbolic integration of the norm, mass, triangular jump form, log potential moments and kernel term. For a monomial x^i y^j the triangle integral over -1 <= y <= x <= 1 is the integral of x^i [x^(j+1)-(-1)^(j+1)]/(j+1) over [-1,1]. Expanding the difference quotient polynomial before integrating gives the H coefficients; the log-potential rational moment is 2/(2k+1) times the sum of reciprocals of odd integers from 1 to 2k+1, and the common log(2) term cancels. All four resulting polynomials match WP-A exactly.

For the R054 objective T at a=9/50 the protected quartic gives 66431246138309/43299831093750. The positive sextic at (c,d,e)=(13/20,-2/25,-1/1000) gives 12347099991757671149/8047832510999531250. The gain is 43598399462419507/76623604952286322734375, strictly between zero and 10^-6. Its minimum is 269/1000. The second positive quartic (16/25,-9/100) gives 740305847537/482530846875; gain 1445048811517/4134768913733906250. Both quartic minima are 27/100. These are exact fixed-objective comparisons, not global optimizer certificates.

For W=1-log(1-u^2), R051's sufficient rank-one condition is integral 1/(W-lambda) <= 1. At lambda=17/50, sigma=1-lambda=33/50. The geometric tail bound for -log(1-z), using s=z/(2-z), is 2 sum_{j=0}^{19} s^(2j+1)/(2j+1) + 2s^41/[41(1-s^2)]. Exact rational right-endpoint sum using 255 interior points on a 256-panel grid and floors at scale 10^6 gives 256666725, hence a strict integral lower bound 10266669/10240000 > 1. The integral increases with lambda, so this sufficient method cannot establish an odd bonus >=17/100. This is not a true operator upper bound.

First-prime absence through a<=1/5 follows from 2a<=2/5<693/1000<log(2). The R054/R055 slope certificate is only through t<=9/25, with its hypotheses retained.

## Adversary and disposition

WP-A: accept finite symbolic formulas, explicit sextic trial and sufficient-method obstruction; reject global polynomial saturation and unverified optimizer claims. A small gain in two finite spaces cannot bound higher-degree spaces.

WP-B: accept exact finite comparison, sufficient-method obstruction and first-prime separation. Correct the conflicting label sigma=17/50: the computed integral uses sigma=33/50 and lambda=17/50. No implication about a stronger remainder theorem or actual operator failure.

Both assigned reconnaissance timeboxes can close as evidence-only. R057 stays unclaimed, with no endpoint micro-tuning or activation. Reusable residuals are multi-rank coercivity and a new structural remainder argument. The R080 actual-family C4/C5 and source-pinned scan remain research residuals; do not confuse closing the worker return with proving them.

Replay capture d1c0263e534a428291774950a0db07b3, recomputed from the protected source formulas, not the worker's embedded script. No independent certification is asserted.
