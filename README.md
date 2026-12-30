# Ramanujan's Completion Machine

*Decorated shadows, spectral anomalies, and memory as boundary completion*

John Zachary Fitch (zack@internetuniverse.org) · ORCID [0009-0007-7953-1531](https://orcid.org/0009-0007-7953-1531)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25740928.svg)](https://doi.org/10.5281/zenodo.25740928)

**DOI:** [10.5281/zenodo.25740928](https://doi.org/10.5281/zenodo.25740928) (all versions; resolves to the latest). Release `v1.0.0` is archived as [10.5281/zenodo.25740929](https://doi.org/10.5281/zenodo.25740929).

The paper is [`ramanujans-completion-machine.pdf`](ramanujans-completion-machine.pdf), 93 pages in this revision. This repository also has the LaTeX source and the code.

## Abstract

A theta series is a sum over a whole lattice, and it transforms like a modular form. If a wall cuts the lattice, for instance if only the terms with n ≥ 1 are kept, the transformation law fails in general. The series that is left is a broken object. We set out a programme for a unified completion calculus for such broken-lattice data on quadratic spaces, and we work out one face of it.

The modular failure of a broken object F is the 1-cocycle g ↦ F|g−F. Relative to a coefficient module, the space of functions that we may add, a completion is a 0-cochain trivializing this cocycle, the obstruction is a class in H<sup>1</sup>, and the completions form a torsor. These statements are formal and are proved in full.

The intended central object is a five-tuple (Sh<sub>dec</sub><sup>•</sup>, ℒ<sub>𝔇</sub>, Φ<sub>𝔇</sub>, Π<sub>Γ</sub>, Σ): a decorated wall-shadow tower, a decorated lowering / tree-boundary operator, an analytic realization map, an automorphic spectral projection, and an observable / statistical projection. The shadow tower is constructed here. The other four are specified by what they are required to do. The realization map has five faces, one for each type of wall: Bessel–Voronoi (Lambert walls), Mordell (Appell walls), Eichler integrals (half-lattice walls), false-theta / quantum-modular cocycles (sign walls), and generalized error functions (indefinite walls).

For any odd Dirichlet character χ modulo f > 0, the defect of P<sub>χ</sub> = ∑<sub>n ≥ 1</sub>χ(n)q<sup>n<sup>2</sup></sup> is a period integral of a weight-3/2 theta series. We prove that its least level is N<sub>χ</sub> = 4 lcm(cond χ, rad f)². We give the branch and the sign on each side of the cusp. The radial limits form a quantum modular form. On Γ<sub>1</sub>(N<sub>χ</sub>) the defect class is nonzero in the smallest coefficient module, yet every tail of one sequence of defects spans a dense subspace of 𝒪(ℍ) in the compact-open topology. The other four faces are quoted from the literature. The higher-rank statements rest on the work of Vignéras, Zwegers, Alexandrov–Banerjee–Manschot–Pioline and Nazaroglu, and they are programme statements. We also show that the ambient shadow tower Sh<sub>amb</sub><sup>•</sup> is a contravariant graded functor under linear pullbacks of anomaly sectors. The Orlik–Solomon algebra serves only as a comparison invariant (Section 4).

In the memory setting (Section 16), a Liouville unitary turns the Petersson recency operator L<sub>k</sub> into −∂<sub>t</sub><sup>2</sup>+(k−1)<sup>2</sup>/4, and the identity V<sub>0</sub>(k)+λ<sub>0</sub><sup>Roelcke</sup>(k) = 1/4 holds. The half-density-normalized kernel K̃<sub>k</sub>(y, y′) = (yy′)<sup>1/2</sup>(y+y′)<sup>−k</sup> defines on the half-line the operator T̃<sub>k</sub> = h(L<sub>k</sub>). Here h(V<sub>0</sub>+ξ<sup>2</sup>) = |Γ(k/2+iξ)|<sup>2</sup>/Γ(k) is, up to a constant factor, the dilation spectral density of the lowest-weight vector, and it is strictly decreasing in |ξ|. The raw kernel (y+y′)<sup>−k</sup> is still positive definite, but under Petersson measure it is <em>not</em> a function of L<sub>k</sub>. On a bounded interval the eigenvalues of the truncated operator are simple and strictly ordered, by total positivity.

At k = 3/2, differentiating the period below a cusp gives the normalized operator on the theta profile above it, up to an explicit factor.

We end with problems on a deformation between the Bessel–Voronoi and Mordell kernels, lifting triangular cocycles to representations, identifying arithmetic L-function families from the Bessel face, and choosing canonical completions.

## Files

| Path | What it is |
|---|---|
| `ramanujans-completion-machine.pdf` | the paper |
| `ramanujans-completion-machine.tex` | its LaTeX source |
| `code/` | the programs, with their stored outputs |

## Running the programs

`python code/remark20_4_checks.py` and `python code/section19_checks.py`. Both need only the standard library.

## Lean proofs

Results of this paper are proved in Lean 4 with Mathlib, in [`lean/CompletionMachine`](https://github.com/johnzfitch/lean-proofs/tree/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine) of the repository [`lean-proofs`](https://github.com/johnzfitch/lean-proofs). The `README.md` there says which statements are proved, where the formal statement differs from the paper, and what is not formalized.

The additions in this revision use Lean and Mathlib 4.35.0 at [commit `cb3a4f2`](https://github.com/johnzfitch/lean-proofs/commit/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202). The half-lattice results apply to every odd Dirichlet character modulo a positive integer f, including imprimitive characters. Section 11.1 proves the transformation law by finite Fourier inversion.

### Theorem 11.8 · Exact level of the unary theta series

Write h<sub>χ</sub> = lcm(cond χ, rad f), where rad f is the product of the distinct primes dividing f. This is the least period of χ extended by zero off the units. The weight-3/2 shadow Θ<sub>χ</sub> has least level **N<sub>χ</sub> = 4h<sub>χ</sub>²**. Its admissible levels are exactly the positive multiples of N<sub>χ</sub>, even when the multiplier character may vary. The proof works with either theta multiplier in equations (14) and (15).

Example 2.7 distinguishes the level of the original lattice from the level of the shadow. Inducing the character of conductor 3 to modulus 9 leaves its level at 36. Inducing it to modulus 6 removes the even terms and raises the level to 144. Modulus 12 gives the same series as modulus 6.

For the applications, use the reduced character at modulus h<sub>χ</sub> in the Lean statements parametrized by a modulus. It agrees with χ on every integer. The slash, defect and period results then hold on Γ<sub>0</sub>(N<sub>χ</sub>), and the augmentation, density and interpolation results hold on Γ<sub>1</sub>(N<sub>χ</sub>). The Lean level criteria concern the transformation laws.

Section 11.1 also proves exponential decay at every cusp. The sector bound holds for any periodic complex coefficient sequence. For odd χ the weight-3/2 normalized series decays exponentially after every SL₂(ℤ) change of coordinates, uniformly in the real part. Lean proves the existence of positive rates. The paper also gives explicit choices.

| Statement | Result | Lean source |
|---|---|---|
| §11.1 | Least period, reduced character and Fourier support | [CharacterModulus.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/CharacterModulus.lean) |
| §11.1 | Quadratic phase, transformation law and automorphy factor | [ThetaLaw.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/ThetaLaw.lean) and [ThetaFactor.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/ThetaFactor.lean) |
| §11.1 | Exponential decay at every rational cusp and in every integral cusp coordinate | [RationalCusp.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/RationalCusp.lean) |
| Theorem 11.8 | Uniqueness for odd sequences, lower bound and both exact level criteria | [ThetaUniqueness.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/ThetaUniqueness.lean) and [MinimalThetaLevel.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/MinimalThetaLevel.lean) |
| Lemmas 11.1–11.3 | Eichler integral, defect and radial limits | [HalfLattice.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/HalfLattice.lean), [EichlerDefect.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/EichlerDefect.lean), [RadialLimit.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/RadialLimit.lean) and [QuantumModular.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/QuantumModular.lean) |
| Proposition 11.5 | The augmentation sequence does not split and the defect class is nonzero | [Augmentation.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/Augmentation.lean) |
| Proposition 11.6 | Every tail of one sequence of defects has dense span in the compact-open topology | [DefectDensity.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/DefectDensity.lean) |
| Corollary 11.7 | Exact matching of a holomorphic target at any finite list of points and derivative orders | [FiniteJets.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/FiniteJets.lean) |
| Proposition 16.25 | Differentiation below the cusp gives the normalized operator at weight 3/2 | [PeriodProfile.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/PeriodProfile.lean) and [PeriodRecency.lean](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/PeriodRecency.lean) |

For the build and axiom checks, see [Verification](https://github.com/johnzfitch/lean-proofs/blob/cb3a4f2b34e1c88a69af0b4a0f73b30174f4e202/lean/CompletionMachine/README.md#verification).

## The source

The LaTeX source uses Etch & Sketch, my own LaTeX style, which is not public. So the PDF in this repository is the reference copy, and the source is here to be read.

## Use of AI

The paper says in its text what language models did in this work.

## License

The paper, its figures, the stored outputs and the data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the code is under the MIT License. See [`LICENSE`](LICENSE).
