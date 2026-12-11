# SCC finite calibration: rank-five intersection-three, three-low alternative excluded

2026-12-11 UTC. Direct continuation of DET3_SEVEN_GATE_RANK5_PACKET_ENVELOPE.md (#1620, protected merge and inspection base 96c9f3c2c4dda806536e9024e30b2d2c49be19df), DET3_SEVEN_GATE_GAUSS_RIGIDITY.md (#1599), DET3_SEVEN_GATE_MIXED_RADICAL.md (#1605), and DET3_SEVEN_GATE_RANK4_EXCEPTIONAL.md (#1612). Fixed target, binary 3-by-3 determinant with arbitrary triangular AND reuse and free affine operations. Author-derived proof with an exhaustive finite necessary-envelope calculation; not independent mathematical adjudication, formal certification, or a novelty assertion.

**Theorem.** In a hypothetical seven-AND realization with common feedback rank five and common frequency/feedback kernel intersection dimension three, the exceptional syndrome cell cannot have three nonempty low-amplitude Gauss packets. This eliminates the entire three-low alternative, including the local survivors of #1620. The one- and two-low alternatives remain open.

## 1. Retain one common lift

Use the fourteen-dimensional formal frequency space E over F2 and the actual maps M,D of the predecessor. Let K=ker M, K0=K intersect ker D, dim K0=3, and R=rowspace D in the dual of E, dim R=5. Thus R annihilates K0. Let V be the annihilator of K0 in that dual, of dimension eleven. The common direction space of each syndrome cell is the image of ker D under M and has dimension six. Its dual identifies with V/R. Inactive label I lies in the first six pair positions, the seventh always active by minimality. The eligible labels form one affine five-flat, partitioned into eight four-label J-cosets, where J=D(K) has dimension two. The normalized signed target is 11 at zero, 3 at rank one, -1 at rank two, and 1 at rank three (remove the common affine translation and constant sign). We use the normalization of #1620: low packets have magnitude one, i.e. magnitude four in the original scaled Walsh numerator.

The three-low analysis in #1620 section 4 forces the high packet to be +8 at zero and absent elsewhere, because 11 requires all three low signs positive there, and 8-3 exceeds every nonexceptional absolute value. The actual exponent formula and XOR of the four labels force the high label to have weight five and the three lows to have disjoint weights one, two, two. Normalize them to masks 1,6,24,31; J={0,7,25,30}. The seventh operand pair remains fixed. This is a permutation of labels and their operand pairs in a necessary envelope, NOT a claim that this permutation respects triangular chronology. The high packet has no residual valid-lift direction, because its exponent is five and its label weight is five: its ten zero-pair coordinates have joint restriction rank three on K0.

The predecessor's complete flag-flat and sign-cover calculation leaves only hyperplane normals 32 and 62 in the normalized six-coordinate label space. For clarity, the exact flag enumeration is repeated in the new C++ replay: among the fifteen affine five-flats containing the exceptional coset, only four meet the weight-at-most-two ball in every cell. Their normals are 6,24,32,62; all have zero offset. The first two each have a cell with weights (1,4,4,5). Its sole possible low must be full, and no other label can contribute to bit one of the normalized spectrum. Hence its cubic symbol is zero. The cubic is the same on every parallel syndrome cell; the predecessor's complete 68-orbit sign-cover calculation finds no zero cubic on W among the 19 surviving three-low geometries. The two other flats must therefore be used. Both contain the zero-label cell {0,7,25,30}. Its sole possible low is the empty label, so the polar form on K0 must have rank two. These facts are necessary for every actual history in the sector; no assumption that its intermediate gates are minors or independent.

## 2. Exact ambient normal rank before any feedback quotient

We strengthen the previous Gauss support codimension estimate. On E use the nondegenerate common alternating pair polar B, with one standard alternating form on each of the seven operand pairs. For an inactive label I of weight w let A_I be the coordinate subspace of E^* supported on its zero-pair coordinates, dimension 2w. Write p for its rank on K0, L0 for its joint annihilator in K0, n=3-p for the dimension of L0, and 2r for the polar rank on L0. The residual radical has dimension n-2r. The signed Gauss amplitude on a nonempty support is 2^a in the original scaled numerator, where a=w+n-r.

Let N_I be the following space of ambient linear support normals in V. First take all of A_I intersect V (the consistency relations), of dimension 2w-p. For each k in the residual radical take B(k,-)+eta, with eta in A_I chosen to cancel its restriction on K0. Such eta exists because B(k,-) vanishes on L0; different choices differ by consistency relations. This is precisely the corrected zero-pair Gauss normal of #1605. Because k vanishes on all inactive coordinate pairs, B(k,-) is supported on the complementary pairs. The map from residual radical vectors into these complementary coordinates is injective by nondegeneracy of the ambient pair polar. Hence the corrected forms are independent modulo A_I, and their span, together with the consistency relations, has exact dimension

$$
\dim N_I=2w-p+n-2r=2a-3.
$$

In general with intersection dimension d in place of three the same argument gives 2a-d. This is an ambient dimension identity, not a claim that every support has that codimension in the syndrome cell. Linear elimination of the zero-pair equations and the Gauss radical conditions show that, if nonempty, the support is defined by the image of N_I in V/R and affine constants. Its codimension in the cell is exactly

$$
\dim N_I-\dim(N_I\cap R).
$$

If the affine equations are inconsistent the support is empty. Affine phase or translation changes only right-hand sides. In particular, for a potential low (a=2), N_I is ALWAYS a one-dimensional space before the quotient, with a unique nonzero normal nu_I. Its support indicator is affine; its linear part in the cell dual is the image of nu_I. If the normal image is nonzero a single affine equation is consistent, and if it is zero the support can be full or empty. Thus this linear-part assertion remains true for every possible empty packet. Labels with a>2 do not supply the odd bit.

## 3. Exceptional isolation demands only one common row

For the high label h=31 the residual space is zero and p=3, so N_h consists of the consistency relations supported on the first five operand pairs and annihilating K0. Its ambient dimension is 10-3=7. Its nonempty support is the exceptional singleton in a six-dimensional syndrome cell. The exact rank formula implies

$$
\dim(R\cap N_h)=1.
$$

Write pi_out for the coordinate projection of ambient covectors onto the four remaining coordinates (pairs six and seven after label normalization). Restricted to V it has kernel exactly N_h. If S is ANY subspace of R, rank-nullity implies

$$
\dim S-\dim\pi_{\rm out}(S)=\dim(S\cap N_h)\le1.
$$

In particular this restriction must hold for rows forced by the other seven cells, not only those needed at zero.

## 4. All-cell odd parity forces too many common rows

In each cell C let the potential lows be the labels whose exponent a is two, regardless of whether their support equations turn out consistent. Every cell needs at least one. Since the normalized signed spectrum is odd at every point, the XOR of their support indicators must be constant one. By section 2, the sum of the ambient normals for these potential lows lies in R. This holds even for empty low packets and for arbitrary affine offsets.

Let S be the span of the eight cell sums. Thus S is contained in R and has dimension at most five. The new exact census enumerates every possible K0 coordinate restriction profile up to permissible normalization, and computes these SAME eight row requirements. For both remaining label-flat families, every profile satisfying coverage and rank(S)<=5 has

$$
\dim S-\dim\pi_{\rm out}(S)\ge2.
$$

This contradicts section 3. No choice of actual rowspace extension, phases, or gate chronology could repair the intersection defect.

The census is finite and exhaustive as follows. For each of the seven operand pairs record its two coordinate restrictions on K0, as elements of the three-dimensional dual. Each spans a zero space, a line, or a plane: exactly 15 choices. Choose a canonical ordered basis in each, padding with zero. This is legitimate by independent invertible binary changes of coordinates within each pair: these preserve the pair polar and the zero-pair condition, and change the quadratic phase only by an affine function. They also preserve N_h and the dimensions of the outside projection. A common basis change of K0 normalizes the nonzero singleton restriction to (1,0) or (1,2), according to its rank. The two exceptional low doubles must have joint restriction rank three. This follows from a=2, w=2, which forces n=r=0. These constraints already guarantee that the embedded K0 has dimension three; there is no missing restriction profile. There are 98 ordered choices of two pair subspaces with joint rank three. Therefore the census visits exactly 2*98^2*15^2=4321800 profiles. No symmetry of the target beyond the admitted label normalization or permutation of actual gates is required. We do not impose source or terminal chronology at all, enlarging the necessary envelope.

The C++ replay explicitly constructs the eight vectors of K0, computes the polar and every residual kernel and radical for each weight-at-most-two label, and constructs its unique ambient low normal by enumerating the consistency relations and corrected radical forms. The program uses the general formula of section 2, not the earlier special singleton formulas. It asserts that each low normal is nonzero, annihilates K0 and spans a line. It checks the complete flag-flat enumeration, the empty-label polar rank requirement, and both families of eight parity rows. The final calculation consists only of ranks of these rows and their four-coordinate projections.

| Condition | Number of normalized profiles |
|---|---:|
| Initial normalized profiles | 4321800 |
| Rank-two polar on K0 | 3774372 |
| All three exceptional labels low | 2967636 |

| Flat normal | All eight cells covered | Rank of required rows at most five | Outside projection defect at most one |
|---:|---:|---:|---:|
| 32 | 2091768 | 415896 | 0 |
| 62 | 346248 | 18648 | 0 |

All candidate rows are computed in one ambient coordinate system. These are profile-labelled counts, not circuit counts. The impossibility is stronger than the earlier isolated-cell sign-cover test: even granting all consistent choices of affine constants and signs, the common linear constraints cannot be extended to a single rank-five feedback rowspace.

## 5. Replay and disposition

Run from research/SCC-001:
    g++ -O3 -std=c++17 det3_seven_three_low_common_replay.cpp -o /tmp/det3_seven_three_low_common_replay
    /tmp/det3_seven_three_low_common_replay

The C++17 program uses exact binary arithmetic only. The new result depends on the protected #1620 sign-cover and normalized flag lemmas for the exclusion of the two cap-zero flats and the forced labels. Reuse the exact predecessor replay with det3_six_cell_orbits.cpp and det3_seven_rank5_packet_replay.py for those finite facts. The general ambient normal dimension formula is symbolic; the finite profile exclusion is exhaustive, not a sample or SAT timeout. A preliminary additional local sign test was not needed and is not used. The complete three-low alternative at rank five, intersection three, is now eliminated. In this sector only one-low and two-low remain; the latter has the 155 isolated-cell fits in #1620, which are not actual common lifts. For the two-low alternative the isolated magnitude-eight high also has ambient normal dimension seven by section 2 and must intersect R in dimension one, even if its label does not have weight five. Use this exact quotient rank together with its two complementary low normals and the middle support, rather than another isolated-cell fit.

The seven-gate budget remains open, as do the permitted smaller intersection dimensions. The internally established interval [7,8] is unchanged. No asymptotic lower-bound advance, public exposition, claim promotion, independent certification or novelty assertion.

Boundary: DET3_SEVEN_RANK5_D3_THREE_LOW_EXCLUDED__EXACT_AMBIENT_GAUSS_NORMAL_DIMENSION__COMMON_ROW_INTERSECTION_DEFECT__ONE_AND_TWO_LOW_OPEN.
