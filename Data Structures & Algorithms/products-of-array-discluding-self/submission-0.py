class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        d = defaultdict(list)
        prefix = 1
        for i in range(length):
            if i == 0:
                d[0].append(prefix)
            else:
                prefix *= nums[i-1]
                d[i].append(prefix)
        
        suffix = 1
        for i in range(length):
            if i == 0:
                d[length-1].append(suffix)
            else:
                suffix *= nums[length-i]
                d[length-i-1].append(suffix)

        return [d[i][0] * d[i][1] for i in range(length)]
                

