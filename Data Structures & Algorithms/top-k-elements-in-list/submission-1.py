class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        result = []
        for num, freq in counter.most_common(k):
            result.append(num)
        return result