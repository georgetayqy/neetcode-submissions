class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        
        counters = {}
        for string in strs:
            counter = {}
            for char in string:
                counter[char] = counter.get(char, 0) + 1
            
            sorted_counter_items = tuple(sorted(counter.items()))
            counters[sorted_counter_items] = counters.get(sorted_counter_items, [])
            counters[sorted_counter_items].append(string)

        return [list(x) for x in counters.values()]