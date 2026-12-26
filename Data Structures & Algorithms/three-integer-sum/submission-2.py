class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        results = []
        seen = set()
        nums_sorted = sorted(nums)
        for i in range(len(nums_sorted)):
            residual = nums_sorted[:i] + nums_sorted[i+1:]
            target = -nums_sorted[i]
            i1 = 0
            i2 = len(residual)-1
            while i1 < i2:
                twosum = residual[i1] + residual[i2]
                if twosum < target:
                    i1 += 1
                elif twosum > target:
                    i2 -= 1
                else:
                    result_list = sorted([nums_sorted[i], residual[i1], residual[i2]])
                    result_tuple = tuple(result_list)
                    if result_tuple not in seen:
                        seen.add(result_tuple)
                        results.append(result_list)
                    i1 += 1
        return results





