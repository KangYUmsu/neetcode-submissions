class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        # freq_counting = defaultdict(list)
        freq_list = [[] for _ in range(max(counter.values())+1)]
        for num, freq in counter.items():
            freq_list[freq].append(num)
        result = []
        # for freq in range(max(counter.values()), 0, -1):
        #     if len(result) < k:
        #         result.extend(freq_list[freq])
        #     else:
        #         break
        for bucket in reversed(freq_list):
                result.extend(bucket)
                if len(result) >= k:
                    break
        return result[:k]