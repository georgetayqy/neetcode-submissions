class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        total = []
        for i in range(2):
            for num in nums:
                total.append(num)
        return total