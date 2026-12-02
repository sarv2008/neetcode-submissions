class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        def c(st):
            d = {}
            for ch in st:
                d[ch] = d.get(ch, 0) + 1
            return d
            
        return c(s) == c(t)