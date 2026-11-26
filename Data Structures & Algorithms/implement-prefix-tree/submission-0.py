class TrieNote:
    def __init__(self):
        self.child = {}
        self.is_last = False


class PrefixTree:
    def __init__(self):
        self.root = TrieNote()

    def insert(self, word: str) -> None:
        ptr = self.root

        for c in word:
            node = TrieNote()
            if c not in ptr.child:
                ptr.child[c] = node
            ptr = ptr.child[c]

        ptr.is_last = True

    def search(self, word: str) -> bool:
        ptr = self.root

        for c in word:
            if c not in ptr.child:
                return False
            ptr = ptr.child[c]

        return ptr.is_last

    def startsWith(self, prefix: str) -> bool:
        ptr = self.root

        for c in prefix:
            if c not in ptr.child:
                return False
            ptr = ptr.child[c]

        return True
