# Declaration of AI Usage

As required by the CSC2103 Generative AI Policy, this document declares any
generative AI tool usage during the completion of this group assignment.

## AI Tools Used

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