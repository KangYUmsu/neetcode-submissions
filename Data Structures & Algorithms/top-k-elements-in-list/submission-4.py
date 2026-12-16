class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        counter_sorted = sorted(counter.items(), reverse = True, key = lambda x: x[1])
        result = []
        for i in range(k):
            result.append(counter_sorted[i][0])
        return result