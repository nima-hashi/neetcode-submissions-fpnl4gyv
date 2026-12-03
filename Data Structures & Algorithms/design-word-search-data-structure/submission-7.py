class TrieNode:

    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.endOfWord = True
        
        

    def search(self, word: str) -> bool:

        length = len(word)

        def dfs(node, l):
            if l == length:
                return node.endOfWord
            
            if word[l] == ".":
                for char in node.children:
                    if dfs(node.children[char], l+1):
                        return True
                return False
                
            if word[l] not in node.children:
                return False
            
            index = word[l]
            return dfs(node.children[index], l+1)

        return dfs(self.root, 0)

    


        
