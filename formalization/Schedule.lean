import Std

namespace SocialGolfer

abbrev Group := List Nat
abbrev Round := List Group
abbrev Schedule := List Round

/-- Counts the players in the first group who also occur in the second. -/
def commonPlayers (a b : Group) : Nat :=
  (a.filter (fun p => b.contains p)).length

/-- No group in one round shares two players with a group in the other. -/
def compatible (r s : Round) : Prop :=
  ∀ a ∈ r, ∀ b ∈ s, commonPlayers a b ≤ 1

instance (r s : Round) : Decidable (compatible r s) := by
  unfold compatible
  infer_instance

/-- Each round partitions 0,…,89 into ten groups of nine. Any two
different round slots have groups intersecting in at most one player. -/
def Valid (rs : Schedule) : Prop :=
  rs.length = 6 ∧
  (∀ r ∈ rs, r.length = 10 ∧ (∀ g ∈ r, g.length = 9) ∧
    r.flatten.Perm (List.range 90)) ∧
  rs.Pairwise compatible

/-- Submitted witness, literal player identifiers as in the schedule JSON. -/
def witness : Schedule := [
  [
    [0, 1, 2, 3, 4, 5, 6, 7, 8],
    [9, 18, 27, 36, 45, 54, 63, 72, 81],
    [10, 19, 28, 37, 46, 55, 64, 73, 82],
    [11, 20, 29, 38, 47, 56, 65, 74, 83],
    [12, 21, 30, 39, 48, 57, 66, 75, 84],
    [13, 22, 31, 40, 49, 58, 67, 76, 85],
    [14, 23, 32, 41, 50, 59, 68, 77, 86],
    [15, 24, 33, 42, 51, 60, 69, 78, 87],
    [16, 25, 34, 43, 52, 61, 70, 79, 88],
    [17, 26, 35, 44, 53, 62, 71, 80, 89]
  ],
  [
    [9, 10, 11, 12, 13, 14, 15, 16, 17],
    [0, 19, 29, 39, 49, 59, 69, 79, 89],
    [1, 20, 30, 40, 50, 60, 70, 80, 81],
    [2, 21, 31, 41, 51, 61, 71, 72, 82],
    [3, 22, 32, 42, 52, 62, 63, 73, 83],
    [4, 23, 33, 43, 53, 54, 64, 74, 84],
    [5, 24, 34, 44, 45, 55, 65, 75, 85],
    [6, 25, 35, 36, 46, 56, 66, 76, 86],
    [7, 26, 27, 37, 47, 57, 67, 77, 87],
    [8, 18, 28, 38, 48, 58, 68, 78, 88]
  ],
  [
    [18, 19, 20, 21, 22, 23, 24, 25, 26],
    [5, 9, 28, 41, 47, 62, 69, 76, 84],
    [6, 10, 29, 42, 48, 54, 70, 77, 85],
    [7, 11, 30, 43, 49, 55, 71, 78, 86],
    [8, 12, 31, 44, 50, 56, 63, 79, 87],
    [0, 13, 32, 36, 51, 57, 64, 80, 88],
    [1, 14, 33, 37, 52, 58, 65, 72, 89],
    [2, 15, 34, 38, 53, 59, 66, 73, 81],
    [3, 16, 35, 39, 45, 60, 67, 74, 82],
    [4, 17, 27, 40, 46, 61, 68, 75, 83]
  ],
  [
    [27, 28, 29, 30, 31, 32, 33, 34, 35],
    [2, 9, 25, 44, 49, 60, 64, 77, 83],
    [3, 10, 26, 36, 50, 61, 65, 78, 84],
    [4, 11, 18, 37, 51, 62, 66, 79, 85],
    [5, 12, 19, 38, 52, 54, 67, 80, 86],
    [6, 13, 20, 39, 53, 55, 68, 72, 87],
    [7, 14, 21, 40, 45, 56, 69, 73, 88],
    [8, 15, 22, 41, 46, 57, 70, 74, 89],
    [0, 16, 23, 42, 47, 58, 71, 75, 81],
    [1, 17, 24, 43, 48, 59, 63, 76, 82]
  ],
  [
    [45, 46, 47, 48, 49, 50, 51, 52, 53],
    [1, 9, 26, 31, 42, 55, 66, 74, 88],
    [2, 10, 18, 32, 43, 56, 67, 75, 89],
    [3, 11, 19, 33, 44, 57, 68, 76, 81],
    [4, 12, 20, 34, 36, 58, 69, 77, 82],
    [5, 13, 21, 35, 37, 59, 70, 78, 83],
    [6, 14, 22, 27, 38, 60, 71, 79, 84],
    [7, 15, 23, 28, 39, 61, 63, 80, 85],
    [8, 16, 24, 29, 40, 62, 64, 72, 86],
    [0, 17, 25, 30, 41, 54, 65, 73, 87]
  ],
  [
    [63, 64, 65, 66, 67, 68, 69, 70, 71],
    [3, 9, 21, 29, 43, 46, 58, 80, 87],
    [4, 10, 22, 30, 44, 47, 59, 72, 88],
    [5, 11, 23, 31, 36, 48, 60, 73, 89],
    [6, 12, 24, 32, 37, 49, 61, 74, 81],
    [7, 13, 25, 33, 38, 50, 62, 75, 82],
    [8, 14, 26, 34, 39, 51, 54, 76, 83],
    [0, 15, 18, 35, 40, 52, 55, 77, 84],
    [1, 16, 19, 27, 41, 53, 56, 78, 85],
    [2, 17, 20, 28, 42, 45, 57, 79, 86]
  ]
]

set_option maxRecDepth 10000
set_option maxHeartbeats 6000000

theorem witness_valid : Valid witness := by
  have shapes : ∀ r ∈ witness, r.length = 10 ∧ (∀ g ∈ r, g.length = 9) ∧
      (∀ p ∈ r.flatten, p < 90) ∧
      (∀ p ∈ List.range 90, r.flatten.count p = (List.range 90).count p) := by decide
  refine ⟨by decide, ?_, ?_⟩
  · intro r hr
    obtain ⟨h₁, h₂, bound, counts⟩ := shapes r hr
    refine ⟨h₁, h₂, List.perm_iff_count.mpr ?_⟩
    intro p
    by_cases h : p ∈ List.range 90
    · exact counts p h
    · have absent : p ∉ r.flatten := fun hp => h (List.mem_range.mpr (bound p hp))
      simp [List.count_eq_zero.mpr h, List.count_eq_zero.mpr absent]
  · decide

theorem six_rounds_exist : ∃ rs : Schedule, Valid rs :=
  ⟨witness, witness_valid⟩

#print axioms SocialGolfer.six_rounds_exist
end SocialGolfer
