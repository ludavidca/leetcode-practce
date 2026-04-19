class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        self.res = False

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.word = True
        return
        
    def helper(self, node, search_string: str) -> None:
        if not search_string:
            if not self.res:
                self.res = node.word
            return

        if search_string[0] == ".":
            for c in node.children:
                self.helper(node.children[c], search_string[1:])
        else:
            if search_string[0] in node.children:
                self.helper(node.children[search_string[0]], search_string[1:])
            else:
                return False


    def search(self, word: str) -> bool:
        curr = self.root
        self.helper(curr, word)
        search_res = self.res
        self.res = False
        return search_res
