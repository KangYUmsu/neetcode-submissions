class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        result = []
        for i in range(k):
            result.append(counter.most_common(k)[i][0])
        return result