class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        results = []
        nums_sorted = sorted(nums)
        for i in range(len(nums_sorted)-2):
            if nums_sorted[i] > 0:
                break
            if i > 0 and nums_sorted[i] == nums_sorted[i-1]:
                continue
            target = -nums_sorted[i]
            i1 = i + 1
            i2 = len(nums_sorted) - 1
            while i1 < i2:
                if i1 > i + 1 and nums_sorted[i1] == nums_sorted[i1-1]:
                    i1 += 1
                    continue
                if i2 < len(nums_sorted) - 1 and nums_sorted[i2] == nums_sorted[i2+1]:
                    i2 -= 1
                    continue
                twosum = nums_sorted[i1] + nums_sorted[i2]
                if twosum < target:
                    i1 += 1
                elif twosum > target:
                    i2 -= 1
                else:
                    results.append([nums_sorted[i], nums_sorted[i1], nums_sorted[i2]])
                    i1 += 1
        return results