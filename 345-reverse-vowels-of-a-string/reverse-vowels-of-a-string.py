class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"
        chars = list(s)
        l = 0
        r = len(s) - 1
        while l < r:
            if chars[l] not in vowels:
                l = l + 1
            elif chars[r] not in vowels:
                r = r - 1
            else:
                temp = chars[l]
                chars[l] = chars[r]
                chars[r] = temp
                l = l + 1
                r = r - 1
        return "".join(chars)
