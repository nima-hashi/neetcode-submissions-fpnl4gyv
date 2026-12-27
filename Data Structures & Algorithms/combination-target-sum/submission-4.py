class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []

        def combinations(i, path, total):
            if total > target:
                return
            
            if total == target:
                res.append(path[:])
                return

            if i == len(nums):
                return

            path.append(nums[i])
            combinations(i, path, total + nums[i])

            path.pop()
            combinations(i + 1, path, total)
        
        combinations(0, [], 0)
        return res



        