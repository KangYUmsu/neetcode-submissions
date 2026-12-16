class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            strs[i] = strs[i] + chr(256)
                
        return "".join(strs)



    def decode(self, s: str) -> List[str]:
        segments = s.split(chr(256))
        return segments[:-1] 
