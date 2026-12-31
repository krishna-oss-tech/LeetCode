class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s={}
        count_t={}
        if len(s)!=len(t):
            return False
        for ch in s:
            if ch in count_s:
                count_s[ch]=count_s[ch]+1
            else:
                count_s[ch] = 1
        for ch in t:
            if ch in count_t:
                count_t[ch]=count_t[ch]+1
            else:
                count_t[ch] = 1
        if count_s == count_t:
            return True
        else:
            return False
            