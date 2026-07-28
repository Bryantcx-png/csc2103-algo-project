# Declaration of AI Usage

As required by the CSC2103 Generative AI Policy, this document declares any
generative AI tool usage during the completion of this group assignment.

## AI Tools Used

- Claude (via Claude Code CLI, Sonnet 5) — used for Problem 1 (Huffman Coding).
- Problem 2 (N-Queens): TODO — to be filled in by whoever implements it.
- Problem 3 (TSP Heuristic): TODO — to be filled in by whoever implements it.
- Report: TODO — to be filled in once drafting begins.

## Parts Assisted by AI

### Problem 1 — Huffman Coding (Bryan Tan Chun Xing)

**Authorship & AI Collaboration Disclosure**

I developed the solution for Problem 1 (Huffman Coding), utilizing Claude
(via Claude Code CLI, Sonnet 5) as an interactive coding assistant. I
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

### Problem 2 — N-Queens

TODO — to be filled in by whoever implements it.

### Problem 3 — TSP Heuristic

TODO — to be filled in by whoever implements it.

### Report

TODO — to be filled in once drafting begins.

## How the Group Verified the AI-Assisted Content

### Problem 1 — Huffman Coding

**Verification Status:** Problem 1 is complete and fully verified. All 3
test cases (skewed frequency, varied-frequency sentence, and
single-character edge case) pass round-trip validation
(`decode(encode(text)) == text`), both interactively and via the
`--test` flag. I have confirmed that no built-in sorting, heap, or
counting libraries exist in the algorithmic path.

### Problems 2 & 3

TODO — to be filled in by whoever implements them.
- Claude (Anthropic) — used by Wong Ming Ze for Problem 3 (TSP Nearest Neighbour Heuristic)
- TODO: other group members, add any AI tools you used for Problem 1 / Problem 2 / the report here (e.g., ChatGPT, GitHub Copilot, Gemini), or write "None" if you didn't use any.

## Parts Assisted by AI

- **Problem 3 (TSP Nearest Neighbour Heuristic)**: Claude assisted in drafting
  the initial implementation of `problem3_tsp_heuristic.py`, including the
  input parsing/validation, the nearest-neighbour tour construction loop,
  and the console output formatting. Claude was also used to draft a short
  "how it works" explanation for the report's Problem 3 section.
- TODO: Problem 1 (Huffman) — describe any AI assistance, or write "None".
- TODO: Problem 2 (N-Queens) — describe any AI assistance, or write "None".
- TODO: Report writing / documentation — describe any AI assistance, or write "None".

## How the Group Verified the AI-Assisted Content

- **Problem 3**: Ran the program against 4 test cases (5-city general case,
  10-city stress case, 2-city minimum case, and invalid-input handling) and
  manually checked the distance calculations and tour output against
  expected values by hand. Read through the `nearest_neighbour_tour`
  function line by line to confirm the logic matches the Nearest Neighbour
  heuristic (always selecting the closest unvisited city, closing the loop
  back to the start) and does not rely on any built-in optimization or
  graph library.
- TODO: Problem 1 — describe how it was verified.
- TODO: Problem 2 — describe how it was verified.

## Declaration

We confirm that all AI-assisted content listed above has been reviewed and
understood by the group, and that the core algorithmic logic was implemented
manually without built-in or library-provided algorithmic solutions.
Problem 1 is fully covered above; Problems 2, 3, and the report remain to be
declared as that work is completed.
manually without built-in or library-provided algorithmic solutions.
