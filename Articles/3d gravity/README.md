# 3d gravity

Classical Einstein gravity in three dimensions. The disk calculation starts from a fixed boundary frame and keeps the ADM momentum independent. The annulus and general-surface calculations retain the marking of each ideal circle. The global AdS result concerns the spatial constraints in the negative-intrinsic-curvature sector, before a mapping class group quotient.

## Where to find each result

| Question | Main calculation |
|---|---|
| What is fixed and what may vary at infinity? | [Boundary charges and the flat limit on the disk](<Boundary charges and the flat limit on the disk.md>), §§1–2: off-shell wall action, symmetry identity and metric generators. §§3–7 distinguish the orbit limit from limits of metric representatives. |
| How are the ADM multipliers and proper deformations removed? | [Einstein action on the vacuum disk](<Einstein action on the vacuum disk.md>), §§1–4: cap term, independent momentum, Gauss–Codazzi equations, spatial development and filling. |
| Which length and twist data determine the disk? | [Geodesic length and twist](<geodesic length and twist.md>) gives the unit-radius solution-space derivation and normalized modes. For the single-cut inverse and the off-shell symplectic calculation see [the disk action](<Einstein action on the vacuum disk.md>), §5, (16)–(18); §7 fixes the endpoint orientation in the folded charge variation. |
| How do the two strip Liouville actions arise? | [Einstein action on the vacuum disk](<Einstein action on the vacuum disk.md>), §6, (22)–(23): arbitrary constrained histories, the time endpoint and elimination of the two auxiliary momenta in AdS. |
| What changes for the two-ended BTZ annulus? | [Geodesic reduction on the two-ended annulus](<Geodesic reduction on the two-ended annulus.md>), §§1–4: common holonomy, relative end shifts, through-going geodesics and two periodic Liouville fields. See (6)–(12). |
| What survives for general topology? | [Einstein reduction on marked surfaces with funnel ends](<Einstein reduction on marked surfaces with funnel ends.md>), §§1–3, (7)–(11): cut terms, two marked hyperbolic structures, interior lengths and twists, funnel fields and the Hamiltonian. §4 treats the future-convex flat branch. |
| Why is the AdS identification global? | [Global realization and connected fibers of the AdS constraint map](<Global realization and connected fibers of the AdS constraint map.md>), §§1–3 for realization, §§4–6 for the angle flow and proper paths, §7 for scope. |

## Classical sewing and changes of pants decomposition

The [marked-surface reduction](<Einstein reduction on marked surfaces with funnel ends.md>), §3, starts with a connected surface. The same reduced action can be obtained by sewing its pieces. Release the clocks at the paired ends, match their stresses and divide by the common change of parametrization in each real AdS factor. The external clocks remain fixed. Each internal cuff of a pants decomposition contributes a length and a signed displacement to the symplectic form, but neither enters the external Hamiltonian.

| Question | Main calculation |
|---|---|
| How do two cylinders compose? | [Classical sewing of two AdS cylinders](<Classical sewing of two AdS cylinders.md>), §§2–4: stress matching, composition in periodic Liouville variables and the unit cylinder. §§5–6 explain why the four original future clocks do not descend and identify the discarded halves. |
| How does a cylinder change one leg of a pair of pants? | [The cylinder action on a pair of pants](<The cylinder action on a pair of pants.md>), §§2–5: transport of the full end field including its constant, the generating functional and the three surviving clocks. See (1), (8) and (14)–(16). |
| How does an internal canonical pair arise from two ends? | [Sewing two pairs of pants from the asymptotic fields](<Sewing two pairs of pants from the asymptotic fields.md>), §§2–3: extract the pair from the two free fields by (1), (8)–(10). §§4–6 fix the sign and origin of the twist by marked geodesics and derive the four-end action. |
| How do different decompositions give the same reduced theory? | [Fusion of marked pants and arbitrary sewing](<Fusion of marked pants and arbitrary sewing.md>), §§2–3: the four-holed sphere A-move and one-holed torus S-move, including shifts of the adjacent origins. §4 gives the reduction for any pairing, including self-sewing; compare (15)–(16) there with (10)–(11) of the [direct reduction](<Einstein reduction on marked surfaces with funnel ends.md>). §5 composes the moves and tracks the lifted markings. |

Run `python3 checks/marked_fusion.py` from this directory for [numerical checks](<checks/marked_fusion.py>) of the generating functions, the inverse A-move, the five-holed-sphere pentagon and the lifted fourth power of S.

## Proof notes

- Read the defining-function expansion before (5) of the marked-surface calculation with the correction in §1 of the global proof: $y=zx+O(x^3)$, not $x/z+O(x^3)$. The aspect in (5) is unchanged.
- [Review of the global proof](<reviews/AdS constraint map - review of the global proof.md>) remains separate from the manuscript. §1 supplies the noncompact comparison and uniqueness arguments; §3 gives the uniform weighted estimate (B)–(E) for the ends. The review cites the pre-move hash of the proof; only the link target on line 91 changed, not the line numbers.
