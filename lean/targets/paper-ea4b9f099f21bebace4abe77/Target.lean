import Mathlib

-- Local window-separation argument of Haobo Ma and Wenlin Zhang (2026).
-- Threshold definitions follow Shevelev (2012), with real permanence also used by Sondow (2009).
-- The manuscript reports formal statements for the main theorem and prime-free window existence.
noncomputable def wishpool_target_prop : Prop :=
  let primeCount : ℝ → ℕ := fun x =>
    ((Finset.range (⌊x⌋₊ + 1)).filter Nat.Prime).card
  let F : ℝ → ℕ := fun x => primeCount x - primeCount (x / 2)
  let labosSet : ℕ → Set ℕ := fun n =>
    {m : ℕ | 0 < m ∧ F (m : ℝ) = n}
  let ramanujanSet : ℕ → Set ℕ := fun n =>
    {m : ℕ | 0 < m ∧ ∀ x : ℝ, (m : ℝ) ≤ x → n ≤ F x}
  ∀ h p : ℕ, 0 < h → Nat.Prime p →
    let a : ℝ := 2 * (p : ℝ) - (h : ℝ)
    let c : ℝ := 2 * (p : ℝ) - 1
    let b : ℝ := 2 * (p : ℝ) + (h : ℝ)
    (∀ q : ℕ, a ≤ (q : ℝ) → (q : ℝ) ≤ b → ¬ Nat.Prime q) →
    let n : ℕ := F c
    h < p ∧ 0 < a ∧ 0 < n ∧
    n ≤ F a ∧ F c = n ∧ F b < n ∧
    (h = 1 → F a = n) ∧
    ∃ L R : ℕ,
      IsLeast (labosSet n) L ∧
      IsLeast (ramanujanSet n) R ∧
      (L : ℝ) ≤ a ∧ (L : ℝ) < a ∧ b < (R : ℝ) ∧
      2 * (h : ℤ) < (R : ℤ) - (L : ℤ)
