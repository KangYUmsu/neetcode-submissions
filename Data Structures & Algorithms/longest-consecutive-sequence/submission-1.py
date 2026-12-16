class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        nums_set_list = list(nums_set)
        seen = set()
        counter = min(len(nums_set), 1)
        for i in range(len(nums_set)):
            if nums_set_list[i] in seen:
                continue
            n = 1
            seen.add(nums_set_list[i])
            while nums_set_list[i] + n in nums_set:
                seen.add(nums_set_list[i] + n)
                n += 1
            if counter < n:
                counter = n

        return counter