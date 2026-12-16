class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) < 2:
            return False

        for i in range(len(nums) - 1):
            if (nums[i+1] in nums[:i+1]):
                return True
        
        return False

nums = [1, 2, 3, 3]
print(Solution().hasDuplicate(nums))


        