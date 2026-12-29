class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        n1 = len(s1)
        n2 = len(s2)
        c1 = Counter(s1)
        c2 = Counter(s2[:n1])
        if c1 == c2:
            return True
        else:
            for left in range(1, n2 - n1 + 1, 1):
                c2[s2[left-1]] -= 1
                c2[s2[left+n1-1]] += 1
                if c1 == c2:
                    return True
            return False

