# boggle-solver

A Boggle solver - built entirely from scratch - finds every
dictionary word that can be traced through a letter grid by
stepping between 8-adjacent cells, never reusing a cell within the
same word, using a trie of the dictionary to prune the search the
moment a partial path can no longer lead to any valid word.

## Decisions worth knowing

- **A trie, not just a word-set lookup**: a plain set can only say
  whether a *finished* string is a real word, telling you nothing
  about whether continuing a *partial* path is worth pursuing. A
  trie records every prefix of every dictionary word, so at each
  DFS step, the moment no word starts with the letters traced so
  far, that whole branch is abandoned without exploring a single
  further cell.
- **A cell is single-use per word, not globally**: the "visited"
  tracking exists only for the duration of one DFS path - the same
  cell can start or pass through many different words
  independently, just never twice within one word's own path.

## Usage

```python
from boggle_solver import find_words

grid = [["C","A","T","S"], ["O","R","E","A"], ...]
find_words(grid, ["CAT", "CATS", "DOG", ...])  # {'CAT', 'CATS', 'DOG', ...}
```

## Tests

`pytest` (3 tests, including a brute-force cross-check enumerating
every possible cell permutation on a tiny grid) plus an end-to-end
demo: a classic 4x4 board with a themed dictionary, and independent
verification that every reported word has a genuinely findable,
non-reusing path.

- `test_matches_an_independent_brute_force_path_search` is the
  strongest available correctness check - it doesn't trust the
  trie-pruned DFS's own bookkeeping, it directly enumerates every
  possible path on a small board and confirms the results match
  exactly, with no false positives or false negatives.

## Known limitations

- Dictionary size and board size both affect runtime - trie pruning
  keeps the search efficient for puzzle-sized boards and
  dictionaries, but a full English dictionary against a very large
  board would need further optimization (such as only building the
  trie from words that fit the board's own letter multiset).
- Does not implement Boggle's "Qu" tile convention (where a single
  die face represents the two-letter sequence "Qu") - each grid
  cell is treated as exactly one character.
