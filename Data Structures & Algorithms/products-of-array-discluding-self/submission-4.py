class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        d = [1] * length
        prefix = 1
        suffix = 1
        for i in range(length):
            d[i] *= prefix
            d[length-1-i] *= suffix
            prefix *= nums[i]
            suffix *= nums[length-1-i]
                

        return d