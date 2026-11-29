from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counter = defaultdict(list)

        for string in strs:
            fingerprint = [0 for i in range(26)]

            for char in string:
                idx = ord(char) - ord("a")
                fingerprint[idx] += 1
            
            counter[tuple(fingerprint)].append(string)
        
        return list(counter.values())