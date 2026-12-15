module

public import CirculantEntropy

/-!
# Solution for the paper
Proofs of the advertised statements, with the independent interface restated below.
Definitions adapted from Left to Solve and the accompanying development. See NOTICE.
-/

@[expose] public section
noncomputable section

namespace CirculantClaim
open Finset

/-- A length-n string. All entropies below refer to the uniform law on the input type. -/
abbrev Bits (n : ℕ) := Fin n → Bool

/-- Integer value of a bit. -/
def bit (b : Bool) : ℤ := if b then 1 else 0

/-- Column index j minus the shift i, computed modulo n. -/
def shift (n : ℕ) (hn : 0 < n) (i : ℕ) (j : Fin n) : Fin n :=
  ⟨(j.val + n - i % n) % n, Nat.mod_lt _ hn⟩

/-- Number of inputs mapping to a specified output. -/
def countAt {Ω A : Type*} [Fintype Ω] [DecidableEq A] (X : Ω → A) (a : A) : ℕ :=
  (univ.filter fun w => X w = a).card

/-- Shannon entropy in bits. The sum runs over the image to avoid zero probabilities. -/
def entropy {Ω A : Type*} [Fintype Ω] [DecidableEq A] (X : Ω → A) : ℝ :=
  -(univ.image X).sum fun a =>
    ((countAt X a : ℝ) / (Fintype.card Ω : ℝ)) *
    (Real.log ((countAt X a : ℝ) / (Fintype.card Ω : ℝ)) / Real.log 2)

/-- Consecutive cyclic correlations on the uniform product space of two strings. -/
def correlations (n s : ℕ) (hn : 0 < n) (p : Bits n × Bits n) : Fin s → ℤ :=
  fun i => univ.sum fun j : Fin n => bit (p.1 (shift n hn i.val j)) * bit (p.2 j)

/-- Conditional entropy averaged over the specified second input. -/
def givenSecond {n s : ℕ} (Y : Bits n × Bits n → Fin s → ℤ) : ℝ :=
  (∑ v, entropy (fun r => Y (r,v))) / Fintype.card (Bits n)

/-- Width is rounded down. Only this width uses a base-two logarithm. -/
def width (h : ℕ) := ⌊(h : ℝ) * (Real.log h / Real.log 2)⌋₊

/-- All entries are zero or one. -/
def binary {h n : ℕ} (M : Matrix (Fin h) (Fin n) ℤ) : Prop :=
  ∀ i j, M i j = 0 ∨ M i j = 1

/-- Entries agree on each diagonal of fixed column minus row. -/
def toeplitz {h n : ℕ} (M : Matrix (Fin h) (Fin n) ℤ) : Prop :=
  ∀ i k : Fin h, ∀ j l : Fin n, i.val + l.val = k.val + j.val → M i j = M k l

/-- Ordinary matrix-vector product with integer sums. -/
def output {h n : ℕ} (M : Matrix (Fin h) (Fin n) ℤ) (v : Bits n) :=
  M.mulVec (fun j => bit (v j))

/-- The first h rows of the circulant with the specified first row. -/
def initialRows {n : ℕ} (hn : 0 < n) (r : Bits n) (h : ℕ) : Matrix (Fin h) (Fin n) ℤ :=
  Matrix.of (fun i j => bit (r (shift n hn (0 + i.val) j)))

/-- Theorem 1.1. The two conditioning variables give the same average entropy.
The alternative row threshold requires log n greater than 250. -/
theorem conditional_bound (n s : ℕ) (hn : 2 ≤ n)
    (hs : ⌊(10 : ℝ) * n / Real.log n⌋₊ ≤ s ∨
      (250 < Real.log n ∧ ⌊(15/2 : ℝ) * n / Real.log n⌋₊ ≤ s)) :
    let Y := correlations n s (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hn)
    (n : ℝ) / 10 ≤ givenSecond Y ∧
    givenSecond Y = (∑ r, entropy (fun v => Y (r,v))) / Fintype.card (Bits n) ∧
    givenSecond Y ≤ entropy Y := by
  exact EntropyPaper.correlations n s hn hs

/-- Theorem 1.2. A single fixed binary Toeplitz matrix has both entropy bounds. -/
theorem matrix_exists (h : ℕ) (hh : 2 ≤ h) :
    ∃ M : Matrix (Fin h) (Fin (width h)) ℤ, binary M ∧ toeplitz M ∧
      (h : ℝ) * (Real.log h / Real.log 2) / 300 ≤ (width h : ℝ) / 150 ∧
      (width h : ℝ) / 150 ≤ entropy (output M) := by
  exact EntropyPaper.toeplitz h hh

/-- Theorem 1.2, average assertion at the stated width. The positive width
and the lower bound for uniformly random first rows are proved together. -/
theorem matrix_average (h : ℕ) (hh : 2 ≤ h) :
    ∃ hn : 0 < width h, (width h : ℝ) / 150 ≤
      (∑ r : Bits (width h), entropy (output (initialRows hn r h))) /
        Fintype.card (Bits (width h)) := by
  obtain ⟨hn, hr, _⟩ := BinaryToeplitz.sizes hh
  refine ⟨by unfold width; unfold BinaryToeplitz.width at hn; omega, ?_⟩
  exact BinaryToeplitz.average hn hr

end CirculantClaim
end
