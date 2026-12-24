"""A Boggle solver - built from scratch - finds every dictionary
word that can be traced through a letter grid by stepping between
8-adjacent cells, never reusing a cell within the same word, using
a trie (prefix tree) of the dictionary to prune the search the
moment a partial path can no longer lead to any valid word.

## Why a trie, not just checking the finished word against a set

A plain word-set lookup can only tell you, after fully building a
candidate string, whether it's a real word - it says nothing about
whether continuing down a *partial* path is still worth pursuing.
A trie records every prefix of every dictionary word as a path of
its own, so at each step of the depth-first search, checking
whether the current letters-so-far exist as a trie path tells
immediately whether to keep extending that path at all: the moment
no dictionary word starts with the letters traced so far, that
entire branch (and everything beneath it) is abandoned without
exploring a single further cell.

## Why each cell can be used only once per word, but reused across words

Boggle's rule is that a single word's path can't reuse the same die
face twice, but nothing stops the same cell from starting or
passing through many different words independently - so the
"visited" tracking exists only for the duration of one DFS path
(one word attempt), reset back to empty before the next independent
search begins from a different starting cell or in a different
branch of the same search.
"""

from __future__ import annotations

__all__ = ["build_trie", "find_words"]

_DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


class _TrieNode:
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children = {}
        self.is_word = False


def build_trie(words):
    """Returns the root `_TrieNode` of a trie containing every word
    in `words`."""
    root = _TrieNode()
    for word in words:
        node = root
        for letter in word:
            node = node.children.setdefault(letter, _TrieNode())
        node.is_word = True
    return root


def find_words(grid, words):
    """Returns the set of words from `words` that can be traced
    through `grid` by stepping between 8-adjacent cells without
    reusing a cell within the same word."""
    root = build_trie(words)
    rows, cols = len(grid), len(grid[0])
    found = set()

    def dfs(row, col, node, path, visited):
        letter = grid[row][col]
        child = node.children.get(letter)
        if child is None:
            return

        path.append(letter)
        visited.add((row, col))

        if child.is_word:
            found.add("".join(path))

        for dr, dc in _DIRECTIONS:
            nr, nc = row + dr, col + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                dfs(nr, nc, child, path, visited)

        path.pop()
        visited.discard((row, col))

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root, [], set())

    return found
