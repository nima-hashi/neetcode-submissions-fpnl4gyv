from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        if endWord not in wordList:
            return 0
        
        neigbours = {} # {"*at":[bat, cat], "b*t":[bat], "ba*":[bat, bag], {"*ag":[bag, sag], "b*g":[bag], s*g: [sag], sa*: [sag], *ot: [dot], d*t: [dot], do*: [dot]}

        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                if pattern not in neigbours:
                    neigbours[pattern] = []
                neigbours[pattern].append(word) 

        seen = {beginWord}
        queue = deque([beginWord])
        res = 1

        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                word = queue.popleft()
                if word == endWord:
                    return res
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1:]
                    for nei in neigbours[pattern]:
                        if nei not in seen:
                            queue.append(nei)
                            seen.add(nei)
            res += 1
        return 0


