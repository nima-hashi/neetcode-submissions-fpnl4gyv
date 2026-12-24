from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        graph = { c: set() for word in words for c in word }

        indegree = {c:0 for c in graph}

        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            if len(word1) > len(word2) and word1.startswith(word2):
                    return ""

            for j in range(min(len(word1), len(word2))):
                if word1[j] != word2[j]:
                    if word2[j] not in graph[word1[j]]:
                        graph[word1[j]].add(word2[j])
                        indegree[word2[j]] += 1
                        
                    break
        
        queue = deque()

        for c in indegree:
            if indegree[c] == 0:
                queue.append(c)
        
        res = []
        while queue:
            node = queue.popleft()
            res.append(node)
            for nei in graph[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    queue.append(nei) 
        
        if len(res) != len(graph):
            return ""
        return "".join(res)

        