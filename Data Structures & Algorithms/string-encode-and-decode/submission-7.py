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
            j = s.find("#", i)
            length = int(s[i:j])

            strs_list.append(s[j+1:j+length+1])
            i = j + length + 1

        return strs_list