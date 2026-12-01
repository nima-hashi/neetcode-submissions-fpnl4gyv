class Solution:
    def searchList(self, subList, target):

        l = 0
        r = len(subList) - 1
        while l <= r:
            mid = (l + r) // 2
            if subList[mid] == target:
                return True
            if subList[mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        return False
            


        
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1

        while l <= r:
            mid = (l + r ) // 2

            if matrix[mid][0] <= target <= matrix[mid][-1]:
                return self.searchList(matrix[mid], target)
            if matrix[mid][0] > target:
                r = mid - 1
            else:
                l = mid + 1
        return False
            
        