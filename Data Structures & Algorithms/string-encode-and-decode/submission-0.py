class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            str_element_list = []
            for char in strs[i]:
                str_element_list.append(f"{ord(char):03d}")
            strs[i] = "".join(str_element_list) + ","
                
        return "".join(strs)



    def decode(self, s: str) -> List[str]:
        segments = s.split(",")
        for i in range(len(segments)):
            str_element_list = []
            for j in range(0, len(segments[i]), 3):
                str_element_list.append(chr(int(segments[i][j:j+3])))
            segments[i] = "".join(str_element_list)
                
        return segments[:-1] 
