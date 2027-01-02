class Solution:
    def minWindow(self, s: str, t: str) -> str:
        len_s = len(s)
        len_t = len(t)
        if len_s < len_t:
            return ""

        counter_t = Counter(t)
        left = 0
        left_res = 0
        right_res = len_s - 1
        counter_window = Counter()
        shortest_length = float("inf")
        have = 0
        need = len(counter_t)
        
        for right in range(len_s):
            if s[right] in counter_t:
                counter_window[s[right]] += 1
                if counter_window[s[right]] == counter_t[s[right]]:
                    have += 1
            while have == need:
                if right - left + 1 == len_t:
                    return s[left:right+1]
                if right - left + 1 < shortest_length:
                    right_res = right
                    left_res = left
                    shortest_length = right - left + 1
                if s[left] in counter_t:
                    if counter_window[s[left]] == counter_t[s[left]]:
                        have -= 1
                    counter_window[s[left]] -= 1
                left += 1

        return "" if shortest_length == float("inf") else s[left_res:right_res+1]