class TrieNode:
    def __init__(self):
        self.child = {}
        self.is_last = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        head = self.root
        for c in word:
            if c not in head.child:
                head.child[c] = TrieNode()
            head = head.child[c]
        head.is_last = True

    def search(self, word: str) -> bool:
        def dfs(i, head):

            for j in range(i, len(word)):
                c = word[j]
                if c == ".":
                    for node in head.child.values():
                        if dfs(j + 1, node):
                            return True
                    return False
                else:
                    if c not in head.child:
                        return False
                    head = head.child[c]

            return head.is_last

        return dfs(0, self.root)
