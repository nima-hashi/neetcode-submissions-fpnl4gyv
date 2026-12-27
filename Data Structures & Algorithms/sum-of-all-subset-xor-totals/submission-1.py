class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        subsets = []
        
        def dfs(i, path):
            if i == len(nums):
                subsets.append(path[:])
                return
            
            # with
            path.append(nums[i])
            dfs(i + 1, path)

            # without
            path.pop()
            dfs(i + 1, path)
        
        dfs(0, [])

        result = 0

        for s in subsets:
            xor = 0
            for num in s:
                xor ^= num
            result += xor
        
        return result


    

