class Solution:
    # encode with length + "#" as delimiter
    def encode(self, strs: List[str]) -> str:
        result = []

        for string in strs:
            result.append(str(len(string)))
            result.append("#")
            result.append(string)

        return "".join(result)

    def decode(self, s: str) -> List[str]:
        iterator = 0
        reconstructed = []

        while iterator < len(s):
            length = []
            while iterator < len(s) and s[iterator].isnumeric():
                length.append(s[iterator])
                iterator += 1
            
            final_length = int("".join(length))
            
            if s[iterator] == "#":
                iterator += 1
            
            reconstructed.append(
                s[iterator:iterator + final_length]
            )
            iterator += final_length

        return reconstructed