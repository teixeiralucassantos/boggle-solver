import itertools

from boggle_solver import find_words


def _is_adjacent(a, b):
    return abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1 and a != b


def _brute_force_find(grid, words):
    rows, cols = len(grid), len(grid[0])
    cells = [(r, c) for r in range(rows) for c in range(cols)]
    found = set()
    for word in words:
        if len(word) > len(cells):
            continue
        for perm in itertools.permutations(cells, len(word)):
            if all(grid[r][c] == word[i] for i, (r, c) in enumerate(perm)):
                if all(_is_adjacent(perm[i], perm[i + 1]) for i in range(len(perm) - 1)):
                    found.add(word)
                    break
    return found


class TestBasicWordFinding:
    def test_finds_words_formable_from_adjacent_cells_including_backwards(self):
        grid = [
            ["C", "A", "T"],
            ["X", "X", "X"],
            ["X", "X", "X"],
        ]
        result = find_words(grid, ["CAT", "TAC", "DOG", "AT", "CA"])
        assert result == {"CAT", "TAC", "AT", "CA"}


class TestNoCellReuse:
    def test_a_word_needing_the_same_cell_twice_is_not_found(self):
        """Only one 'A' cell exists on this board, so 'AA' is
        impossible - it would require reusing that single cell."""
        grid = [["A", "B"], ["C", "D"]]
        result = find_words(grid, ["AA", "AB", "ABDC"])
        assert "AA" not in result
        assert "AB" in result
        assert "ABDC" in result


class TestAgainstBruteForce:
    def test_matches_an_independent_brute_force_path_search(self):
        """Cross-checked against enumerating every possible cell
        permutation directly (feasible only on a tiny grid), to
        confirm find_words reports no false positives and no
        false negatives."""
        grid = [["A", "B"], ["C", "D"]]
        words = ["AA", "AB", "BA", "AC", "ABD", "ABDC"]
        assert find_words(grid, words) == _brute_force_find(grid, words)
