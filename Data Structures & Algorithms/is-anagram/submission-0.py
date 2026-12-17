class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s = {}
        count_t = {}
        for i in range(0, len(s)):
            ch1 = s[i]
            ch2 = t[i]
            count_s[ch1] = count_s.get(ch1, 0) + 1
            count_t[ch2] = count_t.get(ch2, 0) + 1
        return count_s == count_t