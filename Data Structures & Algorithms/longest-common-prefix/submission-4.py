class Trie:
    def __init__(self):
        self.is_root = False
        self.next = {}


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        root = Trie()

        for string in strs:
            traverser = root

            for char in string:
                traverser.next[char] = traverser.next.get(char, Trie())
                traverser = traverser.next[char]
            
            traverser.is_root = True
        
        traverser = root
        lcp = []
        while traverser:
            if len(traverser.next) != 1 or traverser.is_root:
                return "".join(lcp)
            
            next_char = list(traverser.next.keys())[0]
            lcp.append(next_char)
            traverser = traverser.next[next_char]

        return "".join(lcp)