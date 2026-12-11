class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:

        hm = {}
        for i in range(len(order)):
            hm[order[i]] = i # {letter: index}

        # Compare adjacent words
        for i in range(len(words) - 1):
            word1 = words[i]
            word2 = words[i + 1]

            # Compare characters at the same position
            for j in range(min(len(word1), len(word2))):

                if word1[j] != word2[j]:

                    # First differing character decides the order
                    if hm[word1[j]] > hm[word2[j]]:
                        return False
                    # Correct order found; move to next pair
                    break


    
            
            else:
                # All compared characters matched
                if len(word1) > len(word2):
                    return False

        
        return True

        
            
                