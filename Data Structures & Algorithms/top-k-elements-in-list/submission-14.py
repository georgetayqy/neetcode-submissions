from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # construct a frequency map instead
        frequency = [[] for i in range(len(nums) + 1)]

        # count occurrence of each number
        counter = Counter(nums)

        # add it to frequency map
        for num, freq in counter.items():
            frequency[freq].append(num)
        
        # use bucket sort to find the top k frequency instead
        top_k = []
        for i in range(len(frequency) - 1, -1, -1):
            while k > 0 and frequency[i]:
                top_k.append(frequency[i].pop())
                k -= 1
        
        return top_k