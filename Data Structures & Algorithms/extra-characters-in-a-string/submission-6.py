class TrieNode():
    def __init__(self):
        self.children = {}
        self.word = False

class Trie():
    def __init__(self):
        self.root = TrieNode()
    
    def insert(word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word = True

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:

        words = set(dictionary)
        memo = {}

        def dfs(i):

            if i == len(s):
                return 0
            
            if i in memo:
                return memo[i]
            
            res = 1 + dfs(i + 1)

            for j in range(i, len(s)):
                if s[i:j + 1] in words:
                    res = min(res, dfs(j+1))

            memo[i] = res
            return res                
            

        return dfs(0)


        # root = Trie()
        # for word in dictionary:
        #     root.insert(word)
        
        # dp = [0] * (len(s) + 1)

        # for i in range(len(s) - 2, -1, -1):
        #     char = s[i]

        #     if char not in ...:
        #         dp[i] = 1 + dp[i + 1]
        
        # return dp[0]


    






        