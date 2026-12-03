class TrieNode():
    def __init__(self):
        self.children = {}
        self.word = None

class Trie():
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word = word


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        if not board or not board[0]:
            return []

        res = []
        root = Trie()
        for word in words:
            root.insert(word)
        
        ROWS = len(board)
        COLS = len(board[0])

        path = set()

        def dfs(r, c, node):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or ((r,c) in path) or (board[r][c] not in node.children):
                return False
            
            node = node.children[board[r][c]]
            if node.word:
                res.append(node.word)
                node.word = None
            
            path.add((r,c))

            dfs(r - 1, c, node)
            dfs(r + 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)

            path.remove((r,c))
        
        for i in range(ROWS):
            for j in range(COLS):
                dfs(i, j, root.root)
        return res 










        #RUN TIME IS TOO LONG
        # res = []
        # ROWS = len(board)
        # COLS = len(board[0])
        # path = set()

        # def dfs(w, r, c, index):
        #     if index == len(w):
        #         return True
            
        #     if (r < 0) or (c < 0) or (r >= ROWS) or (c >= COLS) or ((r,c) in path) or board[r][c] != w[index]:
        #         return False
            
        #     path.add((r,c))
        #     ans = dfs(w, r + 1, c, index + 1) or dfs(w, r - 1, c, index + 1) or dfs(w, r, c + 1, index + 1) or dfs(w, r, c - 1, index + 1)
        #     path.remove((r,c))
        #     return ans

        # for word in words:
        #     found = False
        #     for i in range(ROWS):
        #         for j in range(COLS):
        #             if dfs(word, i, j, 0):
        #                 res.append(word)
        #                 found = True
        #                 break
        #         if found:
        #             break
        # return res