import heapq

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) == 1:
            return nums
        
        middle = len(nums) // 2
        l_part = self.sortArray(nums[:middle])
        r_part = self.sortArray(nums[middle:])
        return self.merge(l_part, r_part)
    
    def merge(self, l_part, r_part):
        if not l_part:
            return r_part
        
        if not r_part:
            return l_part

        l_ptr, r_ptr = 0, 0
        merged = []
        while l_ptr < len(l_part) and r_ptr < len(r_part):
            if l_part[l_ptr] <= r_part[r_ptr]:
                merged.append(l_part[l_ptr])
                l_ptr += 1
            else:
                merged.append(r_part[r_ptr])
                r_ptr += 1
        
        if l_ptr < len(l_part):
            for i in range(l_ptr, len(l_part)):
                merged.append(l_part[i])
            
        if r_ptr < len(r_part):
            for i in range(r_ptr, len(r_part)):
                merged.append(r_part[i])
        
        return merged
    