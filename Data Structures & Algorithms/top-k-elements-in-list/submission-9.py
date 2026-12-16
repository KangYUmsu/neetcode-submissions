class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        freq_counting = defaultdict(list)
        for num, freq in counter.items():
            freq_counting[freq].append(num)
        result = []
        for freq in range(max(freq_counting), 0, -1):
            if len(result) < k:
                result.extend(freq_counting.get(freq, []))
            else:
                break
        return result[:k]