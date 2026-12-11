# SCC finite calibration: rank-five exceptional-cell packet rigidity and relaxation witness

2026-12-11 UTC. Direct SPS continuation of DET3_SEVEN_GATE_GAUSS_RIGIDITY.md, DET3_SEVEN_GATE_MIXED_RADICAL.md and DET3_SEVEN_GATE_RANK4_EXCEPTIONAL.md. Inspection base 9b36fac2103276f4df64503efe53492e69b556f7. This is a bounded research result, not an exact seven-gate exclusion. The internally established determinant interval remains [7,8]. We narrow the last feedback-rank sector with intersection dimension three, and provide an exact adversarial witness explaining why local packet fitting alone cannot complete the proof.

## 1. Actual sector and amplitude alternatives

For a hypothetical seven-AND determinant circuit use the exact common lift of the preceding work. The frequency projection M has rank nine on fourteen operand coordinates, its kernel K has dimension five, the triangular feedback map D has rank five, K0=K intersect ker D has dimension three, and J=D(K) has dimension two. The eligible labels lie in an affine five-flat in six label coordinates. Its eight J-cosets define parallel six-dimensional syndrome cells, with four eligible labels in each. After absorbing the affine output frequency translation and constant sign, the exceptional cell is a linear six-space W through zero.

Divide the scaled spectrum by four. The exact signed target T is 11 at zero, 3 at rank one, -1 at rank two, and 1 at rank three. Every Gauss packet of nonempty support in a cell has magnitude a power of two, a quadratic sign on its affine support, and normalized magnitude 2^(a-2), with support codimension at most 2a-3. Here a=w+n-r, w is label weight, n=3-p is the residual lift dimension, p is the rank of the zero-pair coordinate restrictions on K0, and 2r is the residual polar rank. All amplitudes are integers since a>=2. Call the magnitude-one packets low; their supports are full or affine hyperplanes. Their support indicators XOR to one. At zero at least one packet has magnitude >=4, and there are one, two, or three nonempty lows in the cell. The one-low case is not decided in this tranche.

## 2. Exact two-low sign law

Suppose there are two nonempty lows on the exceptional cell. They are complementary halfspaces with a common nonzero linear normal. At zero their combined signed contribution is a unit. Both other packets must contribute, since a signed unit plus a signed power of two cannot equal eleven. Their magnitude pairs are exactly (2,8), (4,8), (4,16), by the arithmetic of DET3_SEVEN_GATE_RANK4_EXCEPTIONAL.md section 4.

For magnitudes (4,8) or (4,16), every rank-two or rank-three point has both high packets absent, because every nonempty signed contribution from these magnitudes together with a signed unit has absolute value at least three. The smaller high packet must be present at every rank-one point, since the unit and the larger high alone cannot give three. It is also present at zero. Thus its support is EXACTLY the rank-at-most-one set of W. In particular this set must be a linear subspace, because the support is affine and contains zero. The two high packets vanish modulo four. The bit-one cubic symbol of T must therefore be divisible by the common halfspace normal of the lows: each signed unit's bit-one contribution is its affine indicator times a quadratic sign, and the two disjoint halves have no carry. Thus one additional linear restriction of W must suppress its cubic. The exact census below excludes this possibility in every orbit where the rank-at-most-one set is a subspace.

For magnitudes (2,8), the eight packet must be supported solely at zero, since its magnitude minus the other maximum three is five, above all nonexceptional magnitudes. Its sign at zero must be positive. The two packet must contain zero and all rank-one points. Denote its support by F. It is linear, contains the span L of rank-one points in W, and has dimension at least three by the Gauss codimension bound. Its sign is forced by T, including at zero: its negative-sign bit on F is exactly the rank-two indicator. Write r2 for that indicator and rge2 for the rank-at-least-two indicator on W. The negative-sign bit of the unique active low, as a function on W, is forced to be

$$
s=r_2+1_F r_{\geq2}
$$

over F2. At zero and rank one the low is positive. At rank two in F the middle is negative and low positive; at rank three in F the middle is positive and low negative. Outside F the low supplies T by itself. These are all the cases. Therefore the following is a necessary exact relaxed condition: r2 restricted to F must have degree <=2, and s restricted to BOTH halves of one nonzero linear normal must have degree <=2. Conversely these conditions suffice to represent every signed value of T on W by four individual affine-support quadratic-sign packets, with the required amplitude/codimension bounds. They do not suffice to construct a common lift or an actual circuit.

## 3. Complete six-space census

Enumerate all 788035 three-dimensional covector spaces in the nine-dimensional binary matrix space. Their annihilators are exactly the possible W. The C++ stage represents each space by its seven sorted nonzero vectors and uses invertible elementary row additions, column additions, and transpose to enumerate the complete orbits. These generators preserve determinant; on annihilator spaces their inverse-transpose actions also preserve it. There are 68 orbits. No arbitrary GL(9,2) change of coordinates is used in the orbit reduction.

The Python replay computes each representative's exact rank strata and mixed cubic, using the preceding rank-four helper. Only three orbits have a rank-at-most-one set that is linear. Their canonical constraint basis representatives are (10,84,163), (10,20,35), (84,163,286), in row-major binary encoding. For every one of the 63 nonzero normals of each six-space the restricted cubic is nonzero. All (4,8) and (4,16) cases are thus excluded. The enumeration does not assume the rank-one span is large.

For (2,8), enumerate every possible linear F of dimension at least three containing L by unique reduced-echelon bases. There are 2800 such F across representatives, 838 with quadratic middle sign, and 52794 candidate halfspace partitions tested. Exactly 155 support/normal pairs survive, in precisely five of the 68 orbits:

| Constraint representative | Orbit size | Surviving pairs in representative |
|---|---:|---:|
| (1,10,68) | 294 | 7 |
| (1,10,84) | 882 | 1 |
| (10,68,161) | 1176 | 11 |
| (10,84,163) | 2352 | 24 |
| (84,163,286) | 192 | 112 |

Each surviving pair is checked on all 64 points against the full signed target, not only bit one. The counts of pairs are per canonical representative, not counts of actual circuits or inequivalent packet decompositions under its stabilizer. The exact relaxation has solutions, so purely local amplitude/support/sign arguments of this form cannot prove the whole sector impossible.

### Explicit adversarial packet fit

Take the constraint representative (1,10,68), with frequency basis (256,128,68,32,16,10). Use six coordinates in this basis, numbered zero through five. Integer masks denote coordinate vectors or Boolean monomials, as appropriate. Let F have coordinate basis (1,2,8,16); the middle has magnitude two. The low halfspaces use normal mask 4, with ordered direction basis (1,2,8,16,32) and affine offsets 0 and 4. Their negative-sign ANFs have respective monomial masks (16,17) and (0,8,17,18,20), where mask zero means constant one. The middle negative-sign ANF in the ordered F basis is (6,9). The fourth packet is +8 at zero and absent elsewhere. All four supports are affine, of respective codimensions 1,1,2,6, and all signs are quadratic or lower on their supports. They obey the necessary Gauss bounds 1,1,3,7. Direct signed addition gives T at every point of W. This is a negative control for the isolated-cell relaxation, NOT a seven-gate construction: no common K0, feedback rowspace, flag translations or phase has been asserted.

## 4. Three-low reduction: forced sign cover and common label flat

With three low packets and one high, eleven at zero forces all lows positive and the high equal +8. The high is supported only at zero. At every rank-one point the three lows must all be present and positive; hence all their affine supports contain L. On L their signs are quadratic and the carry is constant; the determinant cubic on L must vanish.

The exact 68-orbit census finds 21 representatives with cubic zero on L. For each of those the rank of every matrix in L is at most two (checked as a separate finite fact; zero cubic alone does not imply singularity in general). On L the negative-sign bits q1,q2,q3 of the three low packets vanish on rank-at-most-one matrices and must have exactly two ones at each rank-two matrix. Consequently q3=q1+q2 and

$$
q_1\lor q_2=1_{\mathrm{rank}=2}
$$

on L. This is a simultaneous quadratic cover obligation, not three independent sign fits. Enumerate the full linear space of quadratic functions vanishing at the rank-at-most-one points, by binary elimination of their evaluation matrix. Exhaustively test 6339 ordered pairs of these functions across representatives (the count includes the entire pair space even when a witness exists). Two more orbits are excluded: (1,2,12), and (1,2,4), the latter being the row/column compression space. Thus 19 orbits survive this necessary span test. We do not assert that their low signs can extend consistently off L.

We can also force the common eligible label flat. The label weight argument of DET3_SEVEN_GATE_RANK4_EXCEPTIONAL.md section 5 uses only the four exceptional labels and the three-dimensional K0, not the dimension of the syndrome cell. It therefore applies here: the high has label weight five and the three lows have disjoint label supports of sizes one, two, two. For completeness, w<=1 cannot give exponent five; w=2 would force p=0, so neither low singleton nor double can use a high position. At w=3 the residual contribution n-r=2 forces p=0 or a line of restrictions with zero polar on its remaining plane. No high position supports a low singleton, and no two high positions can make a low double. Each of the three lows would then need exactly one high and one outside position, impossible by parity of outside occurrences. At w=4 one has p<=2 and a low cannot cover two high positions, so three lows cannot cover four. At w=5 the residual dimension is zero. The total low weight must be five by parity and the bound six, with no overlap. This yields normalized exceptional labels 1,6,24,31 and J={0,7,25,30}, after a permutation of the six label positions. No chronological gate permutation is assumed.

There are exactly 15 affine five-flats containing this exceptional coset and parallel to J. Each has eight J-cosets. Every cell must contain at least one label of weight <=2 to supply odd parity. Only four of the 15 completions pass this test. If a cell has just one possible low it must be full; every other label of weight <=3 can contribute at most one decomposable cubic, and heavier labels contribute none. This caps the support dimension of the target's cubic on W. The cubic is the same on all parallel cells, so the four surviving completions impose caps 6,0,0,3 respectively. Here support dimension is the rank of contraction by one direction into exterior degree two; a decomposable cubic has support dimension three. None of the 19 surviving sign-cover orbits has zero cubic on W, and only two have support dimension three. Thus there are just 21 orbit/flag-flat pairs under this necessary envelope (one flat choice for 17 orbits, two for the other two). In particular every surviving case with cubic support dimension greater than three forces the eligible flat to be exactly the coordinate five-space on positions in label 31, after the normalization. The omitted label position must have a zero feedback row. This is a genuine common-label constraint, not an inference about the chronological index of that gate.

## 5. Exact evidence and next target

Run from research/SCC-001:
    g++ -O3 -std=c++17 det3_six_cell_orbits.cpp -o /tmp/det3_six_cell_orbits
    PYTHONDONTWRITEBYTECODE=1 python3 det3_seven_rank5_packet_replay.py /tmp/det3_six_cell_orbits

Capture 82749606455440369948a5ac3f9a4f94 PASS from candidate 650c53e7c699f9dc592312cf94e8479aa67109e3. C++ SHA256 8e0be48e6e9e69003cafbd7529ef6720c1cc747befc43cfb52bd0c29b4260877, Python a273b914877e09bcc4fe81fee4f9ef57ac279897d1197c654b8769ad03e4ff1f, result aae0f59bdcbac95994f91ea60dcce580313b9d24ec95c94f5a08b6a09cf23940. Complete 788035 constraint spaces, 68 orbits, 189 high-pair hyperplane checks, 2800 middle supports, 52794 halfspace checks, 9920 full signed packet-value checks, 6339 quadratic sign pairs, and 120 flag cells. The code uses exact binary arithmetic and standard Python plus C++17. The result is a proved partial restriction and a counterexample to a relaxation; there is no inference from an inconclusive solver search.

The next target is not more local fitting. For two lows, the 155 exact local fits must be intersected with the actual common zero-pair normal spaces and their shared phase: one cannot choose independently the halfspace normal, the middle support and the singleton high. For three lows use the 21 orbit/flat pairs, in particular the forced zero feedback row in the high-support-dimension cases. For one low, derive the complete amplitude and support envelope separately; this tranche makes no exclusion of it. The rank-five d=3 sector remains open, as do the permitted smaller intersection dimensions. No additional general framework or public exposition.

Boundary: DET3_SEVEN_RANK5_D3_TWO_LOW_HIGH_PAIRS_EXCLUDED__FIVE_ORBITS_155_RELAXED_FITS__EXPLICIT_LOCAL_FIT_COUNTEREXAMPLE__THREE_LOW_21_ORBIT_FLAG_PAIRS__ONE_LOW_AND_COMMON_LIFT_OPEN.
