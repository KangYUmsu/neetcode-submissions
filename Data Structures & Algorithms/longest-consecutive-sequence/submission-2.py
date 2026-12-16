class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        counter = min(len(nums_set), 1)
        for num in nums_set:
            if (num - 1) in nums_set:
                continue
            n = 1
            while (num + n) in nums_set:
                n += 1
            if counter < n:
                counter = n
        return counter