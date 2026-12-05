import Mathlib
open Filter Bornology MeasureTheory Set Function
namespace MultibrotR1

noncomputable def M (n : ℕ) : Set ℂ :=
  {c | ¬ Tendsto (fun k ↦ (fun z : ℂ ↦ z ^ n + c)^[k] 0) atTop (cobounded ℂ)}
private theorem escape (u : ℕ → ℂ) :
    Tendsto (fun k ↦ ‖u k‖) atTop atTop ↔ Tendsto u atTop (cobounded ℂ) := by
  exact tendsto_norm_atTop_iff_cobounded
private theorem orbit_add (c : ℂ) (k : ℕ) :
    (fun z : ℂ ↦ z + c)^[k] 0 = (k : ℂ) * c := by
  induction k with
  | zero => simp
  | succ k ih => simp only [Function.iterate_succ_apply', ih, Nat.cast_succ, add_mul, one_mul]

theorem zero_set : M 0 = univ := by
  ext c
  simp only [M, mem_setOf_eq, mem_univ, iff_true]
  intro h
  obtain ⟨N, hN⟩ := eventually_atTop.1 (tendsto_atTop.1 ((escape _).2 h) (‖(1 : ℂ) + c‖ + 1))
  have hb := hN (N + 1) (Nat.le_succ N)
  simp [Function.iterate_succ_apply'] at hb <;> linarith

theorem one_set : M 1 = {0} := by
  ext c
  simp only [M, mem_setOf_eq, mem_singleton_iff, pow_one, orbit_add, ← escape, norm_mul]
  constructor
  · intro h
    by_contra hc
    apply h
    refine tendsto_atTop.2 fun b ↦ ?_
    obtain ⟨N, hN⟩ := exists_nat_ge (b / ‖c‖)
    filter_upwards [eventually_ge_atTop N] with k hk
    have hk' : (N : ℝ) ≤ k := by exact_mod_cast hk
    simpa using (div_le_iff₀ (norm_pos_iff.mpr hc)).mp (hN.trans hk')
  · rintro rfl h
    obtain ⟨N, hN⟩ := eventually_atTop.1 (tendsto_atTop.1 h 1)
    have hbad := hN N le_rfl
    norm_num at hbad

theorem main (n : ℕ) (hn : n ≤ 1) : volume (frontier (M n)) = 0 := by
  rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl
  · simp [zero_set, frontier]
  · rw [one_set]
    have h : frontier ({0} : Set ℂ) ⊆ closure ({0} : Set ℂ) := by apply frontier_subset_closure
    have hs : frontier ({0} : Set ℂ) ⊆ {0} := by simpa using h
    exact measure_mono_null hs (by simp)
end MultibrotR1
