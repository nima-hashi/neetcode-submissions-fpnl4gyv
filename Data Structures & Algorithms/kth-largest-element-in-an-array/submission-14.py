import heapq
import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quickSelect(l, r):

            pivot = nums[r]
            i = l
            for j in range(l, r):
                if nums[j] <= pivot:
                    nums[j], nums[i] = nums[i], nums[j]
                    i += 1
            
            nums[i], nums[r] = nums[r], nums[i]

            if i > k:
                return quickSelect(l, i - 1)
            elif i < k:
                return quickSelect(i + 1, r)
            return nums[i]

        return quickSelect(0,len(nums) - 1)
            

        # def partition(arr, low, high):
        #     pivot_index = random.randint(low,high)
        #     arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        #     pivot = arr[high]
        #     i = low
        #     for j in range(low, high):
        #         if arr[j] <= pivot:
        #             arr[i], arr[j] = arr[j], arr[i]
        #             i += 1
        #     arr[high], arr[i] = arr[i], arr[high]
        #     return i

        # def quickSort(arr, low, high):
        #     if low < high:
        #         pivot = partition(arr, low, high)
        #         quickSort(arr, low, pivot - 1)
        #         quickSort(arr, pivot + 1, high)


        # quickSort(nums, 0, len(nums)-1)

        # index = len(nums) - k
        # return nums[index]





        # heap = []

        # for num in nums:
        #     heapq.heappush(heap, num)

        #     if len(heap) > k:
        #         heapq.heappop(heap)
            
        
        # return heap[0]

    

        