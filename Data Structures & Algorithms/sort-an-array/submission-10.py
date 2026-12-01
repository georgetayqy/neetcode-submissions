from random import randint

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.quickSort(nums, 0, len(nums) - 1)
        return nums
    
    def quickSort(self, nums, start, end):
        if start >= end:
            return
        
        pivot = self.partition(nums, start, end)
        self.quickSort(nums, start, pivot - 1)
        self.quickSort(nums, pivot + 1, end)
    
    def partition(self, nums, left, right):
        pivot = randint(left, right)
        pivot_value = nums[pivot]
        nums[left], nums[pivot] = nums[pivot], nums[left]

        start, end = left + 1, right
        while start <= end:
            while start <= right and nums[start] <= pivot_value:
                start += 1
            
            while end >= left and nums[end] > pivot_value:
                end -= 1
            
            if start > end:
                break
            
            # swap
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1

        # swap back the pivot
        nums[left], nums[end] = nums[end], nums[left]
        return end