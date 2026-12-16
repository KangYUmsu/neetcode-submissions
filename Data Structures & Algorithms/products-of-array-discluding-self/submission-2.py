class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        d = defaultdict(list)
        prefix = 1
        suffix = 1
        result = []
        for i in range(length):
            d[i].append(prefix)
            d[length-1-i].append(suffix)
            prefix *= nums[i]
            suffix *= nums[length-1-i]
                

        return [d[i][0] * d[i][1] for i in range(length)]