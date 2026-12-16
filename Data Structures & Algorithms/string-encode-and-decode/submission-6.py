class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            strs[i] = str(len(strs[i])) + "#" + strs[i] 
                
        return "".join(strs)



    def decode(self, s: str) -> List[str]:
        strs_list = []
        counter = 0
        i = 0
        while i < len(s):
            if s[i] == "#":
                length = int(s[counter:i])
                strs_list.append(s[i+1:i+length+1])
                i = i + length + 1
                counter = i
            else:
                i += 1

        return strs_list