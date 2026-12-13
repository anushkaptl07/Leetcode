class Solution:
    def replaceDigits(self, s: str) -> str:
        ss = ""
        for i in range(len(s)):
            if i%2==0:
                ss += s[i]
            else:
                ss+=chr(int(s[i])+ord(s[i-1]))
        return ss 