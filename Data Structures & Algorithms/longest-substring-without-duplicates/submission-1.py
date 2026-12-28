class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        seen = set()
        max_length = 0
        left = 0
        right = 0
        for right in range(n):
            if s[right] not in seen:
                seen.add(s[right])
            else:
                max_length = max(max_length, len(seen))
                while s[left] != s[right]:
                    seen.remove(s[left])
                    left += 1
                left += 1
        return max(len(seen), max_length)
        