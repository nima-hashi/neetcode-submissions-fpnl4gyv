class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        arr = nums1 + nums2
        arr.sort()

        if len(arr) % 2 == 0:
            i = len(arr) // 2
            return (arr[i-1] + arr[i]) / 2
        
        return arr[len(arr) // 2]
        