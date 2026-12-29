class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        left = 0
        n = len(s)
        max_length = 0
        max_freq = 0
        for right in range(n):
            window_length = right - left + 1
            d[s[right]] += 1
            max_freq = max(max_freq, d[s[right]])
            while window_length - max_freq > k:
                d[s[left]] -= 1
                window_length -= 1
                left += 1
            max_length = max(max_length, window_length)
        return max_length


