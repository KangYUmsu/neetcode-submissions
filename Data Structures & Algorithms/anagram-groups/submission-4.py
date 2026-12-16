class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for word in strs:
            # counter = Counter(word)
            word_tuple = tuple(sorted(word))
            d[word_tuple].append(word)
            # print(d.values())
        return list(d.values())
            
