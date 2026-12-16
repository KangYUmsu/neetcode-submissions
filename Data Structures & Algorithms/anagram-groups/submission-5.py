class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for word in strs:
            # counter = Counter(word)
            counts = [0] * 26
            for c in word:
                counts[ord(c) - ord("a")] += 1
            d[tuple(counts)].append(word)
        return list(d.values())
            