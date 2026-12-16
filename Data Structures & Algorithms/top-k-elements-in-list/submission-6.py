class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        freq_counting = defaultdict(list)
        for num, freq in counter.items():
            freq_counting[freq].append(num)
        result = []
        i = 0
        for freq in range(len(nums), 0, -1):
            if i < k:
                result.extend(freq_counting[freq])
                i = i + len(freq_counting[freq])
            else:
                break
        return result