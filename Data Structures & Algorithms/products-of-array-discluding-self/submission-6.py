class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        d = [1] * length
        prefix = 1
        suffix = 1
        for i in range(length):
            j = length-1-i
            d[i] *= prefix
            d[j] *= suffix
            prefix *= nums[i]
            suffix *= nums[j]
                
        return d