from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """
        See this example: [2,-1,1,2], k = 2
        > We can see that the [2] and [2, -1, 1] and [-1, 1, 2]
          subarrays both give k = 2
        > In particular, looking at [2] and [-1, 1, 2],
          we notice that repeated work is done
          > We first compute the prefix sum [2], then the prefix
            sum for [2,-1,1,2]. At [2,-1,1,2], we need to be able
            to find a prefix sum with value [2] such that [2,-1,1,2]
            - [2] = [-1,1,2]
          > But we realise, there's actually 2 ways to remove [2]
            from [2,-1,1,2] such that sum = k = 2 (from back and from front)
        > We should exploit the overlapping behaviour of prefix sums,
          cache the count in which these prefix sums appear, then check
          if, given a current prefix sum, can we find # of ways to subtract
          out included prefix sums such that total sum is k
        """

        # we need the default case counter[0] = 1
        # why? the empty prefix (intial list) is a valid prefix as well
        counter = defaultdict(int)
        counter[0] = 1
        
        running_sum = 0
        total_k_counts = 0

        for num in nums:
            # compute prefix sum first
            running_sum += num

            # check, given the current sum, how many ways can I remove
            # the remainder from the current prefix sum - k (the delta
            # from the desired value) is removed
            if running_sum - k in counter:
                total_k_counts += counter[running_sum - k]
            
            # remember to add the current running prefix sum
            # to the counter as well
            counter[running_sum] += 1

        return total_k_counts

