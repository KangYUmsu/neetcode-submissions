class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        left = 0
        n = len(s)
        max_length = 0
        for right in range(n):
            d[s[right]] += 1
            while right - left + 1 - max(d.values()) > k:
                d[s[left]] -= 1
                left += 1
            max_length = max(max_length, right - left + 1)
        return max_length


