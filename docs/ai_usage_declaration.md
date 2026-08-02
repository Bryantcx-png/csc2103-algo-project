# Declaration of AI Usage

As required by the CSC2103 Generative AI Policy, this document declares any
generative AI tool usage during the completion of this group assignment.

## AI Tools Used

- Claude
- ChatGPT

## Parts Assisted by AI

### Problem 1 — Huffman Coding (Bryan Tan Chun Xing)

**Authorship & AI Collaboration Disclosure**

I developed the solution for Problem 1 (Huffman Coding), utilizing Claude as an interactive coding assistant. I
directed the architecture, enforced strict constraints, and personally
validated the logic, while relying on Claude to accelerate scaffolding,
drafting, and minor debugging.

**My Role (Architecture, Direction, and Verification):**

- *Design & Constraint Enforcement:* I served as the lead architect. When
  Claude initially proposed an over-engineered manual min-heap class, I
  actively rejected it in favor of a simpler linear-scan approach
  (`pop_smallest()`). I also enforced strict rules: no built-in
  sorting/heaps (to comply with assignment rules), minimal comments, and
  no defensive bloat.
- *Feature Conceptualization:* I specifically requested and designed the
  `--test` self-test mode to ensure robust validation.
- *Logic Verification:* I fully understand and can manually trace the
  core algorithmic concepts implemented here, including the greedy merge
  logic (always merging the two lowest-frequency nodes) and why the
  single-character edge case requires a dummy wrapper.
- *Testing & Execution:* I personally ran the program interactively to
  verify all test cases and captured the execution screenshots
  (`problem1_run_skewed_freq.png`, `problem1_run_sentence.png`,
  `problem1_run_single_char.png`, `problem1_selftest_output.png`).

**Claude's Role (Drafting & Refinement):**

- *Scaffolding & Implementation:* Claude generated the project folder
  structure and typed out the initial drafts of the core functions
  (`Node` class, `get_character_frequencies`, `build_huffman_tree`,
  `generate_huffman_codes`, etc.) based on my architectural directions.
- *Iterative Debugging:* During the drafting phase, Claude helped catch
  and fix two specific issues:
  - It initially used `list.sort()` inside the tree builder, which I had
    it replace with `pop_smallest()` to strictly adhere to the "no
    built-in sorting" rule before the code was ever run.
  - It fixed a traversal bug (`AttributeError`) in the single-character
    edge case (e.g., `"zzzzzz"`) by adding proper `None` guards to the
    tree walk.
- *Test Data:* Claude helped populate the 3 test strings in
  `tests/sample_inputs.txt`.

### Problem 2 — N-Queens (Chin Yoong Khang, 23093073)

I developed the solution for Problem 2, N-Queens Problem under Backtracking,
using Claude as my coding assistant to draft the initial
implementation.

My Role:
- Selected N-Queens as the backtracking problem for Problem 2 and directed
  the overall program design.
  - First to ask user prompt to enter the Number of N to initialise the
    number of row and columns (N x N).
  - Then ask the user to select the output modes: FIRST solution only, ALL
    solutions, and COUNT the number of solutions.
- Personally reviewed the algorithm logic, including how placing one queen
  per row avoids row conflicts by construction, how `is_safe()` checks for
  column and diagonal conflicts, and how the recursive function backtracks
  (undoes a placement) when no column in a row is safe.
- Verified the program produces mathematically correct results by testing
  multiple board sizes:
  N=1 (1 solution — the single-queen case)
  N=4 (2 solutions — correct known value)
  N=8 (92 solutions — correct known value).
- Confirmed the algorithm does not use any built-in solver, constraint
  library, or sorting/search function — the safety check and the
  placement/backtracking logic are fully manual, satisfying the
  assignment's "no built-in algorithmic solutions" requirement.

Claude's Role:
- Drafted the initial `is_safe()` function (column and diagonal conflict
  checking) and `solve_n_queens()` function (recursive backtracking with
  placement and undo).
- Drafted the input validation loop, the three-mode menu (first solution /
  all solutions / count only), and the console board-printing format.
- Explained the backtracking approach conceptually (systematic search with
  constraint checking, undoing invalid placements) to support my
  understanding of the implementation.

### Problem 3 — TSP Nearest Neighbour Heuristic (Wong Ming Ze)

Claude assisted in drafting the initial implementation of
`problem3_tsp_heuristic.py`, including the input parsing/validation, the
nearest-neighbour tour construction loop, and the console output
formatting. Claude was also used to draft a short "how it works"
explanation for the report's Problem 3 section.

### Report

ChatGPT and Claude assisted with reorganizing and drafting sections of the
final report — including the introduction rationale, algorithm
explanations, and strengths/limitations wording — based on the group's
own code, screenshots, and test results. AI also helped propose candidate
edge cases for testing (e.g. N = 1/2/3 for N-Queens, empty/single-character
text for Huffman, the minimum 2-city case for TSP), which the group
selected and ran itself.

## How the Group Verified the AI-Assisted Content

### Problem 1 — Huffman Coding

Before accepting Claude's implementation of `build_huffman_tree()`, the
greedy-choice property underlying Huffman coding was researched
independently, confirming from Huffman's original 1952 paper that merging
the two lowest-frequency nodes at each step is what guarantees a
minimum-redundancy prefix code. Only after establishing this theoretical
basis was `pop_smallest()` and the merge loop hand-traced against a small
worked example to confirm the code's merge order actually matched the
theory, rather than trusting it because it produced plausible-looking
output.

**Verification Status:** Problem 1 is complete and fully verified. All 3
test cases (skewed frequency, varied-frequency sentence, and
single-character edge case) pass round-trip validation
(`decode(encode(text)) == text`), both interactively and via the
`--test` flag. No built-in sorting, heap, or counting libraries exist in
the algorithmic path.

### Problem 2 — N-Queens

Backtracking as a general problem-solving technique (Walker, 1960) was
researched to understand why the placement/undo pattern is theoretically
sound, before reviewing `is_safe()` and `solve_n_queens()` line by line
against that understanding — confirming the column and diagonal checks
and the recursive place-recurse-undo logic matched the textbook
definition of backtracking rather than accepting the code at face value.

To verify correctness independently of code review, the program was run
for N = 1, 4, and 8, and the solution counts (1, 2, and 92 respectively)
were cross-referenced against published, well-established reference
values for the N-Queens problem (Bell & Stevens, 2009) — an independent
check that `solve_n_queens()` and `is_safe()` were counting solutions
correctly, not just producing boards that looked valid at a glance.

### Problem 3 — TSP Nearest Neighbour Heuristic

The Nearest Neighbour heuristic and its documented trade-offs — that it
is fast and simple but does not guarantee an optimal tour and is
sensitive to the choice of starting city (Uddin et al., 2023; Chauhan,
2024) — were researched to confirm the implementation genuinely reflected
this behaviour rather than silently attempting to guarantee optimality.

Euclidean distances were then computed manually and the greedy
nearest-unvisited-city selection traced by hand for small inputs (2–5
cities), confirming `euclidean_distance()` and `nearest_neighbour_tour()`
matched hand calculation exactly. Both functions were read line by line
to confirm no built-in optimisation or graph library was used anywhere in
the algorithmic path.

### Report

Where AI-drafted report text made claims about algorithm theory — the
greedy-choice property, the backtracking paradigm, heuristic trade-offs —
those claims were cross-checked against the academic sources cited in the
report's References section rather than accepted as written, and any
wording that didn't precisely match either the source material or the
group's own implementation was rewritten.

## Declaration

We confirm that all AI-assisted content listed above — including
AI-drafted initial implementations of core functions for all three
problems and AI-assisted drafting of the report — has been reviewed,
manually traced against algorithmic theory and academic sources, and
verified by the responsible team member before being accepted. No
AI-generated code or explanation was submitted without being understood
by the group.
