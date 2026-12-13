class TrieNode:
    def __init__(self):
        self.child = {}
        self.is_last = False


class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def addword(self, word: str) -> None:
        ptr = self.root
        for c in word:
            if c not in ptr.child:
                ptr.child[c] = TrieNode()
            ptr = ptr.child[c]
        ptr.is_last = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # build tries
        tries = PrefixTree()
        for w in words:
            tries.addword(w)

        # dfs all pos
        seen = set()
        res = []
        ROWS, COLS = len(board), len(board[0])

        def dfs(r: int, c: int, node: TrieNode, word: str):
            if (
                (r == ROWS)
                or (c == COLS)
                or (r < 0)
                or (c < 0)
                or (r, c) in seen
                or board[r][c] not in node.child
            ):
                return

            char = board[r][c]
            cur_word = word + char

            seen.add((r, c))
            node = node.child[char]

            if node.is_last:
                res.append(cur_word)
                node.is_last = False

            dfs(r, c + 1, node, cur_word)
            dfs(r, c - 1, node, cur_word)
            dfs(r - 1, c, node, cur_word)
            dfs(r + 1, c, node, cur_word)

            seen.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, tries.root, "")

        return res
